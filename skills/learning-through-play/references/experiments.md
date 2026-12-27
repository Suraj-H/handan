# Five experiments to adapt

Use the closest idea as a starting point. In a live session, reveal only the opening. Use the notes to respond to the move the person actually makes. In a complete demonstration, show the effects now.

## 1. A shop where you can trade shadows

**Opening** — “A shop sells shadows by the metre. A cyclist buys half a metre of a tree’s shadow and ties it to a wheel. As the wheel turns, what does the shadow do?”

- If it grows a forest, let a leaf fall from a shadow. Give the person a chance to decide what it lands on.
- If it simply goes round, let it reach the white stripe of a crossing. Leave room for a quiet, ordinary outcome.
- If the person changes the currency to echoes, let a customer pay by whispering. Carry over the cyclist and the wheel if they still belong.
- Follow a new rule even if it makes your planned ending impossible. Stop on an image when that feels complete.

## 2. Invent a way to count

**Opening** — “A little boat carries eleven shells. The harbour sign has space for only five marks. Invent a mark that stands for a bundle, or draw a sign of your own. What should the next boat see?”

- Accept any readable convention. With three shells per pouch, a triangle for a pouch and a dot for a loose shell, write `△△△••`. Check by unpacking it to 3 + 3 + 3 + 1 + 1.
- If the person creates a single mark for eleven, let one shell roll away. See how their system handles ten. A perfect sign for one cargo can be awkward to update.
- Try two different changes. **Keep the eleven shells** and repack four per pouch to get `△△•••`. **Keep the old ink** `△△△••` and read triangles as four to get fourteen. State which change you made.
- If they like grouping, trade two three-shell pouches for a chest. Eleven becomes one chest, one pouch and two loose shells. The two levels can have different trade rules.
- If stuck, draw eleven dots and circle any group. Invite them to invent a shortcut for that circle. Let them name it before offering standard notation.

## 3. The ticket printer

**Opening** — “One paid seat gets one ticket. A printer sees two slips. Both say ‘Mina · Balcony’. Mina can buy seats for friends, and the printer can receive a slip twice. You may add one field to each slip. What would you print?”

Use this fictional trace. Reveal the chosen field first. Let the printer act only on what it sees. Then reveal what actually happened. With order ID alone, it cannot tell a retry from a second seat.

| Slip | Buyer | Order | Paid seat | Delivery attempt |
| --- | --- | --- | --- | --- |
| First | Mina | P1 | S4 | A1 |
| Second | Mina | P1 | S4 | A2 |
| Third | Mina | P1 | S5 | A3 |

- Let their rule print or skip the first two slips. Now introduce the third. A list of seen orders suppresses S5. A list of attempts prints S4 twice. A list of paid seat IDs prints S4 and S5 once each.
- If they choose a unique ticket number assigned once per seat, check the one-to-one mapping. Accept it if it holds. If they choose another field, test whether it stays fixed on retry and differs across separate seats.
- Let them invent a repair. Replay from an empty list or explicitly resume the old one. Keep the same slips so the effect of the repair is visible.
- For a surprise, keep the order rule. Give two printers separate empty lists. Send the three slips left, right, left. They print, print, skip. Two paid seats and two prints look perfect. Check the seats. S4 got both prints and S5 got none.
- If they propose a shared list, replay the case with their chosen field. Test what happens if both printers check before either records a claim. A shared atomic claim per seat can protect one recorded allocation. A crash after a physical print still leaves uncertainty about the paper.

## 4. Two visibility scores from the same answers

**Opening** — “An AI mentioned your brand in both answers about shoes and in none of six answers about watches. Each answer gets one vote, or each topic gets one vote. Which dial should we put on the dashboard? You can invent a third dial.”

Keep the raw fictional answers in view. A dot means no mention.

| Topic | Answers | Mention rate |
| --- | --- | --- |
| Shoes | Y Y | 2/2 |
| Watches | · · · · · · | 0/6 |

- Each answer gets one vote. The share of answers with a mention is 2/8 = 25%.
- Each topic gets one vote. The average of the two topic rates is (100% + 0%)/2 = 50%.
- Rename watches to timepieces. Neither score changes. Now split the six watch answers into two groups of three. Keep every answer fixed. Equal group weights now give (100% + 0% + 0%)/3, about 33.3%. The answer share stays at 25%.
- Give the new groups half of the original watch weight each to recover 50%. Let the person choose which question the dial should answer. Treat this as a sample calculation. It says nothing about real audience demand.

## 5. A crossing with a missing story

**For the facilitator** — Allow about five minutes. Give each pair two scraps of paper and a pen. In chat, use two rows of text.

**Say aloud** — “Two rowing boats leave the shore together and both cross a 600 metre lake in ten minutes. Each of you draws a different crossing that fits that result. Swap papers. What can you tell about the middle of the lake?”

- Invite them to invent a way to show time. Accept pictures, strips of paper or numbers. If they need a start, fold a ten-minute strip where a boat reaches the middle.
- If both draw the same crossing, move one fold. If they draw 4 + 6 and 6 + 4 minutes, the first boat reaches the middle two minutes earlier. The final time alone hid this.
- Ask the pairs to swap only their total times. Can the other pair reconstruct the first half? Let them choose the smallest extra detail to send.
- If someone wants to locate every moment when one boat passes the other, point out that even two half times leave movement inside each half unknown. Invite a new way to record it.
