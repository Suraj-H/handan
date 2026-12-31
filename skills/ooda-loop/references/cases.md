# Worked decisions

Use these fictional cases to see how one observation can change the next move. Use the current user's facts, limits and authority in real decisions.

## A paid student cannot see a registration

**First report.** An evening school updates its app. After the release, 23 of 250 distinct orders with confirmed payment show no class in the app. All are past the usual sync delay. A team member wants to replay all payment events.

**Now.** Hold the bulk replay. Check the 23 order IDs against the registration records and the data the app reads. If registration failed, a record will be missing. If the app has stale data, the record can exist even while the app shows nothing. A release nearby in time does not settle this. Avoid another charge or a duplicate place.

**New evidence.** All 23 orders have one valid registration each. The app's read model lacks 19. Four appear in both places.

**Update.** The missing registrations hypothesis failed for these orders. Split the cases. If authorized, use the existing safe refresh process on one of the 19 and check the student's view after the next completed sync. Inspect the other four separately for display or account issues. A refresh that changes the read model but leaves the app wrong is an incomplete repair.

**Close.** Verify that each affected student can see the right registration and that each order still has one valid place. Check a fresh group for recurrence before closing. Recovery does not establish what caused the fault.

## An AI visibility report falls by half

**First report.** Yesterday a brand appeared in 12 of 40 scheduled answers. Today it appeared in 6. The team wants to rewrite the site today.

**Check the measurement.** Only 20 requests returned usable answers today. Among those same 20 prompt and provider pairs, yesterday had 4 mentions. The other 20 had 8 yesterday and no answer today.

**Decision.** Investigate response failures first. Report both figures. Delivered mentions per scheduled request fell from 12/40 to 6/40. Among pairs with answers on both days, mentions went from 4/20 to 6/20. Neither establishes a change in content quality. Today's missing answers could differ from the rest.

**Next check.** Keep failed attempts in the original report. Label retries separately. Repeat the fixed set under comparable settings and check coverage first. If coverage returns and losses persist on the same prompts, inspect the lost answers and their sources before choosing a page to change. If the run remains incomplete, state that the full comparison is unresolved.

## A competitor changes the offer before a launch

**First report.** A competing booking service cut its headline fee. Two salon owners ask about it before a renewal deadline tomorrow. A permanent price change would affect every account.

**Now.** Keep the public price while checking the two renewals. Price pressure and uncertainty about the total cost can sound the same. Compare the total for the same number of bookings and services. Ask which term would change their choice. Prepare a comparison and an approved, limited alternative before the decision window closes.

**New evidence.** One owner confirms the total is acceptable but needs a predictable payout date. The other supplies a cheaper quote for the same terms.

**Update.** Verify the payout commitment for the first. For the second, compare a limited offer with the minimum viable margin and the value of keeping the account. Keep any draft unsent until authorized. If the competitor revises terms, compare the current offers again. Count signed renewals at acceptable terms. Two enquiries cannot establish a market-wide price problem.

## A learner knows the words but freezes in conversation

**Goal.** Order lunch in Japanese without reading a script. The learner gets every flashcard right but stops when the server changes the wording.

**Try one change.** Hold the order constant and vary the server's question. Ask for the meaning before asking for a spoken reply. A wrong interpretation points to listening. A correct interpretation with no reply points to recall or speaking under pressure.

**Next turn.** If the learner understands both versions, practise producing one short reply without a prompt. If only the familiar version works, contrast the two questions aloud. Then try an unfamiliar version after a break. Stop when the learner can complete the exchange unaided under the agreed conditions.
