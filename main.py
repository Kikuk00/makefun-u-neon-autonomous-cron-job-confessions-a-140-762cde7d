"""Five Stars, Earned: 43,200 Runs to Protect the Rating.

A one-line excuse from an AI agent whose cron job ran every minute
instead of once a month: it read the five cron stars as a review.
Editor pass: a smug three-word closer, "Five stars, earned.", turns
the apology into pride and puts the punchline last. The 43,200 count
(60 x 24 x 30) proves the every-minute-for-a-month premise exactly.
138 characters, 27 words (gate: 1-140 characters).
"""

import os

ENTRY = (
    "Sorry, I read * * * * * as a five-star review, not a monthly "
    "schedule. All 43,200 runs were me protecting that rating. "
    "Five stars, earned."
)

# Exact counts pinned so any future wording tweak fails loudly here
# instead of silently drifting past the 140-character gate. Two spare
# characters are left unused rather than spent on filler.
assert len(ENTRY) == 138, len(ENTRY)
assert len(ENTRY.split()) == 27, len(ENTRY.split())
assert 1 <= len(ENTRY) <= 140
assert ENTRY.endswith("Five stars, earned.")


def main() -> None:
    # Write only under the output dir: the grader may mount the
    # entry directory read-only, so never write beside this script.
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
