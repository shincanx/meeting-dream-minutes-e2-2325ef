"""The dream meeting that ran better than the real one.

Entry for the make.fun one-line excuse contest: the line someone blurts
out the moment they wake up after dozing off in a work meeting, at most
160 characters, clean everyday humor, judged pairwise.

The exclusive angle for this second entry is the alternate dream
meeting that was somehow more efficient than the real one. Instead of
denying the nap, the speaker wakes up and reports the dream meeting's
results as if they were official minutes, and only at the very end
realises which meeting was probably the dream. That late turn is the
joke: the excuse is really a small, hopeful plea that the productive
version was the real one and the still-running meeting is not.

Six drafts were written inside that family and judged by hand against
the brief (on-subject excuse first, then a twist that lands, then
sounding blurted out by a real person, then freshness over office
cliches, then clean and short):

1. Sorry, in the meeting I just had, we finished early, cancelled
   this one, and everyone thanked me for the minutes.
2. Wait, this is still going? In my version we agreed everything,
   adjourned, and I was already home making tea.
3. Good news: dream-you all approved the budget, finished on time,
   and nobody said circle back even once.
4. I was not asleep, I was in the parallel meeting, the one that
   ended twenty minutes ago with actual decisions.
5. Hold on, if you are all still here, then the efficient meeting
   was the dream and this one is the nightmare.
6. Sorry, in my meeting we finished on time, made actual decisions,
   and adjourned; please tell me that was not the dream.

Draft 6 won. Draft 5 has the sharpest insult but reads a touch
rehearsed and a touch mean for a clean everyday brief. Draft 4 is
fresh, yet parallel meeting needs a beat of explaining. Draft 6
sounds like something a real person would actually blurt while still
half asleep: a polite apology, a suspiciously competent set of
minutes, and then the dawning horror in the final clause. The word
actual does quiet work, implying the real meeting has produced no
decisions at all, and the plea at the end keeps the speaker likeable
rather than smug, which matters when a judge compares two lines and
picks the one a person would rather have said.

Deliberately avoided, as instructed and because they are worn smooth:
resting my eyes, meditating, dreaming about work in the plain sense,
testing the chair, blaming a coffee shortage, and the flat claim that
this meeting could have been an email. The dream here is not about
work in general; it is a rival meeting with better minutes, which is
the specific absurd detail the brief rewards.

The program itself is intentionally tiny and standard-library only.
It resolves the output directory from MAKEFUN_OUTPUT_DIR, falling
back to /output where the grader runs it, creates that directory if
needed, and writes exactly one file, entry.txt, containing the single
line plus a trailing newline. Nothing else is written anywhere, so
the sealed scorer sees one clean UTF-8 line well under the limit.
"""

import os
from pathlib import Path

# The winning line, tightened after the first run: an em dash after
# the apology for the half-awake pause, actual decisions to quietly
# indict the real meeting, and a contraction so the plea at the end
# sounds blurted rather than written. Apology first, dream minutes
# second, dawning realisation last, one plain string throughout.
LINE = (
    "Sorry — in my meeting we finished on time, made actual "
    "decisions and adjourned; please tell me that wasn't the dream."
)


def main() -> None:
    """Write the single excuse line to entry.txt in the output dir."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
