"""Offline graph and command tests; never starts a Lean or Lake build."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import unittest
from unittest.mock import call, patch

import verify


class VerifyPlanTests(unittest.TestCase):
    def test_exact_current_owner_graph(self):
        root = Path(__file__).resolve().parent
        sources = verify.tracked_modules(root, verify.PACKAGE)
        expected = {verify.PACKAGE} | {
            f"{verify.PACKAGE}.{name}" for name in (
                "AngleScaling AngularDirection AngularMismatch Annulus BesselRadialBound "
                "ChartFactorization FiniteAperture ForwardRing IdealPolar IdealSinePolar "
                "J0Angular J0AngularTauCeti J0Kernel J0Local Longitudinal NarrowRing "
                "NativeWindow PhaseBound PolarProfile PreparedIntegralFactor PreparedJ0Profile "
                "PreparedRingChart Providers RadialAnnulus RadialProfile SampledModes "
                "SineChartIntegral SineProduct SineWeightFacts SmoothRing TransverseFubini "
                "TransversePlane TransverseRadial TransverseSupport"
            ).split()
        }
        self.assertEqual(set(sources), expected)
        order = verify.dependency_order(sources, verify.PACKAGE)
        self.assertEqual(len(order), 35)
        self.assertEqual(set(order), expected)
        self.assertEqual(order[-1], verify.PACKAGE)
        position = {name: i for i, name in enumerate(order)}
        for name, path in sources.items():
            for dep in verify.owner_imports(path, verify.PACKAGE):
                self.assertLess(position[dep], position[name])

    def test_header_reads_nested_comments_and_not_body(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "Test.lean"
            p.write_text("/- ignored /- import Test.Bad -/ -/\nmodule\n"
                         "-- import Test.Bad\npublic import Test.A\n"
                         "import Mathlib.Tactic\nnamespace Test\n"
                         "-- import Test.Bad\nend Test\n", encoding="utf-8")
            self.assertEqual(verify.owner_imports(p, "Test"), ["Test.A"])

    def test_reject_unrecognized_import(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "Test.lean"
            p.write_text("public import Test.A Test.B\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Unrecognized import"):
                verify.owner_imports(p, "Test")

    def test_reject_unknown_orphan_cycle(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp)
            a, b = p / "Test.lean", p / "A.lean"
            sources = {"Test": a, "Test.A": b}
            b.write_text("namespace Test\n", encoding="utf-8")
            a.write_text("import Test.Missing\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Unknown owner imports"):
                verify.dependency_order(sources, "Test")
            a.write_text("namespace Test\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "absent from umbrella"):
                verify.dependency_order(sources, "Test")
            a.write_text("import Test.A\n", encoding="utf-8")
            b.write_text("import Test\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "cycle"):
                verify.dependency_order(sources, "Test")

    def test_reject_missing_and_untracked_sources(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            with patch("verify.subprocess.check_output", return_value=b"Test.lean\0"):
                with self.assertRaisesRegex(ValueError, "Missing owner"):
                    verify.tracked_modules(root, "Test")
                (root / "Test.lean").touch()
                (root / "Test").mkdir()
                (root / "Test" / "Untracked.lean").touch()
                with self.assertRaisesRegex(ValueError, "Tracked/local owner source mismatch"):
                    verify.tracked_modules(root, "Test")

    def test_fresh_exact_irarts_commands_and_abort(self):
        options = ["lake", "--no-ansi", "--log-level=error", "--fail-fast", "--packages=overrides.json"]
        root = Path("isolated-owner")
        order = ["Test.A", "Test.B", "Test"]
        with patch("builtins.print"), patch("verify.subprocess.run") as run:
            verify.build_modules(root, options, order)
            self.assertEqual(run.call_args_list, [
                call([*options, "build", f"+{m}:irArts"], cwd=root, check=True) for m in order
            ])
        with patch("builtins.print"), patch("verify.subprocess.run", side_effect=subprocess.CalledProcessError(1, "lake")) as run:
            with self.assertRaises(subprocess.CalledProcessError):
                verify.build_modules(root, options, order)
            self.assertEqual(run.call_count, 1)


    def test_full_standalone_audit_command_and_exact_coverage(self):
        names = {verify.PACKAGE, verify.PACKAGE + ".A"}
        sources = {name: Path(name + ".lean") for name in names}
        order = [verify.PACKAGE + ".A", verify.PACKAGE]
        complete = f"AUDITED_MODULE {order[0]}\nAUDITED_MODULE {order[1]}\nC19_BESSEL_AUDIT_PASS\n"
        root = Path(verify.__file__).resolve().parent
        options = ["lake", "--no-ansi", "--log-level=error", "--fail-fast", "--packages=overrides.json"]
        with patch("builtins.print"), patch("verify.tracked_modules", return_value=sources), \
             patch("verify.dependency_order", return_value=order), \
             patch("verify.build_modules") as build, \
             patch("verify.sys.argv", ["verify.py", "--packages=overrides.json"]), \
             patch("verify.subprocess.run", return_value=subprocess.CompletedProcess([], 0, complete)) as run:
            verify.main()
            build.assert_called_once_with(root, options, order)
            run.assert_called_once_with([*options, "env", "lean", "Audit.lean"], cwd=root,
                                        encoding="utf-8", stdout=subprocess.PIPE,
                                        stderr=subprocess.STDOUT)
            for bad in (f"AUDITED_MODULE {order[1]}\nC19_BESSEL_AUDIT_PASS\n",
                        f"AUDITED_MODULE {order[0]}\nAUDITED_MODULE {order[1]}\n",
                        complete + "AUDITED_MODULE Unexpected.Module\n"):
                run.return_value = subprocess.CompletedProcess([], 0, bad)
                with self.assertRaisesRegex(SystemExit, "Incomplete declaration coverage"):
                    verify.main()
            run.return_value = subprocess.CompletedProcess([], 1, complete)
            with self.assertRaises(subprocess.CalledProcessError):
                verify.main()


if __name__ == "__main__":
    unittest.main()
