# And Then But

**A skill that gives AI-written stories, videos and campaigns a real plot, not a list of things that happen.**

It works on the big structure: the scenes of a film, the sections of a video, the emails in a series. Before writing, your agent checks how each part leads to the next. If the honest answer is "and then", it changes the story. With real facts that means choosing and reordering, never inventing.

The rule comes from South Park's Trey Parker and Matt Stone. Between every two beats of your outline there should be a **but** or a **therefore**.

> She trains for the race all winter<br>
> **BUT** her knee gives out in March<br>
> **THEREFORE** she coaches her rival, the only runner who can still beat the record<br>
> **BUT** the record is her own

**[Watch the original clip](https://www.youtube.com/watch?v=j9jEg9uiLOU&t=47s)** (2 minutes, the rule starts at 0:47)

## Before and after

Same model, same facts: plan 8 emails for the free trial of a bookkeeping app. Shortened here.

| Without the skill | With the skill |
|---|---|
| Take a photo of a receipt | You want a week off, and your bank balance says you can afford it |
| *and then* connect your bank | **but** how much of that is really yours? **Therefore** connect your bank |
| **therefore** we can remind late clients | **but** one invoice was never paid, **therefore** we send the reminder |
| *and then* we set tax aside | *and then* photograph your receipts |
| *and then* a halfway check-in | **but** part of every payment is tax, **therefore** we set it aside |
| *and then* we make your yearly report | *and then* we make your yearly report |
| *and then* the trial ends | **but** the trial ends, and the next payment will look like all yours again |

The features are the same. On the left they are a list. On the right most of them help answer one question. It is not perfect: two "and thens" are still there.

[Read both in full](examples/email-series.md), or see a [documentary](examples/documentary.md), a [video edit](examples/video-edit.md) and a [novel with two plot lines](examples/novel.md).

## Install

**Claude Code**

```bash
claude plugin marketplace add noahmorriz/and-then-but
```

```bash
claude plugin install and-then-but@noahmorriz
```

**Codex, Cursor, Gemini CLI and others**

```bash
npx skills add noahmorriz/and-then-but
```

**Anywhere else:** paste [SKILL.md](skills/and-then-but/SKILL.md) into the chat, above your request.

## Try it

You do not have to name the skill. Ask for the work:

- "Help me work out the plot of a six-part detective series."
- "Outline a 12-minute video about why the Concorde failed. Notes below."
- "People drop off at scene 3 of this launch film. Fix the outline."
- "Here are my 14 clips. What order should they go in?"
- "Plan the 5 emails people get after they sign up."

## How it works

1. **Pick the big beats.** Scenes, chapters, sections, messages. Not sentences.
2. **Write the spine.** Someone wants something, but, therefore, but, therefore. One spine for each plot line.
3. **Label every joint:** BUT, THEREFORE, MEANWHILE or AND THEN. If two beats can trade places, it is an AND THEN.
4. **Repair the story, not the sentence.** Cut, merge, move, or find the missing cause. Let trouble grow, and make the plot lines collide.
5. **Tell it in one breath.** If a listener could not repeat it, there are too many turns.
6. **Then write it plainly.** The labels stay out of the finished piece, unless you ask for them.

The whole skill is [one file](skills/and-then-but/SKILL.md) of about 900 words.

## Where it helps, and where it does not

| Use it for | Leave it out for |
|---|---|
| Plots, series, documentaries, YouTube scripts | Single sentences, taglines, wording |
| Launch films, ads, storyboards, video edits | Instructions, reference pages, status notices |
| Talks, essays, campaigns, email series | Pieces meant to be still: a list poem, a montage |

**It is not a line editor.** An early draft of this skill worked line by line on short pieces of 120 to 260 words. AI judges loved it. In a blind vote by one person, the author, it did no better than no skill at all: 4 picks against 5, with 1 tie. Two short texts with the same facts in the same order are nearly the same text. So the skill now changes what happens, and leaves the sentences alone.

## Does it work?

It removes "and then" where there is a lot of it. Whether an audience likes the result more has not been measured.

Four new outlines, each written with and without the skill by the same model. Two blind AI checkers marked the 7 joints in each one.

| "And then" joints | Without | With |
|---|---|---|
| Email series | 6 and 6 | **2 and 3** |
| Video edit | 3 and 2 | 2 and 2 |
| Documentary | 0 and 1 | 1 and 0 |
| Novel | 0 and 0 | 0 and 0 |
| **All, out of 28** | **9 and 9** | **5 and 5** |

*Two numbers: one for each checker.*

- **Most of the gain is one brief.** The email series went from 6 to 2 or 3. The other outlines changed by at most one joint, and the novel had none to begin with.
- **Easier to retell? The checkers disagree.** One picked the skill's version in 4 of 4 pairs, the other in 2 of 4.
- **It is a small test:** four briefs, one try each, one writer model (Claude Opus).

All texts, questions and answers are in [tests](tests/).

## What the research says

The idea behind the skill was: *AI writes in a straight line, and this rule fixes it.* The research supports about half of that.

- **AI stories are flatter.** In a 2026 study, late turns in AI stories scored 0.22 for unpredictability, against 0.61 for New Yorker stories.
- **Planning the structure first helps.** In one study of stories of 2,000 words and more, removing the plan lowered the coherence score from 63 to 47.
- **AI spends its big setback too early.** GPT-4 placed it sooner than human writers do. This is why the skill puts the worst trouble late.
- **But AI is not short on cause and effect.** One comparison scored it slightly higher than people. The weak spot is more likely the "but" than the "therefore".
- **But just telling a model the rule can backfire.** On scientific abstracts one such prompt made the text worse. Labelling first and rewriting second made it better.

Nobody has tested this rule on AI-written ads, launch films or emails, or on how long real viewers keep watching. Sources, numbers and limits: [docs/research.md](docs/research.md).

## In this repo

| Folder | What is in it |
|---|---|
| [skills/and-then-but](skills/and-then-but/) | The skill |
| [examples](examples/) | Four full before and after outlines |
| [tests](tests/) | What we tested, with every text and answer |
| [evals](evals/) | Test cases for `claude plugin eval` |
| [docs](docs/) | Research notes with sources |

Did it make an outline worse? Open an issue with the brief and both versions. Those are the most useful reports.

## Credits

- **Trey Parker and Matt Stone** explain the rule in the clip above, filmed in a New York University class in 2011. They say themselves that students may have heard it before.
- **Randy Olson** developed the related And, But, Therefore (ABT) template for science communication, and credits the screenwriting teacher Frank Daniel.
- This project is not connected to South Park, its makers or MTV.

[MIT license](LICENSE)
