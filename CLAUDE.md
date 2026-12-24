# Before the Doors

Portfolio project by Oguzhan Kalkar. Question: before buying a ticket, can someone find out what they need to know about a Berlin music venue?

## Working rules
- Write project files in plain, natural English.
- Stop at every decision marked for Ogi in docs/00-brief.md.

## Rules that never bend
1. Every finding needs a page address, the date checked and a short note of what the page says. No source, no finding.
2. "Not found" means we looked and did not find it. It never means "the venue doesn't have it".
3. Never log in, type personal data, start a payment or contact a venue. Only Ogi contacts people.
4. Never call a venue illegal or non-compliant. We report what a visitor can find, not legal conclusions.
5. Every venue is judged by the same rulings. Use only public pages, never knowledge from a job.
6. AI use is disclosed in the published method.

## Agents
auditor -> checker -> analyst -> writer -> doubter. The checker sees the auditor's answers, links and notes. The doubter sees the finished page, its data and the rules, never the reasoning behind them. Nothing is published until the doubter's findings are answered in data/decisions.csv.

outreach drafts mails to the venues and sorts replies. It sends nothing: Ogi approves every text and recipient. Drafts live in outreach/, which stays out of git.

## Languages
The English text in site/index.html is the source. Each other language is one file, site/i18n/<code>.json, with the English text as the key. When an English sentence changes, change its key in every language file too. A missing key shows English. To add a language, add its file and one line to LANGS in index.html. German follows docs/06-german-style.md.

## Before saying something is done
Check the page in every language. Run `python3 analyse.py`, compare every number on the page with its output, and run an accessibility check on the page.
