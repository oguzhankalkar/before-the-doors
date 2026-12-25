# Protocol v2

Changed after the pilot. Several pilot questions bundled different needs together, so a guide-dog rule could count as information for deaf visitors. Each question now asks one thing.

## Where to look
The venue's own website, as a visitor would use it: home page, visitor/FAQ/access/contact/house-rules pages, one current event page and the privacy notice. Documents linked from those pages count. Ticket sellers and third parties do not count as the venue's answer. Search engines are only for finding the venue's own site.

| ID | Question |
|---|---|
| A1 | Can a wheelchair user get in without steps, or does the site say they can't? |
| A2 | Is there an accessible toilet, or does the site say there isn't? |
| A3 | How do you book a wheelchair place? |
| A4 | Can a companion come free or reduced, and how? |
| A5 | Is there information for deaf or hard of hearing visitors? |
| A6 | Is there information for blind or low-vision visitors? |
| A7 | Is there information about sensory load (strobe, loudness, quiet space) or for neurodivergent visitors? |
| A8 | Is there a written contact (email or form) offered specifically for access questions? |
| T1 | On a current event, is it clear who sells the ticket or who is responsible for it? |
| T2 | What happens to your money if the show is cancelled? |
| T3 | What happens to your ticket if the show is moved? |
| R1 | Are there rules on bags? |
| R2 | Are there rules on age? |
| L1 | Is the access and entry information available in English? |
| P1 | Does the privacy notice name outside services that receive visitor data, or say there are none? |

## Answers
- yes: a clear answer a visitor could act on. A clear "no, we have no accessible toilet" is also yes, because the visitor knows.
- partly: mentioned, but you would still have to ask
- not_found: the relevant pages were readable and nothing was there
- could_not_check: the relevant pages would not open

If the main visitor pages would not open, use could_not_check, never not_found.

## Rulings
Written after the auditors flagged borderline cases, and applied to every venue the same way.

1. Two pages of the same venue contradict each other: partly. The visitor would have to ask. The contradiction is logged in data/conflicts.csv.
2. A3: describing a wheelchair area without saying how to book it is not_found.
3. A7: advice to wear ear protection is not sensory information. On its own it is not_found.
4. T2 and T3: a notice about one particular show, with no general rule, is partly.
5. R2: "depends on the organiser" is partly.
6. A8: a general info@ address or contact form is not_found unless the site connects it to access questions. An invitation to write without an address is partly.
7. A guide-dog rule counts for A6 as partly.
8. P1: a notice that names some services but refers to further unnamed ones is partly.

### Added after the doubt review
9. A1: when a venue calls itself barrier-free without describing the entrance, that counts as yes. It is the venue's own claim and is reported as such.
10. T1: a named presenter plus a link to an identifiable ticket shop counts as yes. A presenter is not always the legal organiser, and the page doesn't claim so.
11. A3: an invitation to write ahead without an address next to it is partly, as in ruling 6.
12. T3: "tickets usually stay valid" is a general rule and counts as yes.
13. Two pages contradict each other only if both statements can't be true at once. A page that leaves something out is not a contradiction.

### Added after the source check on 25 December 2026
14. A3: a list of contacts by show is partly as soon as upcoming shows are missing from it, however many it covers. Visitors to a missing show would still have to ask. Checked at Uber Arena (at least 14 missing, home games and cancelled shows not counted) and Uber Eats Music Hall (more than 40 missing).
