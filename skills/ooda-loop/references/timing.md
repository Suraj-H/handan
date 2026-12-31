# Can the next observation change the outcome in time?

## Work back from the deadline

Use the user's times and a common clock. Distinguish when an event happened, when someone can see it and when a response can take effect.

- Find the last useful result time. Subtract the time to decide, start and finish the fallback from the outcome deadline. Include approvals, handoffs and recovery time where they apply.
- Compare that time with the earliest reliable result. Include time to apply the first action, expose enough cases, see an effect and receive the data. Map which steps truly depend on the result. Run independent preparation in parallel when authorized. Budget for the longest dependent sequence, including the final handoff.
- If the result would come too late, see if you can move preparation earlier. Reserve capacity, pause expansion, use a direct observation or start the safest fallback. Check the cost and authority first. A fast proxy may justify protection while the actual outcome is pending.
- With a range, check both ends. Include the time to read a result and act on it. A result due exactly at the cutoff leaves no slack. If only the optimistic case fits, say so. With no usable estimate, give the break-even time or an event that would force a choice. Label any proposed margin.

## When waiting changes the work left to do

Example with steady rates and one queue. At 19:14, 42 guests are waiting outside a concert. Each minute 12 join and 9 get in. A second door takes 4 minutes to open and lets in 9 more per minute. The queue must clear by 19:30.

**Open the second door now.** Waiting 4 minutes for the next count would miss the deadline under these assumptions.

| Delay before opening | Queue when the door opens | Net cleared per minute | Projected clear time |
| --- | ---: | ---: | --- |
| None | 42 + 4 × 3 = 54 | 18 − 12 = 6 | 19:27 |
| 4 minutes | 42 + 8 × 3 = 66 | 18 − 12 = 6 | 19:33 |

Each minute of delay adds a minute of waiting and another half minute to clear the extra three people. The 3 minutes of spare time allow only 2 minutes of delay. This is an estimate. Two doors that share one bag check could cancel the gain.

**Check again at 19:20.** If the door opened at 19:18 with 54 waiting, expect about 42 left. Suppose 54 are still waiting and arrivals stayed at 12 per minute. The door opened but total entries only matched arrivals. To clear by 19:30 now requires 12 + 54/10 = 17.4 entries per minute. Look for the slow step, such as a shared bag check, and get help there. Count guests inside from all doors to detect a queue moved out of view.

## If a loop stalls

| What happened | What to check or change |
| --- | --- |
| More research keeps producing the same recommendation | Name an observation that would change it. If none is feasible in time, act within the limits. |
| Both explanations predict the same signal | Choose a point where their predictions differ. If the action is the same either way, defer the diagnosis. |
| The change was announced but the outcome did not move | Check rollout, actual exposure, elapsed time and reporting delay before judging the idea. |
| Two changes overlapped | Look for a comparable group exposed to only one. If none exists, report the joint result and limit the causal claim. |
| A faster report still leaves the team late | Compare time spent detecting, interpreting, authorizing, acting and seeing the result. Reduce the largest avoidable delay. Check the end-to-end time again. |
| The team keeps switching back and forth | Check noise, missing data and delayed effects. Require a meaningful change before reversing again, except when a safety limit is crossed. |
