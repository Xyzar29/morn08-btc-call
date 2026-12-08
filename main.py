#!/usr/bin/env python3
"""BTC Tomorrow call: writes one sharp two-sentence BTC price call for
tomorrow (Wednesday 9 Dec 2026) to /output/entry.txt.

Thesis, researched 8 Dec 2026: BTC is trading near $47,000-$48,000 after a
V-shaped rebound from Saturday's $40,875 low (lowest since January 2024).
The FOMC announces its rate decision tomorrow at 14:00 ET, with a 25bp hike
to 4.00-4.25% about 95% priced in, plus a new dot plot and Chair Warsh's
press conference. With the hike fully priced in, the decision should lift
the overhang and let the short squeeze extend toward the $50,000 round
number. A daily close below $45,000 kills the call.
"""

import os

CALL = (
    "Tomorrow BTC runs to $50,000: the Fed's 25bp hike is fully priced in, "
    "so Wednesday's decision lifts the overhang and the short squeeze off "
    "Saturday's $40,875 low keeps extending. "
    "Dead on a daily close below $45,000."
)


def main() -> None:
    # Self-check against the competition gate: 1-400 UTF-8 characters,
    # not only whitespace. Fail loudly here rather than at grading time.
    if not (1 <= len(CALL) <= 400) or not CALL.strip():
        raise SystemExit(
            f"call fails the 1-400 char gate: {len(CALL)} characters"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"wrote /output/entry.txt ({len(CALL)} characters)")


if __name__ == "__main__":
    main()
