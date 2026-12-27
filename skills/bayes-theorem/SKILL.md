---
name: bayes-theorem
description: "Use Bayes’ theorem to revise a forecast or assess a claim after new evidence. Use for Bayesian reasoning, base rates, false alarms, likelihood ratios, test results, competing explanations, and questions such as “How much should this change my mind?” or “What evidence would change the decision?” Explain the math or reason without numbers when rates are missing. Skip routine debugging, generic advice, and ordinary arithmetic without an evidence update."
---

# Bayes’ Theorem

Answer the question first. Show what changed, why it changed, and what could change it again. Keep the explanation short. Use counts before formulas.

## 1. Define the claim

- State a testable claim H and what would settle it. Identify the unit, population and time window. For a decision, identify the options and any deadline.
- Compare H with all other cases. Name the strongest competing explanation. Ask **“How often would I see this same evidence if my explanation were wrong?”**
- For a follow-up, recover the last estimate and what it already includes. If a source corrects an earlier observation or rate, replace it and recalculate from the last valid state. Recheck any later rates that depend on the correction.

## 2. Check the starting point and the evidence

- Find a starting probability (prior) from comparable cases before the new observation. Prefer counts, dates and sources. Distinguish observed data, user estimates and hypothetical inputs. Never default to 50% because information is missing.
- Check whether the case was selected because of the signal. Separate a changed population, measurement process or incentive from a change in the underlying event. Rebuild the prior if old cases no longer apply.
- For each observation, compare its frequency with H and without H. Verify the denominator of each rate. “90% accurate” alone rarely supplies both rates. Check how the observation was selected or reported. Distinguish a quiet monitor from a broken one. Use the absence of a report only if its probability differs between cases.
- Trace each signal to its source. Count a copied report once. For related signals use joint rates or rates conditional on all earlier evidence under **both** alternatives. Multiply separate marginal rates only with justified conditional independence in both groups. Otherwise use the best supported update and label what remains unresolved.

## 3. Choose the simplest valid update

- **Counts available.** Among comparable cases with the observed result, divide the cases where H is true by all cases with that result. Check whether sampling distorted the base rate.
- **Rates available.** Let p be the prior, a the chance of this observation if H is true, and b its chance otherwise. Calculate `p × a / (p × a + (1 − p) × b)`. For a negative result use the rates of a negative result. Stop if the denominator is zero. Check the direction. Equal positive rates add no information. Avoid treating a rare observation as strong evidence just because it is rare.
- **Estimates uncertain.** Use defensible input ranges. Show which assumption could reverse the decision. Label scenario results. Keep input uncertainty separate from the probability of the event.
- **Rates missing.** Say which input is missing. Give a direction only if the comparison supports it. Explain what would distinguish the leading explanations. Use a break-even value if possible. Ask for the one missing input that matters most when it cannot be obtained directly. Never fabricate a percentage or convert a hunch into a likelihood ratio.

Use [the calculation guide](references/calculation.md) for odds, multiple hypotheses, sampling, sensitivity, thresholds and the value of a check. Use [the calculator](scripts/bayes.py) for binary models when available. From this skill's directory, for example, run `python3 scripts/bayes.py --prior 1% --signal alert 90% 5% --group 10000`. Supply rates in H, then outside H. Use `--then` only with conditional rates. Verify the answer with counts or odds. Round only at the end.

## 4. Turn the result into a useful answer

- Lead with the revised estimate and the prior, or a plain statement of what remains unknown. Show the decisive comparison and one material limitation. A probability alone does not prove a cause.
- For a decision, follow the user's action rule or compare the consequences of acting and waiting. Do not assume a 50% cutoff. Keep irreversible action separate from analysis. If the costs are unknown, give a conditional recommendation.
- Name the smallest practical check that could change the action. State which result would raise confidence and which would lower it. Include delay and cost when known. If no feasible result changes the action, say so.
- For repeated forecasts, include a short record the user can carry forward. Record the claim, deadline, prior, evidence counted, revised estimate and next review condition. Keep forecasts separate from later outcomes.
- For a teaching question, demonstrate one update with small counts and stop. For high-stakes decisions, verify real inputs with applicable reliable sources and identify limits. Keep hypothetical examples separate from personal advice.

See [worked cases](references/cases.md) for practical examples covering release alerts, traffic changes, weak signals, forecast corrections and probability calculations. Use only examples relevant to the request.
