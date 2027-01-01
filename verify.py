"""Build the owner modules and audit every compiled declaration."""

from pathlib import Path
import re
import subprocess
import sys


PACKAGE = "LeanBesselDerivation"
IMPORT_LINE = re.compile(r"(?:(?:public|private|meta)\s+)*import(?:\s+all)?\s+"
                         r"([A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*)")


def tracked_modules(root: Path, package: str) -> dict[str, Path]:
    """Require the Git-tracked owner source set to equal the local source set."""
    tracked = subprocess.check_output(
        ["git", "ls-files", "-z", "--", f"{package}.lean", package], cwd=root
    ).decode("utf-8").split("\0")
    tracked_paths = {p for p in tracked if p.endswith(".lean")}
    sources = {f"{package}.lean"} | {
        p.relative_to(root).as_posix() for p in (root / package).rglob("*.lean")
    }
    if tracked_paths != sources:
        raise ValueError(f"Tracked/local owner source mismatch: {sorted(tracked_paths ^ sources)}")
    if any(not (root / p).is_file() for p in sources):
        raise ValueError("Missing owner source file")
    return {".".join(Path(p).with_suffix("").parts): root / p for p in sources}


def owner_imports(source: Path, package: str) -> list[str]:
    """Read the import header only, handling nested Lean block comments.

    Restrict the accepted header syntax to the module/prelude/import grammar
    present in this owner. Lake still resolves and validates every actual
    import; the graph is solely an ordering and coverage guard.
    """
    text = source.read_text(encoding="utf-8")
    pos = 0
    imports = []
    while pos < len(text):
        if text[pos].isspace():
            pos += 1
        elif text.startswith("--", pos):
            end = text.find("\n", pos)
            pos = len(text) if end < 0 else end
        elif text.startswith("/-", pos):
            depth = 1
            pos += 2
            while depth and pos < len(text):
                if text.startswith("/-", pos):
                    depth += 1
                    pos += 2
                elif text.startswith("-/", pos):
                    depth -= 1
                    pos += 2
                else:
                    pos += 1
            if depth:
                raise ValueError(f"Unterminated import-header comment: {source}")
        else:
            end = text.find("\n", pos)
            end = len(text) if end < 0 else end
            line = text[pos:end].split("--", 1)[0].strip()
            if line in {"module", "prelude"}:
                pos = end
                continue
            match = IMPORT_LINE.fullmatch(line)
            if match:
                name = match.group(1)
                if name == package or name.startswith(package + "."):
                    imports.append(name)
                pos = end
                continue
            if re.match(r"(?:(?:public|private|meta)\s+)*import\b", line):
                raise ValueError(f"Unrecognized import header in {source}: {line}")
            # The first non-header Lean command starts the body. Lean itself
            # rejects any actual imports hidden after that point.
            break
    return imports


def dependency_order(sources: dict[str, Path], package: str) -> list[str]:
    """Require the umbrella's complete local import closure to equal the owner set."""
    if package not in sources:
        raise ValueError("Missing owner umbrella module")
    graph = {name: owner_imports(path, package) for name, path in sources.items()}
    unknown = {dep for deps in graph.values() for dep in deps if dep not in sources}
    if unknown:
        raise ValueError(f"Unknown owner imports: {sorted(unknown)}")
    done, active = set(), set()
    order = []

    def visit(name: str) -> None:
        if name in active:
            raise ValueError(f"Owner import cycle at {name}")
        if name in done:
            return
        active.add(name)
        for dep in graph[name]:
            visit(dep)
        active.remove(name)
        done.add(name)
        order.append(name)

    visit(package)
    if done != set(sources):
        raise ValueError(f"Owner modules absent from umbrella closure: {sorted(set(sources) - done)}")
    return order


def build_modules(root: Path, lake: list[str], order: list[str]) -> None:
    """Build the exact default library IR facets in fresh, ordered Lake processes."""
    for module in order:
        print(f"BUILD_MODULE {module}", flush=True)
        # The + marker disambiguates an actual module from a library target.
        # Lake's default library leanArts facet is the mixture of these exact
        # module irArts facets; split only the scheduling, not artifact scope.
        subprocess.run([*lake, "build", f"+{module}:irArts"], cwd=root, check=True)
        print(f"BUILD_MODULE_DONE {module}", flush=True)


def main() -> None:
    root = Path(__file__).resolve().parent
    sources = tracked_modules(root, PACKAGE)
    modules = set(sources)
    order = dependency_order(sources, PACKAGE)
    # Preserve the existing warning/error and override policies. The umbrella
    # module is the last fresh process; no library-wide job aggregation.
    lake = ["lake", "--no-ansi", "--log-level=error", "--fail-fast", *sys.argv[1:]]
    build_modules(root, lake, order)
    print("AUDIT_START", flush=True)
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
    print("AUDIT_DONE", flush=True)


if __name__ == "__main__":
    main()

