# SPDX-License-Identifier: GPL-3.0-only
import math
import unittest

from gw_sources.circular_binary import (
    C_SI, G_SI, chirp_mass_kg, source_gw_frequency_hz, observed_frequency_hz,
    source_frequency_derivative_hz_s, observed_frequency_derivative_hz_s,
)


class CircularBinaryTests(unittest.TestCase):
    def test_equal_mass_and_symmetry(self):
        mass = 2e30
        self.assertAlmostEqual(chirp_mass_kg(mass, mass)/mass, 2**(-1/5), delta=1e-13)
        self.assertEqual(chirp_mass_kg(1e29, mass), chirp_mass_kg(mass, 1e29))

    def test_kepler(self):
        m1, m2, a = 1e30, 2e30, 3e8
        expected = math.sqrt(G_SI*(m1+m2)/a**3)/math.pi
        self.assertAlmostEqual(source_gw_frequency_hz(m1,m2,a)/expected, 1, delta=1e-13)

    def test_redshift_and_dilation(self):
        self.assertEqual(observed_frequency_hz(12, 2), 4)
        self.assertEqual(observed_frequency_derivative_hz_s(18, 2), 2)
        self.assertEqual(observed_frequency_hz(12, 0), 12)

    def test_energy_balance(self):
        m1, m2, a = 1e30, 2e30, 3e8
        total = m1+m2
        mu = m1*m2/total
        # Newtonian orbital energy E=-G*m1*m2/(2*a).
        # Quadrupole luminosity determines da/dt, then Kepler gives df/dt.
        power = (32/5)*G_SI**4*mu**2*total**3/(C_SI**5*a**5)
        da_dt = -power/(G_SI*m1*m2/(2*a*a))
        f = math.sqrt(G_SI*total/a**3)/math.pi
        expected = -1.5*f*da_dt/a
        actual = source_frequency_derivative_hz_s(chirp_mass_kg(m1,m2), f)
        self.assertAlmostEqual(actual/expected, 1, delta=2e-13)

    def test_redshifted_chirp_mass_equivalence(self):
        m, f, z = 2e30, 0.006, 1.7
        derivative = source_frequency_derivative_hz_s(m, f)
        transformed = observed_frequency_derivative_hz_s(derivative, z)
        direct = source_frequency_derivative_hz_s(m*(1+z), f/(1+z))
        self.assertAlmostEqual(transformed/direct, 1, delta=2e-13)

    def test_invalid(self):
        for mass in (0, -1, math.inf, math.nan):
            with self.assertRaises(ValueError):
                chirp_mass_kg(mass, 1)
        with self.assertRaises(ValueError):
            observed_frequency_hz(1, -0.5)
        with self.assertRaises(ValueError):
            source_gw_frequency_hz(1, 2, 0)
