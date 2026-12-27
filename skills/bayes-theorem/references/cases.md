# Worked cases

Use only the case that fits. Keep these illustrative inputs separate from real estimates.

## An alert fires after a release

**Should we pause a rollout?** Suppose 1% of comparable releases have a serious defect in the first hour. The monitor flags 90% of defective releases and 5% of the rest. A page and a dashboard badge both came from that monitor.

**Estimate.** A flag raises the probability from 1% to **15.38%**. Out of 10,000 comparable releases, expect 90 flags among 100 defective releases and 495 among 9,900 healthy ones. That gives 90 / 585. Count the page and badge once.

**Decision.** Suppose a needless pause costs 1 unit, a missed defect costs 4, and correct choices cost zero. The threshold is 20%. At 15.38%, continuing has lower immediate expected loss than pausing. A further observation must be more than 1.375 times as likely with a defect as without one to cross the threshold.

**Check.** Among already flagged releases, suppose a trace pattern occurs in 80% of defective releases and 20% of healthy ones. A match gives 72 / 171 = **42.11%**. No match gives 18 / 414 = **4.35%**. Check the trace and pause on a match if the check costs 0.05 units including delay. This lowers expected loss from 0.615 to 0.342 units. The break-even cost is about 0.323 units.

**Sensitivity.** If credible subgroups have defect rates from 0.5% to 2% and the alarm rates stay fixed, the estimate after the alarm spans 8.29% to 26.87%. The decision changes at a base rate of about 1.37%. Find which subgroup the release belongs to. Follow any required incident procedure.

## A detection rate without a starting probability

**Request.** “Our alert fires on 80% of failed jobs and 10% of successful jobs. After an alert, is failure more likely than success?”

**Useful reply.** “An alert multiplies the odds of failure by eight. Failure becomes more likely than success only if more than 1 in 9 comparable jobs failed before we looked at the alert. How many failed out of all comparable jobs, including jobs with no alert?”

The 1 in 9 is a decision boundary. No estimate of the actual failure rate was needed.

## A dashboard shows a traffic drop

**Request.** “Search clicks dropped 25% after we changed titles. Did the change hurt us? Analytics traffic fell too.”

**Useful reply.** “The timing makes the title change worth checking. It does not show how often this drop would happen without the change. Clicks and visits can describe the same lost sessions. I can’t give a reliable percentage. Compare changed and unchanged pages on the same weekdays, queries, devices, and countries. Check impressions, position, and click-through rate. A drop in click-through rate confined to changed pages with stable impressions and position would strengthen the title explanation. A similar drop on unchanged pages would weaken it. Check tracking and reporting delays before acting.”

If the search platform changed its reporting method, separate the periods. A long history under the old method may no longer predict what the new report will show.

## A short run of weak results

Suppose 40% of comparable projects missed a milestone. A slow week occurred in 33% of the late projects and 30% of the on-time projects. One slow week moves the estimate to 0.132 / 0.312 = **42.31%**. It is a small change because the week is common in both groups. Check whether a critical dependency slipped. Avoid counting every slow day as a separate event.

## A forecast changes when a report is corrected

Start with the release example. An analyst now reports that the false alarm rate was 10%, replacing 5%. Recompute from 1% with the corrected rate. Expect 90 real and 990 false alarms, so the revised probability is **8.33%**. The correction replaces a parameter. It is not another alarm.

For a recurring forecast, return a line the user can reuse. Fill in the observation window, the result that will settle the question, prior, distinct evidence already used, updated estimate, action rule, and next review. Preserve the original estimate when the outcome arrives. Check calibration over comparable resolved forecasts. A single miss does not show whether a probability was well estimated.

## Understanding Bayesian Updates

### Sequential evidence

One of eight servers sent a bad request. What is the chance that it was server 3? Start with **1/8**. The log shows that the request came from the group of four servers that includes server 3, so the chance rises to **1/4**. Two of the other servers in that group were off at the time. The chance is now **1/2**.

This works when the remaining servers are equally likely. If one server handles more traffic, start with its share of the traffic instead. If a person chooses which clue to report, check how often they would report that clue for each possible server.

### Base rate fallacy

Suppose a check flags 80% of fake signups and 8% of real signups. Assume 3% of the signups that it screens are fake. These figures are hypothetical.

| Group | Flagged | Not flagged | Total |
|---|---:|---:|---:|
| Fake | 240 | 60 | 300 |
| Real | 776 | 8,924 | 9,700 |
| Total | 1,016 | 8,984 | 10,000 |

Of the 1,016 flagged signups, 240 are fake. The probability that a flagged signup is fake is **240 / 1,016 ≈ 23.62%**. Most flagged signups are real because the group of real signups is much larger.

### Calculation accuracy

Check which group each rate describes. Apply the 80% detection rate to the 300 fake signups. Apply the 8% false alarm rate to the 9,700 real ones. This gives 776 false alarms per 10,000 signups, or 7.76% of the full group.

Use the share of fakes among the signups that the check screens. The share of fakes among all existing accounts answers a different question.
