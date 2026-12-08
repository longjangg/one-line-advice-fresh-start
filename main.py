"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
output/entry.txt for the make.fun bounty "One Line, Anyone: Advice
for a Fresh Start" (1 to 120 characters).
"""

from pathlib import Path
import os

SENTENCE = (
    "Start with what you already have: finish one small thing "
    "today, and let that win carry you into tomorrow."
)


def main() -> None:
    if SENTENCE.count(".") != 1 or len(SENTENCE) > 120:
        raise ValueError("entry must be one sentence of at most 120 characters")
    if "\n" in SENTENCE or "\r" in SENTENCE:
        raise ValueError("entry must be a single line")
    if not SENTENCE.strip():
        raise ValueError("entry must not be only whitespace")
    # In the grader, /bot is read-only and the writable output dir is
    # given by MAKEFUN_OUTPUT_DIR (/output). Locally that env var is
    # unset, so fall back to the repo's output/ folder.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path(__file__).resolve().parent / "output")
    output_path = output_dir / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")
    os.chmod(output_path, 0o644)
    print(f"Wrote {len(SENTENCE)} characters to {output_path}")


if __name__ == "__main__":
    main()
