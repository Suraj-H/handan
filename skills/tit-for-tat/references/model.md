# What Tit for Tat can and cannot do

## Explain the idea

Start by cooperating. In each later round, copy the other player's previous move. Anatol Rapoport used this rule in the [tournament entry](https://axelrod.readthedocs.io/en/latest/discussion/overview_of_past_tournaments.html) that won Robert Axelrod's first tournament. In a repeated exchange, what you do today can affect how the other person responds tomorrow. A response can feel fair even when you misunderstood what happened. Check the facts before you act.

In a standard simultaneous Prisoner's Dilemma, C means cooperate and D means defect. Each player earns more by choosing D regardless of the other player's choice. Both would do better at CC than at DD. These payoffs make D individually optimal in a single round. One-off human deals can have entirely different incentives.

| Rule | After seeing the other player choose D |
|---|---|
| Strict Tit for Tat | Choose D next. Start with C and return to C immediately after observing C. |
| Generous Tit for Tat | Sometimes choose C after D. Specify the probability before a numerical comparison. |
| Forgive once, used below | Choose C after the first observed D only. Then use strict copying. |
| Contrite response | Account for a mistake you made so you can accept the resulting response without starting another cycle. |

Strict Tit for Tat resumes cooperation as soon as the other player cooperates. A forgiving player can take the first step after a mistake. The example below uses one exception to show why timing matters. In real life, decide whether to try again based on the risk and what has changed.

## Show why timing matters

Read pairs as A then B. Both choose from the same previous round and observe actual moves. Both start at CC. Only B makes an execution error in round 2. B uses strict copying thereafter.

| A's rule | Round 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Strict | CC | CD | DC | CD | DC |
| Forgive once | CC | CD | CC | CC | CC |

Now change one fact. If **both** err in round 2, strict copying keeps them at DD. If only A forgives once, the next pairs are CD, DC, CD. They still alternate. Agreeing to play C together restores CC in this example. Against a known strict copier, two consecutive Cs by A also work with accurate observation and no further errors.

## Compare the cost

Use illustrative points of 3 for CC, 0 for CD, 5 for DC and 1 for DD, with the scoring player's own action first. Sum without discounting. Each score pair below gives A's total followed by B's.

| B's behavior | Rounds | A strict | A forgives once | Effect on A |
|---|---|---|---|---|
| Copies, no errors | 10 | 30, 30 | 30, 30 | Same |
| Copies, one error in round 2 | 5 | 13, 13 | 12, 17 | Loses 1 |
| Copies, same error | 10 | 23, 28 | 27, 32 | Gains 4 |
| Always chooses D | 10 | 9, 14 | 8, 18 | Loses 1 |

For five rounds, forgiving improves the combined score while costing A a point. Identify whose outcome matters. Compare the same opponents, horizon, payoffs and error schedule. Recompute both histories when a rule changes. Never replay a responsive player's old moves as if they were fixed.

## Reproduce or vary an example

For explicit game comparisons only, run the optional Python 3.9+ helper from the skill folder. It uses only the standard library.

```sh
python3 scripts/replay.py --rounds 5 --flip-b 2 --trace
python3 scripts/replay.py --flip-b 2
python3 scripts/replay.py --opponent defect
python3 scripts/replay.py --flip-a 2 --flip-b 2 --trace
```

The defaults are ten rounds and strict B. Set `--opponent cooperate` for unconditional cooperation. Repeat a flip flag for separate execution errors. A flip reverses the intended action after the decision. Set integer payoffs with `--payoffs 3 0 5 1` in CC, CD, DC, DD order. CC counts rounds of mutual cooperation. For other rules, private observations or random error rates, explain the changed assumptions and use a separate calculation. Without Python, use the table or trace by hand.

## Sources and limits

- [Stanford Encyclopedia of Philosophy, Prisoner's Dilemma](https://plato.stanford.edu/entries/prisoner-dilemma/) covers payoff assumptions and, in section 14, Axelrod's tournaments.
- [Wu and Axelrod, 1995](https://doi.org/10.1177/0022002795039001008) study generosity and contrition when actions can go wrong.
- [Glynatsi, Knight and Harper, 2024](https://doi.org/10.1371/journal.pcbi.1012644) tested 195 strategies. Rankings depended on the opponents and game conditions.

Use these studies to qualify claims about games. The decisions and messages in this skill are practical adaptations. Game scores cannot measure a person's trustworthiness.
