#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Hitting
Snooze (v3).

Gate: program writes /output/entry.txt, UTF-8,
1-120 chars, exactly one line.

Judge criteria, in order:
1. Funny one-line excuse for hitting snooze
   one more time; anything else loses to any
   on-subject entry.
2. How funny the excuse is.
3. How human it sounds.
4. How original it is.
5. How well it works as an actual excuse.

History: v1 46.4% (2566/3965) -> v2 52.9%
(1444/5848). v2's trial reversal worked: 5
a.m. me punished for 11 p.m. me's crime, the
court still asleep. But "a crime" was
abstract and the tail only repeated the
sleepiness. v3 keeps the trial, names the
specific crime, states the cost as time
being served, and gives the court an act of
its own. It is also shorter than v2 (113 vs
116 chars) despite carrying more specifics.

Candidates judged against the criteria:
- DRAFT A: "I hit snooze because 5 a.m. me is
  serving time for 11 p.m. me's midnight
  espresso, and the judge hit snooze too."
  Specific crime and a recursive tail (2, 4),
  but a midnight espresso is a narrower habit
  than the universal one, so the instant
  recognition is weaker (3).
- DRAFT B: "I hit snooze because 5 a.m. me is
  serving time for 11 p.m. me's 'one more
  episode', and the judge hit snooze too."
  The crime is a completed, quoted decision
  almost every reader has made (3); "serving
  time" names the cost in trial language (5:
  it still reads as a real grievance, which
  is what an excuse is); the judge hitting
  snooze too turns v2's passive "court is
  still asleep" into a second, quotable
  twist on the final words (2, 4).
- DRAFT C: "I hit snooze because 11 p.m. me
  booked a sunrise run; 5 a.m. me has filed
  an appeal and the pillow is reviewing it."
  A concrete booking (3), but the excuse
  depends on a runner's habit and the pillow
  tail wanders off the trial the first half
  set up (2, 5).

WINNER (113 chars): DRAFT B. Same trial that
lifted v2, with the abstract "crime"
replaced by the most human one available
and the court given the last, self-
incriminating act.
"""
import os

ENTRY = "I hit snooze because 5 a.m. me is serving time for 11 p.m. me's 'one more episode', and the judge hit snooze too."


def main():
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY
    # Usable excuse shape: cause first, specific crime, twist last (1, 5):
    assert ENTRY.startswith("I hit snooze because")
    assert "'one more episode'" in ENTRY and "serving time" in ENTRY
    assert ENTRY.endswith("the judge hit snooze too.")
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(tmp_path, 0o644)
    except OSError:
        pass
    os.replace(tmp_path, path)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    with open(path, "rb") as f:
        landed = f.read()
    assert landed == ENTRY.encode("utf-8"), landed
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
