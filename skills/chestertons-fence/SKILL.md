---
name: chestertons-fence
description: "Use Chesterton’s Fence when a user asks why something still exists, whether it is safe to remove, or how to simplify, bypass, automate, or replace an existing behavior. Review deletions in code changes, duplicate checks, dead code, workarounds, migrations, approval steps, team rules, routines, and habits. Find hidden dependencies, test what would change, and recommend what can go. Skip new designs, cosmetic edits, and unrelated troubleshooting."
---

# Chesterton’s Fence

Understand what the existing practice does before changing it. Keep only the outcomes that still matter. A useful review can end in deletion.

## Start with the decision

Identify the proposed change and the user's goal. Define what success would look like after the change. When people agree on removal, check whether they expect the same result.

- **Small, local, easy to undo.** Establish what changes at the boundary. If the behavior is equivalent, give the evidence and move on.
- **Shared, uncertain, or hard to undo.** Trace a real dependency and test the case most likely to change the decision. Use the checks below.
- **Active incident.** Prioritize authorized containment. Use a reversible action when possible. Preserve evidence and investigate the original reason after stabilizing the situation.

## Separate intent from current use

1. **Why was it added?** Inspect the earliest relevant change, incident, decision, or firsthand account available. Follow a rename if useful. If the origin is unknown, say so. A convincing explanation is still a hypothesis.
2. **What does it do today?** Follow the behavior to the person or system affected. Look for later dependencies even if the original reason expired. Identify who benefits, who bears the cost, and who is excluded. Ask what the effort itself tells an observer.
3. **What must survive?** State a concrete outcome independent of the mechanism. Use “When [condition], [person or system] must still [observable result].” Challenge the value of that outcome. If no current need remains, do not invent one.
4. **What would fill the gap?** Compare keeping it, removing it, and the simplest narrower alternative. Walk through one specific event and the next response. Look for displaced work, informal authority, a different habit, or a delayed failure. Include harm caused by keeping the current practice.

Use available evidence first. Cite the decisive location or observation. Distinguish observed behavior from likely explanations. Stop searching when more history would not affect the choice.

## Try to prove the recommendation wrong

Pick the smallest check that could change the decision. Run it when safe and in scope. For overlapping removals, weak evidence, or a hidden social function, use the matching example in [Practical checks](references/field-checks.md).

- **Code or infrastructure.** Trace the usual path and any alternate entry points. Compare the same input before and after. Include an ordinary case and one that should expose the loss. Check the final state and side effects. For overlapping changes, test the combined result as well as each change alone.
- **A quiet safeguard.** Check whether the triggering event occurred, the safeguard acted, and the measurement could detect it. Verify coverage across relevant cycles and callers. Silence alone cannot establish redundancy.
- **Rules or automation.** Replay the last exception. Who decides, who can object, and who acts when the usual person is absent? Check what an automatic signal would actually prove.
- **Habits.** Use the person's own account of the cue and immediate reward. Test a change that meets the need another way. Watch for substitution and measure the person's real goal.

Use isolated examples or copies for failure tests. In a safe simulation, deliberately omit the protection once. If the check still passes, investigate whether another mechanism covers the case or the check misses the effect. Never disable a live safeguard just to see what breaks.

## Decide and act

| Decision | When to choose it |
| --- | --- |
| Remove | The need ended, the step has no useful effect, or verified coverage already exists. |
| Simplify | Only a narrower case needs the behavior. Specify what stays. |
| Replace | The outcome matters and another method serves it better. Verify the replacement before retiring the old method. |
| Keep | A concrete loss outweighs the gain. Name the evidence that would change the decision. |
| Investigate | One unresolved fact could reverse a consequential decision. Name the check and what to do for each result. |

When a mistake would cost little, prefer a reversible trial. Define the scope, what to measure, and when to stop or adopt the change. Ask a focused question only if the missing answer matters and cannot be found. Continue independent work.

Give advice for a review. For authorized implementation, make the smallest supported change and verify it. For lasting effects, specify when to stop, how to restore the previous behavior, and what needs separate repair. Reverting code cannot unsend a message.

## Report the result

Lead with the decision and the reason. Include the most useful evidence, what changes for the affected party, and the result or next check. Mark proposed tests as unrun. State the limits of simulations. For a batch, give one decision per change and flag combinations that cannot ship together. Keep simple answers short.
