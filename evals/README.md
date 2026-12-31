# Tests

## 1. Does the skill load when it must?

`routing.json` has 42 prompts: 4 for bayes-theorem, 5 for chestertons-fence, 4 for first-principles, 4 for learning-through-play, 4 for tit-for-tat, 4 for reciprocity, 4 for ooda-loop, 4 for experts-vs-imitators, and 9 that must load no skill.

Test of version 0.8.0, 31 December 2026. A Claude model saw only the skill names and descriptions, then chose a skill or none for each prompt. We fixed the labels before the test.

| Prompts | Correct in each of 2 runs |
| --- | --- |
| 4 for bayes-theorem | 4 of 4 |
| 5 for chestertons-fence | 5 of 5 |
| 4 for first-principles | 4 of 4 |
| 4 for learning-through-play | 4 of 4 |
| 4 for tit-for-tat | 4 of 4 |
| 4 for reciprocity | 4 of 4 |
| 4 for ooda-loop | 4 of 4 |
| 4 for experts-vs-imitators | 4 of 4 |
| 9 for no skill | 9 of 9 |

In versions 0.3.0 to 0.5.0, "We give a free audit and then nobody buys. Should we keep doing it?" loaded first-principles. Since 0.6.0 it loads reciprocity, as planned.

The second run had the skills and the prompts in a different order. The test makes the model choose. In real use a model can also skip the skill and answer directly, so expect lower numbers.

## 2. Answer tasks

Each skill has two tasks with four checks each: a first task in `evals/<skill>` and a harder one in `evals/<skill>-hard`. Each check is one plain statement that is true or false for a reply. Two short tasks, `quiet-cold-email` and `quiet-failing-test`, must load no skill.

## 3. Are the scripts correct?

`tests/test_bayes.py` compares the calculator with the numbers in the worked cases of bayes-theorem. `tests/test_replay.py` compares the game script with the tables in tit-for-tat. Both run on every change.

## Run the tests yourself

```bash
claude plugin eval . --no-publish                                     # every case, with and without, 3 runs each
claude plugin eval . --case chestertons-fence --runs 1 --ablation none    # one quick run
```

Each run uses your own Claude account. Write down the model and the Claude Code version with every number, because both change the result.
