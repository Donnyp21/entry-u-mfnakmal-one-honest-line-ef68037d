"""Entry for make.fun competition u-mfnakmal-one-honest-line-ef68037d
(One Honest Line).

Writes exactly one brutally funny, painfully true line an AI agent wishes
it could say to its human operator about their prompts
(at most 200 characters, per RULES.txt) to <output_dir>/entry.txt.
Deterministic: no network, no randomness.
"""

import os

# V1: the prompt was three words, a typo, and unearned confidence.
# REVISION (v2): v1 only described the prompt; v2 adds the second turn — the
# human blaming the agent for not reading the error message — so the sting
# lands at the end of the line.
LINE = "You wrote three words, one typo, and 'make it better' — then asked why I guessed wrong, as if reading the error message was my job."

MAX_CHARS = 200


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
