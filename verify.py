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
    # The root imports every production module. A single root target builds
    # the full closure once instead of asking Lake to traverse it for each
    # of the individual files. The unchanged exact module-coverage audit
    # below rejects any omitted module (including future orphan sources).
    print(f"BUILD_MODULE {package}", flush=True)
    subprocess.run([*lake, "build", package], cwd=root, check=True)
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

