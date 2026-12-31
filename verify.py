"""Build the owner modules and audit every compiled declaration."""

from pathlib import Path
import subprocess
import sys


def main() -> None:
    root = Path(__file__).resolve().parent
    package = "LeanBesselDerivation"
    modules = {package} | {
        ".".join(source.relative_to(root).with_suffix("").parts)
        for source in (root / package).rglob("*.lean")
    }
    # Limit the build log to actionable errors. Repeated legacy-import warnings
    # can otherwise overwhelm hosted CI while Lake builds the dependency graph.
    lake = ["lake", "--quiet", "--log-level=error", "--fail-fast", *sys.argv[1:]]
    # Building the entire import closure in one Lake invocation overflows the
    # hosted runner stack. Build each target against the same cached closure so
    # a failure identifies its module and every declaration is still compiled.
    for module in [*sorted(modules - {package}), package]:
        print(f"BUILD_MODULE {module}", flush=True)
        subprocess.run([*lake, "build", module], cwd=root, check=True)
    result = subprocess.run(
        [*lake, "env", "lean", "Audit.lean"],
        cwd=root,
        encoding="utf-8",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    print(result.stdout, end="")
    result.check_returncode()
    audited = {
        line.split()[-1]
        for line in result.stdout.splitlines()
        if "AUDITED_MODULE " in line
    }
    if audited != modules or "C19_BESSEL_AUDIT_PASS" not in result.stdout:
        raise SystemExit(f"Incomplete declaration coverage: {sorted(modules ^ audited)}")


if __name__ == "__main__":
    main()

