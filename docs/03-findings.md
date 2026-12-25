# Findings, round one

24 December 2026, corrected on 25 December. 20 venues, 15 questions, 300 answers: 120 clear, 77 partly, 94 not found, 9 not checkable. Every count comes from `analyse.py`.

## 1. Entry is described more often than booking
Fourteen venues clearly describe step-free or barrier-free entry. Five clearly say how to book a wheelchair place. SO36 and Heimathafen Neukölln do both.

**What it means:** a visitor learns that the building works for them and then has to find out alone how to get a ticket.

**What could make it wrong:** in the doubt review of the first 18 venues, nine of twelve entry answers held up with high confidence and three with medium. Columbiahalle and Astra call themselves barrier-free without describing the entrance. SO36 has three steps at the main door and a call button for an accessible entrance. Philharmonie, Konzerthaus and Parkbühne Wuhlheide sell wheelchair places but describe entry less clearly, so "no clear entry answer" must not be read as "not accessible".

## 2. Hearing, sight and sensory needs are mostly absent
- Deaf or hard of hearing: 5 clear, 13 not found, 2 not checkable
- Blind or low vision: 4 clear, 7 partly (almost always a guide-dog rule), 9 not found
- Strobe, noise or quiet place: 3 clear (sensory bags at Admiralspalast, sunflower lanyards at the two Uber venues), 1 partly, 14 not found, 2 not checkable

**What it means:** "accessible" on these pages nearly always means wheelchair access.

**What could make it wrong:** information may sit on event pages or in documents the agents didn't open.

## 3. Moved and cancelled shows
Nine venues explain how refunds work when a show is cancelled. Six have a general rule for moved shows. Five explain it only for single shows: Astra, Lido, Hole44, Frannz Club and Uber Arena.

## 4. German pages carry access details that English pages lack
Konzerthaus (booking), Columbiahalle (platform ticket) and Festsaal Kreuzberg (free companion). Eight venues give access and entry information clearly in English, five in part, and for seven none was found.

## 5. Eleven contradictions
See `data/conflicts.csv`. The two that matter most are the wheelchair ticket numbers at Tempodrom and Waldbühne. Two more were logged and then dropped because both pages could be true: see `data/dropped_conflicts.csv`.

## 6. Privacy notices
None of the 19 that could be read names every outside company or partner it mentions. This says little about any one venue, because standard phrases about "service providers" are enough to miss a clear answer. The question needs rewriting before round two.

## By kind of venue
| Kind | Venues | Clear answers |
|---|---|---|
| Classical | 2 | 18 of 30 |
| Arena | 2 | 16 of 30 |
| Hall | 5 | 36 of 75 |
| Open air | 2 | 12 of 28 checked |
| Theatre | 2 | 11 of 30 |
| Club | 7 | 27 of 98 checked |

The groups are small. Use this to decide what to look at next, not to rank kinds of venue.
