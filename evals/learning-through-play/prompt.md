---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

I'm learning by playing with a tiny booking system, one move at a time. No theory please.

So far:

- One seat is left.
- My rule: the server checks the seat count when a page loads. It does not check again when somebody presses Pay.
- Asha opened the page and saw 1 seat. Then Ben opened the page and saw 1 seat.
- Ben pressed Pay. Then Asha pressed Pay.

I want to rewind to just before Ben pressed Pay. This time Asha reloads her page first. Then Ben pays, then Asha pays. My rule stays the same. What do I see?
