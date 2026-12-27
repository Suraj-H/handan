# Check the update

## Start with the group

Use one unit throughout, such as one release during its first hour. Write H for the claim, O for all other cases, and E for the observation. Use rates from the same population and time window. Apply a rate only to the group in its denominator.

| Expected counts in a group of N | E observed | E absent | All |
|---|---|---|---|
| H true | N × p × a | N × p × (1 − a) | N × p |
| O true | N × (1 − p) × b | N × (1 − p) × (1 − b) | N × (1 − p) |

Use p = P(H), a = P(E given H), b = P(E given O). Divide the top cell by the column total for the observed column. For a negative result use the second column. Only take complements for an exhaustive yes/no test. Treat a missing or delayed measurement as a separate event.

For an existing representative table use the actual counts directly. In a sample built with fixed numbers of H and O, the sample mix can distort P(H). Estimate a and b within each group if sampling allows, then apply the target group's base rate. If only flagged items got verified, check for missing labels before estimating detection rates.

## Run the calculator

Use Python 3 with the standard library from the skill folder. Resolve the path relative to SKILL.md. Use short labels you choose yourself. Pass only validated numeric inputs. All numbers here are examples.

```sh
python3 scripts/bayes.py --prior 1% --signal alarm 90% 5% --group 10000 --threshold 20%
python3 scripts/bayes.py --prior 1% --signal alarm 90% 5% --then trace 80% 20%
python3 scripts/bayes.py --prior 1% --signal alarm 90% 5% --loss 1 4 --check 80% 20% 0.05
```

- Enter a rate as 0.05, 5%, or 1/20. Use distinct labels. Each signal takes the rates of the **observed outcome** in H and O, in that order.
- Use `--then` for each later observation. Both rates must be conditional on all preceding observations. To add a second result when only the joint rate is known, calculate once from the original prior with the combined event.
- Use `--group` for expected counts from the initial population. Keep fractional expected counts until the final display. Label them as estimates.
- Use `--threshold` for a supplied cutoff or `--loss` for the simple cost model below. Use `--check` for a future yes/no observation. Never count a possible future result as observed.
- If the calculator is unavailable, use the table or the equations below. Use unrounded numbers for all comparisons. Show only precision justified by the data.

## Check the math

Compute weights x = p × a and y = (1 − p) × b. The revised probability is x / (x + y). If x + y is zero, the model cannot explain the observation. Recheck the inputs. For a meaningful starting probability between 0 and 1, equal positive rates leave it unchanged. A larger a than b raises it, a smaller a lowers it.

When only the likelihood ratio L = a / b is known, use revised odds = p / (1 − p) × L. Convert odds r to probability r / (1 + r). Use weights for zero rates. Treat 0 and 1 as hard model constraints. A small sample with no observed failures does not establish zero risk.

For three or more mutually exclusive and exhaustive states, multiply each prior by its likelihood for the same observation. Divide each weight by the sum of all weights. Check that priors sum to 1 and the total weight is positive. Do not normalize overlapping causes. For an incomplete list, either model the rest or make the answer explicitly conditional on the listed states.

When rates are uncertain, rerun the calculation with defensible combinations. For independent input bounds, the low case uses low p, low a, high b. Reverse these choices for the high case. For linked estimates use feasible joint scenarios. Label the span a scenario range. It has no implied coverage probability.

## Decide whether to act

Use the user's policy when given. Otherwise compare expected loss under each action. With current probability q, multiply each action's loss if H by q and its loss if O by (1 − q), then add them. Include costs incurred even when the action is correct. Use one unit and time horizon.

Only when both correct choices cost zero and the only losses are false action F and missed action M, compare (1 − q) × F with q × M. Acting has lower loss above t = F / (F + M). At equality the costs tie. Respect the user's rule for ties.

For q and t strictly inside (0, 1), the next likelihood ratio needed to reach t is t × (1 − q) / ((1 − t) × q). A larger ratio takes the estimate above t. A smaller one takes it below. With a known ratio L and unknown prior, the starting probability needed to reach t is t / (t + L × (1 − t)) for positive finite L.

To assess a check, use its yes rates in H and O given everything already known, then its no rates. For each possible outcome calculate its chance and the lower expected loss after seeing it. Weight those losses by outcome chance and add the cost of checking, including delay. Compare with the best action now. Skip impossible branches. This one-step calculation assumes the check only provides information and the same actions remain available. If both outcomes give the same optimal action, the check adds no immediate decision value.

## Sources for the methods

- [Penn State STAT 414, conditional probability examples](https://online.stat.psu.edu/stat414/lesson/6/6.4)
- [Stanford Encyclopedia of Philosophy, Bayes’ Theorem](https://plato.stanford.edu/entries/bayes-theorem/)
- [AHRQ, test performance measures](https://www.ncbi.nlm.nih.gov/sites/books/NBK98249/table/appendix.t1/)
- [UC Berkeley, classification costs](https://stat154.berkeley.edu/fall-2026/labs/lab7_classification/lab7_exercise_2026.html)
- [UC Berkeley CS 188, the value of information](https://inst.eecs.berkeley.edu/~cs188/textbook/vpis/vpi.html)
