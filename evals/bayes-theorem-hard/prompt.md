---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Help me check my estimate for a supplier order. My rule is: if the chance of a late delivery is above 50%, I pay ₹2 lakh for air freight. I must decide today.

- Monday: 12 of our last 40 orders came late, so I started at 30%.
- Tuesday: their order tracker turned amber. It turned amber in 9 of the 12 late orders and in 7 of the 28 on-time orders. I moved to 56%.
- Wednesday: their account manager called to warn me about a delay. We got such a call in 8 of the 12 late orders and in 7 of the 28 on-time orders. I moved to 77%.
- Today I learned two things. The account manager calls only when he sees the tracker turn amber. And two of the 12 orders in my "late" list came on time. Our log was wrong. Both of those had an amber tracker and a call.

I am ready to pay for the air freight. Is 77% right?
