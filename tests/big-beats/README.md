# Big beats

**Question:** does the skill change how the parts of a piece lead to each other?

Four outlines of 8 beats: a novel with two plot lines, a documentary, a video edit and an email series. Claude Opus wrote each one twice, once with the brief alone and once with the skill added.

Two blind checkers, Claude Opus and Claude Sonnet, got all eight outlines in mixed order. They were not told that a skill was involved. For each of the 7 joints they marked whether the next beat breaks what came before, happens because of it, switches to another plot line, or none of these ("and then"). Words such as "but" on the page did not count, only the events.

| "And then" joints, out of 7 | Without: Opus, Sonnet | With: Opus, Sonnet |
|---|---|---|
| Novel | 0, 0 | 0, 0 |
| Documentary | 0, 1 | 1, 0 |
| Video edit | 3, 2 | 2, 2 |
| Email series | 6, 6 | **2, 3** |
| **Total, out of 28** | **9, 9** | **5, 5** |
| Beats that could be cut without loss | 4, 5 | 2, 3 |
| Easier to retell, out of 4 pairs | 0, 2 | 4, 2 |

## How to read it

- Most of the difference comes from one brief, the email series. With four briefs this is an example of what the skill does, not a proof of how much.
- The checkers count joints. They do not say which outline people would enjoy more. In [our earlier test](../short-pieces/human/), AI judges were a poor guide to that.
- The briefs were written after the skill text was final. Before that, the skill was adjusted on four other briefs, which are not counted here.

## Files

[briefs.py](briefs.py) · [outputs](outputs/) · [question.txt](question.txt) · answers from [Opus](opus.txt) and [Sonnet](sonnet.txt) · [key.json](key.json) says which outline is which

```bash
python3 tests/big-beats/score.py
```
