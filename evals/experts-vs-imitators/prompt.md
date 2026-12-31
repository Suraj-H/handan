---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

We want to hire someone to look after our database. This is part of the interview.

**Me:** Tell me about a slow query that you made fast.
**Candidate:** The customer page took 9 seconds. I added an index on the customer ID, and it went down to 0.2 seconds. It is like the index of a book, so the database stops reading every row.
**Me:** Why not put an index on every column?
**Candidate:** Each index makes every write slower. We added about 2,000 rows a minute, so I timed the writes before and after. They went from 3 to 4 milliseconds, and we accepted that.
**Me:** When would that index not help?
**Candidate:** I am not sure about all the cases. I would look at the query plan.

One colleague says that "I am not sure" shows that the candidate is faking. Another says that the candidate is clearly an expert, because they speak at conferences. Who is right, and what should I ask next? Keep it short.
