---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Our Monday report goes to 400 customers by email. It is due at 9:00. It was late on 3 of the last 10 Mondays, so the team wants 8 weeks to move the job to Kafka and three microservices. Should I approve it?

What we know:

- The job starts when a partner's sales file arrives. The partner must send it by 8:30.
- The job needs 25 minutes to build all the reports. We have never measured the steps inside those 25 minutes. Then the emails go out. Our email provider accepts 100 a minute.
- Each report joins the partner's file with 12 months of our own data.
- On the three late Mondays the file arrived at 8:41, 8:44 and 8:50. On the other seven it arrived between 8:15 and 8:28.
- Customers must get the partner's numbers from the same morning. The 9:00 time is in their contracts.
