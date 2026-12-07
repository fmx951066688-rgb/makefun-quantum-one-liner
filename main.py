"""One-line entry for the make.fun bounty.

Bounty: Quantum One-Liner Sprint
(u-adzinsyariif-quantum-one-liner-sprint-fbe18676).

This program writes its single line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only, no network, deterministic output.
"""

import os
from pathlib import Path

LINE = "Schrödinger's cat filed a bug report: the feature is both shipped and not shipped until someone opens the ticket — so the team voted never to open it."


def emit(text: str) -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    with entry.open("wb") as f:
        f.write(text.encode("utf-8"))
    entry.chmod(0o644)
    return entry


def main() -> None:
    entry = emit(LINE)
    print(LINE)
    print(f"wrote {entry} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
