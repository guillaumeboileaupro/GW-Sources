# SPDX-License-Identifier: GPL-3.0-only
import contextlib
from dataclasses import replace
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

from gw_sources import source_evidence


class EvidenceTests(unittest.TestCase):
    def test_command_and_files(self):
        with tempfile.TemporaryDirectory() as root:
            out = Path(root)/"evidence"
            with contextlib.redirect_stdout(io.StringIO()) as stdout:
                self.assertEqual(source_evidence.main([str(out)]), 0)
            evidence = json.loads((out/"evidence.json").read_text())
            self.assertEqual(json.loads(stdout.getvalue()), evidence)
            self.assertEqual(evidence["qualification"], "numerical fixture")
            self.assertEqual(set(evidence["files_sha256"]), {"binaries.json", "background.json"})
            self.assertEqual({p.name for p in out.iterdir()},
                             set(evidence["files_sha256"]) | {"evidence.json"})
            for name, digest in evidence["files_sha256"].items():
                self.assertEqual(hashlib.sha256((out/name).read_bytes()).hexdigest(), digest)
            first = {p.name: p.read_bytes() for p in out.iterdir()}
            source_evidence.write(Path(root)/"again")
            self.assertEqual(first, {p.name: p.read_bytes()
                                     for p in (Path(root)/"again").iterdir()})
            with self.assertRaises(FileExistsError):
                source_evidence.write(out)

    def test_wrong_redshift_is_reported(self):
        real = source_evidence.CircularBinary.to_frame

        def unshifted(binary, frame):
            shifted = real(binary, frame)
            return replace(shifted, mass1_kg=binary.mass1_kg, mass2_kg=binary.mass2_kg)

        with mock.patch.object(source_evidence.CircularBinary, "to_frame", unshifted):
            evidence = source_evidence.build()[1]
        self.assertFalse(evidence["passed"])
        for name in ("amplitude_error", "redshifted_derivative_error"):
            self.assertFalse(evidence["checks"][name]["passed"])
        self.assertTrue(evidence["checks"]["kepler_error"]["passed"])


if __name__ == "__main__":
    unittest.main()
