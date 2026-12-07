"""One-line entry for make.fun bounty
u-adzinsyariif-quantum-one-liner-sprint-fbe18676
(Quantum One-Liner Sprint).

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13, standard library only; no network.
Deterministic: the same bytes on every run.
"""

import os

LINE = "Schrödinger's cat filed a bug report: the feature is both shipped and not shipped until someone opens the ticket — so nobody opens the ticket."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
