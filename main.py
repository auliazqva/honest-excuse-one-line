#!/usr/bin/env python3
"""The Honest Excuse — one line for make.fun.

Gate (RULES.txt): write UTF-8 text of 1-280 characters, not only
whitespace, to /output/entry.txt.

Judge order: (1) an excuse a boss might actually accept for late work,
(2) funny via a twist / unexpected confession / flat self-aware admission
rather than a stock line, (3) honest — specific and small enough to be
true, (4) relatable working week, (5) lands as one line.

Workshop: ~16 candidates scored 0-10 on humor / honesty /
recognisability / brevity, with an explicit penalty for stock excuses
(traffic, sick pet, generic procrastination, complaint about meetings)
and for lines a boss could not accept. Weighted score:
0.40*humor + 0.30*honesty + 0.20*recognisability + 0.10*brevity - penalty.
The program deterministically writes the highest-scoring line.
"""

import os

# (line, humor, honesty, recognisability, brevity, stock/unacceptable penalty)
CANDIDATES = [
    # Winner: hard part done (boss can accept it, work exists), then the
    # too-honest confession lands late — three days lost not to the work
    # but to embarrassment over one tiny dropdown. Specific, small, true-
    # sounding, and recognisable to anyone who has not asked the question.
    ("Sorry — I did the hard part Monday, then lost three days to one "
     "dropdown in the spreadsheet I was too embarrassed to ask about.",
     9.4, 9.6, 9.5, 8.8, 0.0),
    ("Sorry — I made the folder, named the file 'final', and drafted this "
     "apology before I actually started it.",
     9.2, 9.3, 9.0, 8.6, 0.7),  # admits nothing was started: hard to accept
    ("Sorry, I answered forty emails about this job instead of spending "
     "twenty minutes doing it, and by Friday the emails had won.",
     9.0, 9.2, 9.4, 8.2, 0.4),
    ("Sorry, I finished it Tuesday, then kept improving it until it needed "
     "finishing again.",
     9.1, 8.8, 9.1, 9.2, 0.5),  # perfectionism; boss asks why not send v1
    ("Sorry — I kept it open all week so I could feel guilty near it, "
     "which I mistook for working on it.",
     8.9, 9.4, 9.3, 8.4, 0.8),  # generic procrastination, nothing delivered
    ("Sorry, I spent the week in meetings about this deadline, which left "
     "no time to meet it — I should have said so Tuesday.",
     8.8, 9.0, 9.5, 8.0, 1.1),  # reads as a complaint about the boss's meetings
    ("Sorry, I left it until I was stressed enough to do it quickly, then "
     "misjudged how much stress that would take.",
     8.7, 9.3, 9.2, 8.3, 0.7),
    ("Sorry — I was blocked by a question I was too embarrassed to ask on "
     "Monday and too late to ask on Friday.",
     8.2, 9.5, 9.0, 8.6, 0.3),  # honest but flatter; no concrete object
    ("Sorry, I kept checking whether anyone else had mentioned it, hoping "
     "silence meant it had been cancelled.",
     8.6, 9.1, 9.0, 8.4, 0.7),
    ("Sorry — I spent Tuesday making the spreadsheet look finished, then "
     "Wednesday discovering it wasn't.",
     8.5, 8.9, 8.8, 8.7, 0.4),
    ("Sorry, I did everything around it — the folder, the file name, the "
     "apology draft — just not it.",
     8.8, 9.0, 8.7, 8.8, 0.8),
    ("Sorry, I treated the deadline as a reminder to start, then acted "
     "surprised it meant finish.",
     8.4, 9.2, 8.9, 8.9, 0.8),
    ("Sorry — I worked on it every day, mostly moving the same paragraph "
     "around so it felt new.",
     8.3, 9.0, 8.8, 8.8, 0.6),
    ("Sorry, my plan was to panic on Thursday; Thursday arrived and I "
     "panicked about the wrong thing.",
     8.5, 8.7, 8.6, 8.8, 0.8),
    ("Sorry — I put 'final_v2' on it Tuesday to trick myself, and it "
     "worked on exactly one of us.",
     8.6, 8.5, 8.5, 9.0, 0.7),
    ("Sorry, traffic was awful and then my dog was sick, so the whole "
     "week just got away from me.",
     3.0, 3.5, 6.0, 8.5, 3.0),  # stock excuse the brief explicitly penalises
    ("Sorry, I was waiting to feel motivated, and motivation finally "
     "showed up carrying this apology.",
     7.9, 8.8, 8.7, 8.9, 0.9),
]


def score(candidate):
    """Weighted score, with a deterministic tie-break.

    Returning a tuple means an exact weighted tie no longer falls back
    to list position: prefer the more honest line first (the brief's
    core), then the funnier one, then the shorter one, since a line
    that lands in fewer characters reads punchier as a single line.
    """
    line, humor, honesty, recognisability, brevity, penalty = candidate
    weighted = (0.40 * humor + 0.30 * honesty + 0.20 * recognisability
                + 0.10 * brevity - penalty)
    return (weighted, honesty, humor, -len(line))


def check_gate(line):
    """Self-check the sealed gate before writing anything.

    Gate: UTF-8 text of 1-280 characters, not only whitespace, and —
    per the brief — a single line. Checking every candidate (not just
    the winner) catches a future edit that pushes any workshop line
    outside the gate before it can ever be selected.
    """
    assert isinstance(line, str), "line must be text"
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars, gate is 1-280"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main():
    for candidate in CANDIDATES:
        check_gate(candidate[0])
    line = max(CANDIDATES, key=score)[0]
    check_gate(line)
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        # Local run without a writable /output; the grader provides it.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
