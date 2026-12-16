#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Hitting
Snooze (v2).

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

Candidates judged against the criteria:
- DRAFT A: "My alarm said rise and shine, so
  I picked the legally distinct option: lie
  and whine." Cute rhyme, but it is a quip
  about the alarm rather than an excuse
  anyone would offer (1, 5).
- DRAFT B: "I hit snooze because 5 a.m. me
  shouldn't be punished for decisions made
  by 11 p.m. me." A literal, usable excuse
  (1, 5): past-me chose the bedtime,
  present-me pays. The laugh is instant
  recognition (2, 3) and the twist lands on
  the final words "11 p.m. me" (4). "Cannot
  be trusted with decisions" was a complaint;
  "shouldn't be punished" is a fairness
  grievance, which is what an excuse sounds
  like.

WINNER (86 chars): DRAFT B. It is the excuse
itself, not a joke about excuses, and it fits
the 120-char gate easily.
v2 (round 1: 2566/3965, score 463921): the fairness grievance was recognisable but flat. v2 turns it into a trial - a crime, a punishment, and a court that is itself asleep - so the excuse gains a second twist on the final words while staying a usable excuse (criteria 2, 4, 5).
"""
import os

ENTRY = "I hit snooze because 5 a.m. me is being punished for a crime committed by 11 p.m. me, and the court is still asleep."


def main():
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY
    # Usable excuse shape: cause first, twist last (criteria 1, 5):
    assert ENTRY.startswith("I hit snooze because")
    assert ENTRY.endswith("the court is still asleep.")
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
