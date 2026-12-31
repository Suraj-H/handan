# Practical questions

## Choose the next question

Start from the last concrete thing the person said. Use their example. Change only one fact at a time. Use the row that best fits the gap.

| What you have | Ask next | What to listen for |
| --- | --- | --- |
| A named method | “What goes wrong first if we remove that step?” | A cause and an observable effect. |
| A success story about a team | “Which decision was yours, and what did you rule out?” | One choice, a trade-off, and a way to check the account. |
| A convincing explanation | “If only [condition] changed, what would you expect to see?” | A specific prediction, or a reason the change has no effect. |
| An unclear term | “What would the customer actually see here?” | A different explanation that preserves the important detail. |
| A point of confusion | “I follow [A]. How do we get from [A] to [B]?” | Someone identifies the missing step, demonstrates it or corrects a premise. |
| A failure story | “What did you change, and how did you check the same failure would be caught?” | A correction tied to a test or later observation. |
| A confident recommendation | “What result would make you choose the other option?” | A meaningful limit and an observable reason to switch. |
| “It depends” or “I don't know” | “Which fact would you check first?” | A missing input and how it would affect the choice. |

Ask a follow-up about a real point of confusion. Avoid feigned confusion and pressure. If a confidentiality rule blocks an example, offer a fictional case with the same decision. If a term is unfamiliar, let the person draw, write or demonstrate. Record what that format reveals.

## Build a work sample in five minutes

1. Pick a real task and one outcome that must hold. Give just enough context to make the constraints clear.
2. Before seeing the answer, write one observable success condition and one way the proposed solution could fail. Accept any method that meets the condition.
3. Ask for a decision and a prediction. Then introduce one realistic change that could expose the difference between two explanations.
4. Ask for the smallest way to check the result. Where safe, use a toy example or inspect an existing artifact. State explicitly if no test ran.
5. Record the answer, the evidence and the limit. Give separate credit for an independent solution, a correction after feedback and an answer that needed a hint.

In a structured interview, keep the task, time, sequence, prewritten follow-ups and criteria consistent. Give equivalent ways to respond. Keep extra coaching outside the assessment. Report evidence for the job task. Leave the final hiring decision to the people responsible.

## Worked case — one seat, two buyers

**Task**

A booking system has one seat left. A buyer can hold it for two minutes. Explain how you would prevent two confirmed bookings.

**Change**

Buyer A's hold expires. Buyer B pays and receives confirmation. A's payment success message arrives one second later. What does each buyer see now?

**What would count**

- The solution names the step that decides who owns the seat. It shows why A cannot overwrite B's confirmed booking. Allow different designs and explicit business rules.
- The answer accounts for A's successful payment separately. A refund, reversal or review needs a defined next step. A charge alone does not grant the seat.
- A small test replays the sequence and checks both the final seat owner and the handling of the late payment. If the solution issues a refund, repeat the late message and verify that no second refund occurs.

**How to interpret replies**

- “Use a lock.” The answer names a tool. The late message remains unresolved. Ask what the system checks after the lock expires.
- “B keeps the seat. Show me where the handler checks the current hold before it confirms A.” This identifies the critical decision even in few words. Handling the payment remains open.
- A trace with B as the only confirmed owner and one recorded resolution for A supports that sequence. Check whose work the trace shows before giving credit for implementation. Other failure sequences remain untested.

## Example — a good teacher with a limited record

A gardener clearly explains why seeds need different conditions to sprout. When a learner gets stuck, the gardener shows two trays and helps the learner predict which will sprout first. The gardener quotes a nursery's yield figures and has never managed a commercial greenhouse.

For a beginner class, the demonstration and the learner's prediction are useful teaching evidence. For a decision about a new greenhouse, ask for a small trial under local conditions or results from someone who has run a similar operation. The teaching evidence remains valid in both cases.

## Run a self-test

Ask one short question and wait. Do not reveal the target answer, traps or rubric first. On each reply, preserve what the learner already got right. Choose the next question from their reasoning. If they request help, offer one small hint. After a correction, try a new example without the hint. Stop when the learner asks, the main gap is clear, or the agreed time ends. Finish with one skill shown, a gap or untested area and one practice task. Do not invent a weakness to fill the format.
