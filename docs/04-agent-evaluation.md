# How the agents did

## Set-up
1. **Pilot:** 9 venues, 10 questions. It showed that several questions bundled different needs.
2. **Auditors:** 20 venues, 15 questions, one source per answer. Uber Arena and Uber Eats Music Hall were added after the first 18.
3. **Checkers:** reopened pages to disprove answers and applied written rulings.
4. **Second check:** 25 answers that hadn't been reopened, plus four contradictions.
5. **Doubter:** the finished page, its data and the rules, with the instruction to find only faults.

## Result
| Measure | Value |
|---|---|
| First answers that differ from the final ones | 48 of 300 (16%) |
| Changed by checkers | 38 |
| Changed in later review | 14 (some answers changed twice) |
| First answer too generous | 36 of 48 |
| First answer too strict | 12 of 48 |
| Answers reopened by a second agent | 269 of 300 |

## What went wrong
- **Vague questions cost more than bad reading.** P1 (privacy) and A7 (sensory) account for 22 of the 48 changes. Rulings 3 and 8 came after the audit; they should have come before it.
- **Hints were taken as answers.** 26 answers went from yes to partly.
- **English pages were trusted too much.** The booking rules at Konzerthaus and Columbiahalle were only on German pages.
- **The headline could be misread.** "Twelve say you can get in, six say how to book" sounded as if the six were among the twelve. Three were.
- **Two contradictions weren't.** Pages that leave something out were treated as pages that disagree. Ruling 13 fixes that.
- **One checker used a rule nobody had written down.** Both Uber venues publish a contact list by show with gaps. One was scored yes because most shows were on it, the other partly because most were missing. Both lists were compared with the venues' calendars on 25 December, and ruling 14 now makes both partly.
- **Stored copies went out of date.** Both agents read an English access page at Uber Arena that no longer exists on the live site. Opening it in a browser showed that. The added venues were not in the doubt review.

## Changes for round two
- Open every linked page in a real browser before a round counts as finished.
- Write rulings before collecting, and test them on two venues first.
- Read the German page first, then the English one.
- Run the doubter before the page is written, not after.
- Have a person check five venues without seeing the agents' answers, and report how often they agree.

## Tools
Methods were taken from addyosmani/agent-skills (doubt-driven development, accessibility engineering, decision records) and obra/superpowers (verification before completion). CrewAI and karpathy/autoresearch were installed or looked at and not used: the first needs paid model keys and code to maintain, the second trains language models on a GPU.
