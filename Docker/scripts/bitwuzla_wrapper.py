#!/usr/bin/env python3
import os
import sys


def main() -> None:
    argv = sys.argv[1:]
    out: list[str] = []

    for arg in argv:
        if arg in ("--smt2", "-smt2"):
            out.extend(["--lang", "smt2"])
        elif arg == "-i":
            continue
        else:
            out.append(arg)

    os.execv("/usr/local/bin/bitwuzla-real", ["/usr/local/bin/bitwuzla-real", *out])


if __name__ == "__main__":
    main()
