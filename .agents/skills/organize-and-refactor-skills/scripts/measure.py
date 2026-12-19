"""Count characters in explicit file lists. Run once per path or use --after."""
import argparse
from pathlib import Path


def measure(files):
    paths = {Path(f).resolve(strict=True) for f in files}
    return len(paths), sum(len(p.read_bytes().decode("utf-8")) for p in paths)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", help="UTF-8 files read for one scenario")
    parser.add_argument("--after", nargs="+", help="files read after refactoring")
    args = parser.parse_args()
    try:
        count, before = measure(args.files)
        print(f"baseline: {count} file{'s' if count != 1 else ''}, {before} characters")
        if args.after:
            count, after = measure(args.after)
            print(f"after: {count} file{'s' if count != 1 else ''}, {after} characters")
            pct = f" ({(after - before) / before:+.1%})" if before else ""
            print(f"change: {after - before:+d} characters{pct}")
    except (OSError, UnicodeError, RuntimeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
