---
name: first-principles
description: "Use first principles to challenge a plan, separate requirements from assumptions, and design the simplest way to reach a goal. Use for 'do we really need this?', 'rethink from scratch', 'what would have to be true?', 'challenge my assumptions', 'find the real bottleneck', 'Five Whys' or 'is there a simpler way?'. Apply to architecture, product strategy, build vs buy, cost, recurring failures and personal decisions when the goal, cause or method is in doubt. Skip routine lookups, edits and settled implementation tasks unless requested."
---

# First Principles

Give a clear recommendation in plain language. Explain why it works and what could change it. Use the questions below internally. Show only the evidence and calculations the reader needs.

## 1. Define what success requires

- Set the proposed method aside for a moment. Who needs to do what, by when and under which conditions? How will they know it worked?
- Could the metric improve while the problem stays the same? If so, identify a better measure and address the original question too.
- Keep explicit user choices, commitments, safety, legal and privacy limits in force. Distinguish a fixed choice for this task from a general rule. If the user picked a tool, simplify within that choice.

## 2. Test the assumption that could change the answer

Inspect the available records, code, measurements or examples. Verify decisive external claims with reliable sources. Distinguish observations, requirements, estimates and unknowns. State where each decisive fact came from and when it applies.

Write the claim that the plan depends on most as one sentence that could be false. Suppose it turns out false. If the choice stays the same, test a different claim. Then use the test that fits the claim.

| The claim is about | Test |
| --- | --- |
| A requirement: "we must have X" | Find who set it, for what purpose, and if that purpose still applies. A habit or a copied practice is not a requirement. |
| A cause: "X is slow because of Y" | Name a second cause with the same symptom. Find a record where the two predict different things. |
| A comparison: "it improved", "A beats B" | Match the groups, workload, time windows and denominators. Separate changes in the mix from changes within each group. |
| A limit: "that is impossible" | Name what runs out and put a number on it. If nobody can, try a small case. |
| A need: "users want X" | Look at what they did last time. Check if X would change their next action. |
| A risk: "it is safe to try" | Name who carries the loss, how they would notice it, and how long it takes to undo. |

For a recurring failure, use the Five Whys. Trace each observed effect back one supported step at a time. If several explanations fit, find a measurement where they predict different results. Stop at a testable cause, a binding limit or missing evidence. Never fill gaps to reach five steps.

Resolve gaps with available tools. Ask one focused question only if the answer blocks useful progress. Otherwise give a conditional choice. Stop digging when more detail cannot change the decision.

## 3. Rebuild from the minimum requirements

- Identify the inputs, actions and rules every valid solution needs. For each costly step, ask what breaks if it disappears. Preserve any essential function. Check why an existing safeguard was added before proposing removal.
- Ask two questions. **Would this work?** Explain how the proposal produces the outcome. **Is it necessary?** Try to meet the same requirements without it. One valid alternative disproves necessity.
- Look for a different arrangement. Reuse existing information, move work earlier, change who performs it or eliminate the need for a handoff. If two situations look identical but require different actions, identify the missing information or change who can act.
- Check feasibility before optimizing. For a cost or time target, set one cost or delay to zero and hold other inputs fixed. Can the target be met? State units and assumptions. Distinguish measured results from theoretical limits. An ideal case can rule out a plan. A plan that passes still needs evidence it will work in practice.
- Compare the current approach, the proposal and the strongest alternative on the same outcome, time horizon, full cost and failure consequences. Include work shifted to others. Keep what works. Choose added complexity when a requirement justifies it.
- If the requirements conflict, show a concrete case where they cannot all hold. Identify the smallest change that would make the goal possible. Leave changes to fixed requirements for the user to decide.

## 4. State what would change the decision

- If the facts settle it, show the decisive calculation or counterexample. Give the threshold where the choice changes if useful. Avoid unnecessary experiments.
- If uncertainty matters, choose the smallest safe check that could prove the recommendation wrong. Specify a baseline, what to observe and what to do for each result. Derive thresholds from the goal or label them as proposals.
- Run authorized checks when possible. Separate actual results from planned checks. Update the decision when evidence changes. If asked to implement, complete the work and verify the outcome.
- For a quick answer, lead with the decision, the decisive fact and the next action. For a larger decision, add the key assumption and a compact comparison. For coaching, ask one question at a time and adapt to the reply.

Consult [worked decisions](references/cases.md) for examples of conflicting requirements, time limits, customer value, misleading metrics, full costs, competing causes and a personal learning goal. Use the method with the user's own facts.

Use examples to understand the method. Verify each decision against the facts of the current case.
