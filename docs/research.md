# What the research says

The claim we started from: *AI writes stories and scripts in a straight line, and the but/therefore rule fixes that.*

**Verdict: half right.** AI writing is flat, and planning tension first helps. But AI does not seem short on cause and effect. It seems short on things going wrong. And simply telling a model the rule can make the text worse.

Every number below was checked at the source in December 2026.

## 1. Is AI writing really flat?

**Yes, in fiction.**

- **Late surprises are rare.** In the last fifth of a story, AI stories scored 0.215 for unpredictability and New Yorker stories 0.607. Planning the beats first raised one model setup from 0.137 to 0.340. This measures how predictable the text is, not how much people enjoy it (32 prompts). [Sui et al., "Spoiler Alert", COLM 2026](https://arxiv.org/abs/2604.09854)
- **Conflict gets trained away.** Sentences tagged with anger, annoyance, disapproval or disgust: 20.0 in human stories, 46.7 for a raw model, 7.7 after it was trained to be a helpful assistant. One model family (OLMo 32B), continuing New Yorker stories only, and "conflict" here means those four emotions. [Li et al., "Narrative Flattening", EMNLP 2026](https://arxiv.org/abs/2605.27878)
- **Fewer side plots, more explaining.** No subplot: 57% of human stories, 79% of AI stories. States its theme out loud: 52% against 77%. [Russell et al., "StoryScope", COLM 2026](https://arxiv.org/abs/2604.03136)

**But not because causes are missing.** The same StoryScope paper scored how well events cause each other on a scale of 1 to 5. Humans got 3.92, AI 4.20. The scores were given by a model, not by people.

Put together, this suggests that the scarce joint is **but**, not **therefore**. That is our reading: no paper measured the two side by side. It is why the skill spends most of its words on the turn.

## 2. Does planning the tension help?

**Yes, in the studies we found.**

- Readers compared stories written with a suspense-planning method to stories a model wrote directly. More suspenseful: 84.9% for planning, 11.8% for direct, 3.3% tie. More enjoyable: 67.9%, 19.4%, 12.7%. This was 30 story pairs and 90 readers, against the older GPT-3.5. [Xie & Riedl, EACL 2024](https://arxiv.org/abs/2402.17119)
- Giving a model turning points and tension to follow raised how often its story was picked as most suspenseful out of three from 7.9% to 48.3%, and as best overall from 13.5% to 43.8%. [Tian et al., EMNLP 2024](https://arxiv.org/abs/2407.13248)

## 3. At which level should you work?

**Plan the big structure first.** The studies support that. None of them compared it with polishing sentences.

- Stories of about 3,500 words written from a detailed outline were called coherent 67.6% of the time, against 45.1% for an earlier outline method. Interesting: 60.1% against 39.4%. This was 20 stories, with three readers for each comparison. Taking only the detailed outline away clearly hurt how well the story fitted its premise, but not coherence or interest. [Yang et al., "DOC", ACL 2023](https://arxiv.org/abs/2212.10077)
- In stories of 2,000 to 2,500 words, removing the plan lowered coherence from 63.3 to 46.7. Removing a last step that fixed small factual errors made little difference: 57.3 with it, 60.3 without. [Yang et al., "Re3", EMNLP 2022](https://arxiv.org/abs/2210.06774)
- GPT-4 placed the major setback and the climax earlier than human writers do, which flattens the suspense. Marking turning points in the outline, before writing, is what raised the scores in section 2. [Tian et al., EMNLP 2024](https://arxiv.org/abs/2407.13248)
- Working from the top down does not suit everyone. In a study with 15 theatre and film professionals, some playwrights rejected that order. [Mirowski et al., "Dramatron", 2022](https://arxiv.org/abs/2209.14958)

This is why the skill works on scenes and sections before lines, and puts the worst trouble late.

## 4. Does the rule itself help a model?

**Only in steps.** This is the closest test we found, and it is about scientific abstracts, not stories.

- One prompt that asked for And-But-Therefore structure made abstracts **worse** than the originals: 6.4% lower for GPT-4 and 19.0% lower for Gemini Pro.
- A staged method was **better** than the originals, by 3.7% to 24.7%. It first labelled each sentence And, But or Therefore, then regrouped them, then rewrote the joins.
- Limits: eight raters, academic text only. The last step of the staged method did not mention And-But-Therefore by name, so the gain may come partly from other parts of it. [Orwig et al., "Mondrian", EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1709/)

In [our test on short pieces](../tests/short-pieces/), AI judges also ranked a one-line version of the rule no higher than no rule at all, and a step-by-step version higher. A person did not confirm the second part.

## 5. Does it work on people?

**Partly.**

- **Suspense makes stories more liked.** On a 7-point scale, plain versions of three stories averaged 2.60. Versions arranged for suspense averaged 4.70. Versions that left the ending open averaged 3.60, which is why the skill insists on a payoff. [Brewer & Lichtenstein, 1981](https://ideals.illinois.edu/items/17594)
- **Cause and effect helps memory.** Whether an event sat on the main causal chain explained 24% of what people recalled, but only 5% once other factors were counted. Eight short texts. [Fletcher & Bloom, *Journal of Memory and Language*, 1988](https://doi.org/10.1016/0749-596X%2888%2990052-6)
- **Signal words help locally.** Words of contrast such as "but" raised understanding of the marked sentence by 4.68 points, words of cause by 1.46 (borderline). Words of addition such as "and" lowered it by 2.58. There was **no** effect on understanding the whole text. [Kleijn, PhD thesis, Utrecht University, 2018, chapter 5](https://lint.hum.uu.nl/assets/kleijn-2018.pdf)

**And some evidence against big promises:**

- The shape of a story did not predict how much people liked it, across 639 self-published romance novels and the dialogue of 18,074 films. The study measured word patterns, not plot. [Boyd, Blackburn & Pennebaker, *Science Advances*, 2020](https://www.science.org/doi/10.1126/sciadv.aba2196)
- Teasing headlines did not win. Plain headlines got 84 clicks, teasing types 55 to 77, and plain ones beat four of the seven types. A second study found no difference. [Molina et al., CHI 2021](https://doi.org/10.1145/3411764.3445753)

This is why the skill promises a clear structure, not more clicks.

## 6. Can a skill make a model worse?

**Yes, so we tested for it.**

- Across 87 tasks, hand-written skills raised the success rate from 33.9% to 50.5%. But 13 tasks got worse.
- Shorter ones helped more: compact skills added 19.0 points and standard ones 21.5, against 0.7 for "comprehensive" ones. The groups had different tasks, and the last had only five, so read this as a hint. [SkillsBench, 2026](https://arxiv.org/abs/2602.12670)

This is why the skill is one short file, tells the agent when to step aside, and puts the user's brief above its own method.

## 7. How far to trust AI judges

AI judges are weak at judging creative writing. On 48 stories, three 2023 models agreed with expert readers about as often as chance (kappa between -0.006 and 0.035). [Chakrabarty et al., "Art or Artifice?", CHI 2024](https://arxiv.org/abs/2309.14556)

## What nobody has shown

We looked for these and found nothing:

- a test of but/therefore on AI-written stories, ads, launch videos or emails;
- a link between the rule and real watch time or sales.

If you know of one, please open an issue.

## Where the rule comes from

- **Aristotle**, *Poetics*: the worst plots are the episodic ones, where scenes follow each other without needing to.
- **E. M. Forster**, *Aspects of the Novel*, 1927: in a story we ask "and then?", in a plot we ask "why?".
- **Frank Daniel**, screenwriting teacher, credited by Randy Olson with an early form of the rule.
- **Trey Parker and Matt Stone**, in a New York University class filmed in 2011: [the clip](https://www.youtube.com/watch?v=j9jEg9uiLOU&t=47s). The class visit was [reported by Playbill](https://playbill.com/article/the-book-of-mormon-writers-surprise-students-at-nyu-com-182431).
- **Randy Olson**, *Houston, We Have a Narrative*, 2015: And, But, Therefore. His version allows one "and" to set the scene before the first "but".
