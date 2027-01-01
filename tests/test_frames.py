# SPDX-License-Identifier: GPL-3.0-only
from dataclasses import replace
import math
import unittest

from gw_sources.circular_binary import C_SI, G_SI, source_gw_frequency_hz
from gw_sources.frames import (
    CircularBinary, observed_polarization_amplitudes, rotate_polarization,
)

FIXTURE = CircularBinary(
    mass1_kg=2e30, mass2_kg=1e30, mass_frame="source",
    gw_frequency_hz=0.006, frequency_frame="source", redshift=1.,
    distance_m=8e25, distance_convention="luminosity",
    inclination_rad=0.7, polarization_rad=0.3)


def quadrupole_strain(m1, m2, separation, distance, inclination, orbital_phase):
    """TT strain 2G/(c^4 D) d2Q/dt2 by central differences of two point masses."""
    total = m1+m2
    w = math.sqrt(G_SI*total/separation**3)
    p = (math.cos(inclination), 0., -math.sin(inclination))
    q = (0., 1., 0.)

    def moments(t):
        x = []
        for mass, radius in ((m1, separation*m2/total), (m2, -separation*m1/total)):
            angle = w*t+orbital_phase
            position = (radius*math.cos(angle), radius*math.sin(angle), 0.)
            x.append((mass, sum(a*b for a, b in zip(position, p)),
                      sum(a*b for a, b in zip(position, q))))
        return (sum(m*(a*a-b*b)/2 for m, a, b in x), sum(m*a*b for m, a, b in x))

    step = 1e-3/w
    low, mid, high = (moments(t) for t in (-step, 0., step))
    scale = 2*G_SI/(C_SI**4*distance)
    return tuple(scale*(a-2*b+c)/step**2 for a, b, c in zip(low, mid, high))


class FrameTests(unittest.TestCase):
    def close(self, actual, expected, tolerance=2e-13):
        self.assertTrue(math.isclose(actual, expected, rel_tol=tolerance), (actual, expected))

    def test_hand_evaluated_transformations(self):
        observed = FIXTURE.to_frame("observer")
        self.assertEqual((observed.mass1_kg, observed.mass2_kg), (4e30, 2e30))
        self.assertEqual(observed.gw_frequency_hz, 0.003)
        self.assertEqual(observed.distance_m, FIXTURE.distance_m)
        self.assertEqual(FIXTURE.to_distance("transverse_comoving").distance_m, 4e25)
        self.assertEqual(FIXTURE.to_distance("angular_diameter").distance_m, 2e25)

    def test_round_trips(self):
        for z in (0., 0.1, 1.7, 20.):
            start = replace(FIXTURE, redshift=z)
            back = start.to_frame("observer").to_frame("source")
            self.assertEqual((back.mass_frame, back.frequency_frame), ("source", "source"))
            for name in ("mass1_kg", "mass2_kg", "gw_frequency_hz"):
                self.close(getattr(back, name), getattr(start, name))
            for first in ("luminosity", "transverse_comoving", "angular_diameter"):
                for second in ("luminosity", "transverse_comoving", "angular_diameter"):
                    item = replace(start, distance_convention=first)
                    self.close(item.to_distance(second).to_distance(first).distance_m,
                               start.distance_m)
            # G*M*f is dimensionless in c^3 units and frame invariant.
            observed = start.to_frame("observer")
            self.close(observed.mass1_kg*observed.gw_frequency_hz,
                       start.mass1_kg*start.gw_frequency_hz)

    def test_mixed_catalogue_frames(self):
        mixed = replace(FIXTURE, gw_frequency_hz=0.003, frequency_frame="observer")
        self.assertEqual(mixed.to_frame("observer"), FIXTURE.to_frame("observer"))
        self.assertEqual(mixed.to_frame("source"), FIXTURE)
        for frame in ("source", "observer"):
            with self.assertRaises(ValueError):
                mixed.require_frame(frame)

    def test_incompatible_frames(self):
        observed = FIXTURE.to_frame("observer")
        observed.require_frame("observer")
        with self.assertRaises(ValueError):
            observed.require_frame("source")
        with self.assertRaises(ValueError):
            observed_polarization_amplitudes(FIXTURE)
        # Labels matter even where the numerical factor is one.
        with self.assertRaises(ValueError):
            observed_polarization_amplitudes(replace(FIXTURE, redshift=0.))
        for convention in ("transverse_comoving", "angular_diameter"):
            with self.assertRaises(ValueError):
                observed_polarization_amplitudes(observed.to_distance(convention))

    def test_amplitude_against_numerical_quadrupole(self):
        # Source-frame dynamics with transverse comoving distance must equal
        # the observer-frame expression with luminosity distance.
        # Central differences with step 1e-3/w limit the agreement to ~1e-6.
        separation = 2e8
        frequency = source_gw_frequency_hz(FIXTURE.mass1_kg, FIXTURE.mass2_kg, separation)
        for z in (0., 1.7):
            for inclination in (0., 0.7, math.pi/2, 2.5, math.pi):
                binary = replace(FIXTURE, redshift=z, gw_frequency_hz=frequency,
                                 inclination_rad=inclination)
                plus, cross = observed_polarization_amplitudes(binary.to_frame("observer"))
                distance = binary.to_distance("transverse_comoving").distance_m
                args = (binary.mass1_kg, binary.mass2_kg, separation, distance, inclination)
                # h_plus=-A_plus cos(2 phi), h_cross=-A_cross sin(2 phi).
                self.close(-quadrupole_strain(*args, 0.)[0], plus, 2e-6)
                actual = -quadrupole_strain(*args, math.pi/4)[1]
                self.assertTrue(math.isclose(actual, cross, rel_tol=2e-6, abs_tol=2e-6*plus))

    def test_polarization_rotation_against_tensor(self):
        plus, cross, a = 0.7, -0.2, 0.37
        h = ((plus, cross), (cross, -plus))
        p, q = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))

        def contract(u, v):
            return sum(u[i]*h[i][j]*v[j] for i in range(2) for j in range(2))

        actual = rotate_polarization(plus, cross, a)
        self.assertAlmostEqual(actual[0], (contract(p, p)-contract(q, q))/2, delta=1e-15)
        self.assertAlmostEqual(actual[1], contract(p, q), delta=1e-15)
        for x, y in zip(rotate_polarization(*actual, -a), (plus, cross)):
            self.assertAlmostEqual(x, y, delta=1e-15)
        for x, y in zip(rotate_polarization(plus, cross, math.pi/2), (-plus, -cross)):
            self.assertAlmostEqual(x, y, delta=1e-15)
        z = rotate_polarization(1+2j, 3j, a)
        self.assertAlmostEqual(sum(abs(x)**2 for x in z), 14, delta=1e-13)

    def test_invalid(self):
        for change in (
                {"mass_frame": "detector"}, {"frequency_frame": ""}, {"redshift": -0.1},
                {"redshift": math.nan}, {"mass1_kg": 0}, {"gw_frequency_hz": math.inf},
                {"distance_m": -1}, {"distance_convention": "comoving"},
                {"inclination_rad": -0.1}, {"inclination_rad": 3.2},
                {"polarization_rad": math.pi}, {"polarization_rad": math.nan}):
            with self.subTest(change), self.assertRaises(ValueError):
                replace(FIXTURE, **change)
        with self.assertRaises(ValueError):
            FIXTURE.to_frame("ssb")
        with self.assertRaises(ValueError):
            FIXTURE.to_distance("proper")
        with self.assertRaises(ValueError):
            rotate_polarization(1, 0, math.inf)


if __name__ == "__main__":
    unittest.main()
