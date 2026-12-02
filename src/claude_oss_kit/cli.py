import argparse
import sys
from pathlib import Path

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
]


def check_repo(root: Path) -> list[str]:
    """Return a list of missing standard open-source files in root."""
    return [name for name in REQUIRED_FILES if not (root / name).is_file()]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="oss-check",
        description="Check a repository for standard open-source community files.",
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Path to the repository root (default: current directory)",
    )
    args = parser.parse_args(argv)

    root = Path(args.path).resolve()
    if not root.is_dir():
        print(f"Error: {root} is not a directory", file=sys.stderr)
        return 2

    missing = check_repo(root)
    if missing:
        print("Missing files:")
        for item in missing:
            print(f"  - {item}")
        return 1

    print("All standard open-source files are present.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
