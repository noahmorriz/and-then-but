# Short pieces, first draft of the skill

**Question:** does the skill make a model write something people would rather finish, and does it ever do harm?

Everything on this page is about **the first draft of the skill** ([the exact text](first-draft.md)). It worked line by line, on pieces of 120 to 260 words. The skill in this repo replaced it and works on the big structure.

**A person did not confirm this result.** In a [blind vote](human/) on the same briefs, the skill got 4, no skill 5, no difference 1. Read the numbers below as what AI judges like.

## Result

Times the skill was ranked above the other version, out of 10 briefs:

| Skill against | Judge 1 (Opus) | Judge 2 (Sonnet) |
|---|---|---|
| no skill | 9 (p = 0.02) | 8 (p = 0.11) |
| general writing guide | 9 (p = 0.02) | 8 (p = 0.11) |
| one-line rule | 9 (p = 0.02) | 8 (p = 0.11) |

Average place, where 1 is best and 4 is worst:

| | Skill | Writing guide | One-line rule | No skill |
|---|---|---|---|---|
| Judge 1 | **1.3** | 2.2 | 3.3 | 3.2 |
| Judge 2 | **1.6** | 2.6 | 3.2 | 2.6 |

The p value is an exact two-sided sign test: the chance of a score at least this lopsided if the two versions were equally good. The two judges read the same texts, so do not multiply their p values.

## Every brief

| Brief | Judge 1, best to worst | Judge 2, best to worst |
|---|---|---|
| t01 launch video | **skill**, one-line, guide, none | one-line, none, **skill**, guide |
| t02 youtube script | guide, **skill**, none, one-line | guide, **skill**, none, one-line |
| t03 story | **skill**, guide, one-line, none | **skill**, guide, none, one-line |
| t04 video ad | one-line, **skill**, guide, none | one-line, **skill**, guide, none |
| t05 email | **skill**, guide, one-line, none | **skill**, one-line, guide, none |
| t06 edit plan | none, **skill**, guide, one-line | none, **skill**, guide, one-line |
| t07 founder post | **skill**, guide, none, one-line | **skill**, none, guide, one-line |
| t08 talk opening | **skill**, guide, none, one-line | **skill**, none, guide, one-line |
| t09 customer story | **skill**, guide, none, one-line | guide, **skill**, none, one-line |
| t10 short video | **skill**, guide, none, one-line | **skill**, none, guide, one-line |

## Where it lost

- **Edit plan (t06):** both judges put the plain version first. It had one strong pair of on-screen lines: "You could buy a new one." and "Or you could ask my father." The skill kept its turn in the sound notes instead.
- **Vasa documentary (t02):** both judges preferred the general writing guide.
- **Video ad (t04):** both judges preferred the one-line rule, which came up with a bad singer in the street as a running joke.
- **Launch video (t01) and customer story (t09):** judge 2 only.

## How it was done

1. **The ten briefs were written first**, before the skill existed ([prompts.py](prompts.py)). Five other briefs were used for practice.
2. **The skill was frozen**, together with everything it was compared to. [SHA256SUMS](SHA256SUMS) lets you check that [first-draft.md](first-draft.md) is the text that was tested. The order of steps 1 and 2 is our own record: nobody outside checked it.
3. **Four versions of each brief** were written by Claude Opus, one try each, by agents that saw only the text in [wrap.py](wrap.py):
   - *no skill*: the brief alone;
   - *one-line rule*: the brief plus [line.md](line.md);
   - *writing guide*: the brief plus [placebo.md](placebo.md), good general advice of about the same length that never mentions the rule;
   - *skill*: the brief plus SKILL.md.
4. **Two judges**, one Claude Opus and one Claude Sonnet, ranked the four versions. Names were hidden, the order was random and different for each judge, and bold markers were removed.
5. **The question they got:** "Which would the intended audience most want to keep reading or watching to the end, while it still does the brief's job? Length and formatting do not count." They were not told about the rule or the skill. The full wording is in [judges/prompt.md](judges/prompt.md), their replies are in [opus.txt](judges/opus.txt) and [sonnet.txt](judges/sonnet.txt).

No version was written twice and no result was left out.

Average length: no skill 186 words, one-line rule 181, writing guide 179, skill 179.

## Limits

- Ten briefs, one writer model, English, short pieces.
- The judges are AI models from the same family as the writer. Research shows such judges are weak on creative writing, and here each agreed with a person on only 5 of 9 picks.
- Some one-line versions print the words BUT and THEREFORE, so a judge could guess that a rule was used there.
- The brands in the briefs are made up. The Vasa and Comet facts are real.

## Run it again

```bash
python3 tests/short-pieces/score.py
```

This decodes the rankings and prints every number above. It needs nothing but Python 3. `packet.py` rebuilds the exact texts the judges saw.

To run the official with and without test in Claude Code (real, billed model runs):

```bash
claude plugin eval .
```
