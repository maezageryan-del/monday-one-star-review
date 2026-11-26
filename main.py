"""Monday, Reviewed in One Line: a single review, written to the grader output.

The joke reviews Monday like a bad subscription: it auto-renewed overnight,
dragged the reviewer to a 9am standup, then emailed a survey asking how it
did. 115 characters, 117 bytes (the em dash is two bytes), one line; the
review format plus the subscription mechanism is the edge. Short is also a
tie-break asset: fewer bytes wins exact ties.
"""

import os

LINE = "Monday: one star — it auto-renewed overnight, dragged me to a 9am standup, then emailed a survey asking how it did."

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE and LINE == LINE.strip(), "entry must be one clean line"
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
