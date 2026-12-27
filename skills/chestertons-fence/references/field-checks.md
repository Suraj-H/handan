# Practical checks for uncertain changes

Use the closest case. These are examples, not evidence about the user's situation.

## Two things appear to do the same job

Draw the shortest path from each input to the outcome. Mark where each check runs and what already happened before it ran. Include callers outside the usual path.

Example. A registration handler looks up an ID before inserting it. A second check sends a notification only if the insert created a row. Removing both checks can leave one row and send two notifications. A preliminary lookup can also miss a concurrent write.

- Try one new request, a retry, and overlapping requests for the same ID. Compare returned results, stored rows, and notification counts.
- If the insert reliably reports who created the row, try removing just the lookup. If a duplicate throws, check the caller's expected response before removing anything.
- Check the limits of the result. This test cannot show that notifications survive a crash between the write and the send.

## Two changes pass separately

Test the final combination. Identify which branches bypass a check. Give a decision for the set and specify whether the order matters.

In a fictional magazine, a daily job and an archive job export articles. Both the daily job and a shared builder checked approval. The archive job called the builder directly. Only articles 3 and 8 had approval. Article 8 belonged to 2025. Article 5 lacked approval and article 9 had no status.

| Removed check | Daily test | All years, daily path | 2026 archive path |
| --- | --- | --- | --- |
| Neither | Pass | 3, 8 | 3 |
| Daily only | Pass | 3, 8 | 3 |
| Shared only | Pass | 3, 8 | 3, 5, 9 |
| Both | Fail | 3, 5, 8, 9 | 3, 5, 9 |

**Remove only the daily check.** The shared check covers both paths. Add an archive export test that expects only article 3. The daily test used articles 3 and 5 on the daily path, so it could never detect a failure unique to archive exports.

## The dashboard shows zero

Ask what the counter actually counts. Distinguish zero attempts, zero blocked attempts, and zero failures after a block. Find an example that should appear in the data. Check that it does. If it is missing, fix the measurement before trusting the count.

Example. A nightly reconciliation report shows no corrections. Compare jobs scheduled, jobs completed, records examined, and differences detected. Replay one known mismatch offline. If it goes undetected, the blank report says little. If detected, check whether the window includes the relevant reporting cycle and whether another process covers the same cases.

## A safeguard costs more than it saves

Look for harm from keeping it. A queue that holds every edited event for approval may delay urgent corrections to a start time. Check which edits actually caused rework, which mistakes were prevented, and who waits. Trial a narrower rule in a replay. Compare missed errors and wait time across affected groups.

If a step only protects an obsolete format, verify the supported inputs, retained records, pending jobs and rollback versions that could still use it. When none need it and removal passes the boundary case, delete it. Do not add a replacement by default.

## The team agrees to remove a rule

Ask each affected role what happens at the next exception. Two groups can both want to cancel a meeting while each expects the other to decide disputed work.

Example. Route routine requests directly. For a disputed request, name the decision maker, a backup, and a way to challenge a decision. Walk the last dispute through the proposed process. Check whether the person with the loudest voice gains control or someone quietly picks up unpaid work.

## An inconvenient step sends a signal

Ask who notices the effort, what they infer, and what action follows. Test whether the signal is reliable and whether a cheaper one works.

Example. An incoming volunteer relies on a handoff message as evidence that someone checked the equipment. A scheduled message proves only that the clock advanced. Try recording the actual check and sending the message automatically. Simulate a missed check. The recipient should see that the status is unknown.

## A habit comes back in another form

Use the person's account of the last occurrence. Identify the cue, the immediate benefit, and what they want to change. If the benefit is unclear, ask what they would miss.

Example. Someone scrolls at night to talk to friends. Try moving that conversation earlier while keeping a quiet bedtime. Track their chosen bedtime, whether they still feel connected, and time spent on substitute apps. If the behavior moves, revisit the unmet need. Do not treat a drop in one app's usage as the whole outcome.
