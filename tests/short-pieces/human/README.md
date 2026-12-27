# Blind vote by a person

**Result for the first draft: a coin flip.** Skill 4, no skill 5, no difference 1.

One person, the author of this skill, read ten briefs in pairs: one version written with the skill, one without. Same model, same brief. Sides were mixed, names were hidden, and the question was "Which one would you rather finish?" Asked at the end whether the versions of one method could be told apart, the answer was no.

| Brief | Picked | Judge 1 (Opus) | Judge 2 (Sonnet) |
|---|---|---|---|
| Launch video | same | skill | no skill |
| YouTube script | no skill | skill | skill |
| Video ad | no skill | skill | skill |
| Edit plan | no skill | no skill | no skill |
| Short video | no skill | skill | skill |
| Short story | **skill** | skill | skill |
| Email | **skill** | skill | skill |
| Founder post | **skill** | skill | skill |
| Talk opening | **skill** | skill | skill |
| Customer story | no skill | skill | skill |

## What it told us

- **The AI judges were too kind.** Each agreed with the person on only 5 of 9 picks. A high score from them is not proof that people like the text more.
- **The losses sit in video.** The skill won 4 of 5 text pieces and none of the 5 video pieces. We saw this after the vote, in ten pairs, so it is a clue and not a finding.
- **The skill's versions asked more of the reader.** A blind AI reader ([question](reader-prompt.txt), [reply](reader-reply.txt), [key](reader-key.json)) called the plain version easier to follow in 10 of 10 pairs, and called the skill's version the one "trying to be clever" in 9 of 10. That did not predict the person's picks pair by pair (5 of 9), so it is a likely cause, not a proven one.

- **The two versions were often nearly the same text.** Short pieces with the same facts in the same order leave little room for a different story. This is why the skill now works on the big structure.

`python3 tests/short-pieces/human/score.py` prints the table again from [votes.json](votes.json).
