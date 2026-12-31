# handan

**handan** (判断) is Japanese for judgement or decision. It is a set of skills that help an AI agent think before it answers. They work in Claude Code, Codex, Gemini CLI, Cursor and other agents that read the [Agent Skills](https://agentskills.io) format.

- **bayes-theorem** asks: how much should this evidence change my mind?
- **chestertons-fence** asks: why does this exist, and what breaks without it?
- **first-principles** asks: what is really necessary, and what is only an assumption?
- **learning-through-play** asks: what happens if I change this?
- **tit-for-tat** asks: how should I respond to what they did?
- **reciprocity** asks: what can I offer or ask that is good for both sides?
- **ooda-loop** asks: what should I do now, and when should I change course?
- **experts-vs-imitators** asks: what have they really shown, and what is only a good explanation?

New skills come one at a time, after each one passes its tests.

## Install

Pick one route for each agent. Two routes give you every skill twice.

| Agent | Command |
| --- | --- |
| Any agent | `npx skills add Suraj-H/handan` |
| Claude Code | `claude plugin marketplace add Suraj-H/handan`<br>`claude plugin install handan@handan` |
| Codex | `codex plugin marketplace add Suraj-H/handan`<br>`codex plugin add handan@handan` |
| Gemini CLI | `gemini skills install https://github.com/Suraj-H/handan.git --path skills` |

To install one skill, use `npx skills add Suraj-H/handan --skill reciprocity`.

## The skills

You do not have to name a skill. Ask your question, and the agent loads the skill if it fits. In Claude Code, the plugin shows each skill as `handan:<skill>`, for example `handan:bayes-theorem`.

| Skill | Use it when | Try this |
| --- | --- | --- |
| [bayes-theorem](skills/bayes-theorem/SKILL.md) | New evidence arrives and you must update a forecast or a claim | "Our fraud rule flagged this order. The rule also flags many good orders. How worried should I be?" |
| [chestertons-fence](skills/chestertons-fence/SKILL.md) | You want to remove or simplify something, and you are not sure why it exists | "Nobody remembers why this database index exists. Can I drop it?" |
| [first-principles](skills/first-principles/SKILL.md) | You doubt a plan, a cause or a requirement, and you want the simplest way to the goal | "Everyone says we need Kafka for this. Do we?" |
| [learning-through-play](skills/learning-through-play/SKILL.md) | You want to learn by trying things, or to prepare a hands-on session for others | "I want to understand race conditions by messing around with one, not by reading about it." |
| [tit-for-tat](skills/tit-for-tat/SKILL.md) | Someone broke an agreement, came back after a mistake, or waits for you while you wait for them | "The agency missed the deadline twice and has now delivered. Do I give them the next project?" |
| [reciprocity](skills/reciprocity/SKILL.md) | You want to offer, ask for, accept or refuse something, and keep it fair | "We give a free audit and then nobody buys. Should we keep doing it?" |
| [ooda-loop](skills/ooda-loop/SKILL.md) | The situation changes while you decide, or your last move did not work | "We rolled the release back ten minutes ago and checkout is still slow. What now?" |
| [experts-vs-imitators](skills/experts-vs-imitators/SKILL.md) | You must decide how far to rely on a person, a claim or an AI answer, or you want to test yourself | "This SEO consultant sounds very convincing. What can I ask to find out if they have really done this work?" |

first-principles and chestertons-fence work well together. Use first-principles to find what the goal needs. Use chestertons-fence before you remove what is there now.

reciprocity and tit-for-tat are close. Use reciprocity to make or answer an offer. Use tit-for-tat when an agreement is broken or repaired.

ooda-loop and bayes-theorem are close too. Use ooda-loop to choose the next move and the time to check it. Use bayes-theorem to work out how likely something is.

experts-vs-imitators and bayes-theorem work well together. Use experts-vs-imitators to check what a person or a source has really shown. Use bayes-theorem to work out how much that should change a number.

## Example: bayes-theorem

**You ask:** "Our signup monitor paged me and the dashboard badge also went red. Both read from the same check. About 2 in 100 days had a real outage. The check goes red on 85% of outage days and on 6% of normal days. A needless rollback costs 1 hour. Missing a real outage costs 3 hours. Should I roll back now?"

**The agent answers, in short:**

- Not yet. The chance of a real outage is about 22%, up from 2%.
- The page and the badge come from the same check, so they count as one signal.
- A rollback pays off only above 25%. Try a real signup first. If it fails, roll back.

## Example: chestertons-fence

**You ask:** "This clean-up deletes the 'already refunded' check in the nightly job, because the payment call has a fixed key that stops duplicates. It also makes that key random, so that support can retry. Each change looked fine alone, and CI is green. Can I merge?"

**The agent answers, in short:**

- No. Each change removes the protection that the other one depends on. Together, they can refund the same order every night.
- CI is green because the test runs the job only once.
- Keep the check, keep the key fixed, and add a test that runs the job twice.

## Example: first-principles

**You ask:** "Our 9:00 report was late on 3 of the last 10 Mondays. The team wants 8 weeks to move the job to Kafka. The job waits for a partner's file, due at 8:30. On the late days it came at 8:41, 8:44 and 8:50. The build takes 25 minutes, and the emails take 4. Should I approve it?"

**The agent answers, in short:**

- Not now. All three late reports followed a late file, and Kafka cannot make a partner send it sooner.
- A file at 8:50 leaves 6 minutes for a 25-minute build. Nobody has measured where those 25 minutes go.
- Prepare your own data before the file arrives, then replay the 8:50 Monday. If the build takes 6 minutes or less, you do not need the new system.

## Example: learning-through-play

**You play with a tiny booking system:** one seat is left, and your rule is that the server checks the seat only when a page loads. "Rewind. This time Asha reloads her page first. Then Ben pays, then Asha pays. What do I see?"

**The agent answers, in short:**

- Asha's page still says 1 seat, because nobody has paid yet.
- Ben pays. Asha pays. Now one seat has two paid bookings.
- Your move: put Asha's reload somewhere else, or change anything you like.

You play first. The agent explains only when that is useful.

## Example: tit-for-tat

**You ask:** "Our design agency missed three cutoffs in a row, and today they were on time. They want us to hold tomorrow's slot before their files arrive. On Monday we moved the upload folder and told them late. I wrote to them that two on-time deliveries bring early holds back. Write my reply."

**The agent answers, in short:**

- Thank them, and confirm that today's files passed.
- Do not hold tomorrow's slot early. Today was the first on-time delivery, and one more brings early holds back.
- Monday was your mistake, so say it. They missed two cutoffs, not three.

## Example: reciprocity

**You ask:** "We did 20 free homepage reviews, one hour each. 3 people became clients, and each one left us ₹5,000 after costs. Our time is worth ₹1,200 an hour. My partner wants to ask for a call in return for the free review. Should we keep doing the reviews? Should we ask for the call?"

**The agent answers, in short:**

- Not in this form. The reviews brought in ₹15,000 and cost ₹24,000 of your time.
- You need 5 clients from 20 reviews, or about 37 minutes for each review. Try a shorter one, with a limit.
- Do not ask for a call in return, because you promised a free review. Offer the call as a next step that they can ignore.

## Example: ooda-loop

**You ask:** "Our new login page went live at 11:00, and logins began to fail. We switched it off at 11:20. The failures only fell from 14% to 8%, so the team says that the page was half of the problem. They want to undo yesterday's library update too. That takes 40 minutes and logs everyone out. The app is at 2%, which is normal. The website is still at 14%, and it keeps the on/off setting for 60 minutes, unless we clear its cache. Clearing takes 2 minutes and is safe. Should we do it?"

**The agent answers, in short:**

- Not now. The 8% is an average: the app is back to normal, and the website has not changed at all.
- The website probably still shows the new page. Clear its cache first, and make sure that the old page is back.
- Count again at 11:45. If about 2% fail, leave the library alone. If it is still near 14% with the old page, look at the library next.

## Example: experts-vs-imitators

**You ask:** "We need one person to rebuild our checkout alone. Meera explains everything clearly. Her case study shows 40 buyers from 2,000 visitors in March and 90 from 3,000 in April, so sales conversion went up by 50%. The shop also cut its prices by 20% on 1 April, and its own developers built the pages while she reviewed them. Karan was hard to follow. His log shows a test with random visitors: 400 of 20,000 bought with the old checkout, and 460 of 20,000 with the new one. His name is on the code. My partner wants Meera. Is my partner right?"

**The agent answers, in short:**

- Not on this evidence. The 50% is correct, but the price cut can explain some or all of it. Meera has shown that she can explain and review. Nothing here shows that she can build a checkout.
- Karan's 15% is smaller, but both checkouts ran at the same time, and his name is on the code. A bad talk does not cancel that.
- Ask Karan's shop which parts he built himself. Then pay him for one small task, such as a failed payment, before you give him the full job.

## Tests

The test prompts are in [evals](evals/README.md). You can run them yourself. The scripts and the links are checked on every change.

## What is in a skill

```text
skills/bayes-theorem/
├── SKILL.md             the instructions that the agent loads
├── references/          the method and worked cases, opened only if needed
├── scripts/bayes.py     a small calculator, Python 3 with no packages
├── assets/icon.svg      the icon
└── agents/openai.yaml   the name and the starter prompt in Codex and ChatGPT
```

tit-for-tat also has a small script that compares game rules. The two scripts make no network calls and write no files. Read a skill before you install it, as you would read any code.

## Help improve them

A skill gave a bad answer? [Open an issue](https://github.com/Suraj-H/handan/issues/new?template=skill-problem.yml) with your exact prompt. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

[MIT](LICENSE)
