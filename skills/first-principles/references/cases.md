# Worked decisions

Use the closest example for its method. All cases are fictional. Check the actual inputs before applying a result.

## Can two offline counters prevent a second meal box?

**Request.** Let guests collect a meal box at either counter. Each counter has a local copy of the guest list and a stack of boxes. The computers cannot communicate. A guest can present the same code twice. Each guest must receive only one box.

**Decisive fact.** Counter B sees the same code and the same local record whether counter A handed out the box or did nothing. Those two situations require different decisions. A more detailed code cannot tell B which occurred. A later comparison can detect the error only after it happens.

**Decision.** Keep both counters as entry points. Assign each guest to one issuing counter and route the request there. A guest can stay put if a helper brings the box over. Check that the issuing counter records collection once, including during a local retry. Account for the extra walking and queues.

**When to change.** If either counter must issue independently, the rules conflict. A shared record that allows only one claim can solve this while connected. Define what to do during loss of contact. Try simultaneous scans and a retry after a lost reply before rollout.

## Can a rewrite make a report finish in ten seconds?

**Evidence.** One 24-second trace shows a 16-second wait, 5 seconds reading data and 3 seconds rendering, in sequence.

**Decision.** Skip a renderer rewrite for this target. Instant rendering would still leave 21 seconds in that trace. Keeping the read and render times leaves at most 2 seconds for waiting. The wait is a place to investigate. Its cause is unknown.

**Check.** Replay comparable bursts. Measure each job from start to finish with its own stage times. If jobs still miss the target with no wait, examine those jobs separately. Calculate the 95th percentile from the total times of individual jobs. Adding separate stage percentiles can give a misleading result.

## Should we match a competitor's live dashboard?

**Evidence.** Editors choose pages to update on Mondays. The source publishes one snapshot per day. Editors spend most of the meeting finding what changed.

**Decision.** A minute-by-minute refresh cannot create a new observation. Compare the two latest relevant snapshots and send a short list of changed pages before the meeting. Link each change to its source and date. Keep the dashboard for investigation.

**Check.** On comparable page sets, compare time to choose the right action and count important changes missed. Revisit faster ingestion if editors can act sooner and fresh data is available. More dashboard visits alone say little about the decision.

## Did our page edits improve discovery in AI answers?

**Claim.** Our edits increased brand visibility by 92%. The team also changed the prompts. Each prompt produced one answer.

| Prompts | May mentions | June mentions |
| --- | --- | --- |
| Named the brand | 18 of 20 (90%) | 45 of 50 (90%) |
| Did not name it | 8 of 80 (10%) | 5 of 50 (10%) |
| Overall | 26 of 100 | 50 of 100 |

**Decision.** Report that 10% of answers to unbranded prompts mentioned us in each sample. The overall rate rose by 24 percentage points, about 92% relative. Apply May's mix to June's rates and the result is 20% × 90% + 80% × 10% = 26%. The mix accounts for the entire increase. The effect of the edits remains unknown.

**Check.** Compare identical unbranded prompts where available. For the next change, hold the prompts and model settings fixed, repeat the runs and compare the change against similar pages left untouched.

## Can we build a cheaper service?

**Evidence.** Buying costs ₹12,000 per month. Building costs ₹60,000 once, ₹2,000 per month to host and an estimated four support hours per month at ₹1,500 per hour. Assume equal coverage and a 12-month decision.

**Decision.** Keep buying for this period. Buying costs ₹144,000. Building costs ₹156,000. At ₹4,000 monthly savings, the build cost takes 15 months to recover, before any migration or incident costs.

**When to change.** Both options cost the same at 3 hours 20 minutes of support per month. Building saves money in year one below that average. Check actual support time, coverage and transition costs before switching.

## Do late confirmation emails mean we need more workers?

**Evidence.** We know when each order was placed and when the email reached the inbox. We have no intermediate timestamps.

**Decision.** Compare late and normal messages by ID. On a common clock, locate order, enqueue, worker start, provider acceptance and delivery. Provider acceptance alone does not prove inbox arrival.

**Check.** If time in the queue explains the difference, check worker use and downstream limits before adding capacity. If the delay follows acceptance, inspect delivery events. If both contribute, measure both. Do not assign an unmeasured interval to one cause.

## Must I study for an hour to learn Japanese?

**Evidence.** An uninterrupted hour is unavailable. The immediate goal is to order at a café and understand one follow-up. Required practice time is unknown.

**Decision.** Try the interaction once without notes. Use a break to practise the part that failed. If you can place the order but miss the reply, practise listening to different follow-up questions.

**Check.** Try again with an unfamiliar menu and a different reply. Judge success by completing the exchange. If a short session does not help, change the exercise or schedule before drawing a conclusion about ability.
