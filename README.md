<div align="center">

# Before the doors

**What 20 Berlin music venues tell you before you buy a ticket**

[**Open the site**](https://oguzhankalkar.github.io/before-the-doors/) &nbsp;|&nbsp; [Auf Deutsch](https://oguzhankalkar.github.io/before-the-doors/#de) &nbsp;|&nbsp; [Findings](docs/03-findings.md) &nbsp;|&nbsp; [All 300 answers](data/answers.csv)

<a href="https://oguzhankalkar.github.io/before-the-doors/"><img src="site/preview.png" alt="Describes step-free entry: 14 of 20 venues. Says how to book a wheelchair place: 6 of 20 venues." width="820"></a>

</div>

You use a wheelchair and want to see a band. The venue's website says you can get in. How do you book your place?

This project went through the websites of 20 Berlin venues with 15 questions a visitor might ask, about access, tickets, bags, age and language. Fourteen venues describe step-free entry. Three of them also say how to book a wheelchair place.

## What came out

| Finding | Venues |
|---|---|
| Clearly describe step-free entry | 14 of 20 |
| Clearly say how to book a wheelchair place | 6 of 20 |
| Say anything clear for deaf or hard of hearing visitors | 5 of 18 checked |
| Have a general rule for tickets when a show moves | 6 of 19 checked |
| Give access and entry information clearly in English | 8 of 20 |
| Answer all five basic wheelchair questions | 1 of 20 |

There are also eleven places where a venue's own pages disagree. At two venues, the page you land on decides which phone number you call for a wheelchair ticket.

<img src="docs/img/matrix.png" alt="Table of 20 venues and 15 questions, showing which answers were clear, partial, not found or not checkable. The same data is in data/answers.csv." width="100%">

## From findings to a fix

The site doesn't stop at the gaps. It also has:

- **Why it happens:** five patterns, such as rules that exist only on the German page
- **A better process:** booking a wheelchair ticket today, and how it could work
- **A page to copy:** a ready text for venues, in English and German
- **Requirements:** six of them, each traced to a finding and testable

<img src="docs/img/process.png" alt="Two step lists side by side. Today a visitor compares two phone numbers and a promoter. In the proposed version one page and one contact handle the request." width="100%">

## How it was done

```mermaid
flowchart LR
  A[Pilot<br>9 venues, 10 questions] --> B[Audit<br>20 venues, 15 questions]
  B --> C[Second agents<br>try to disprove answers]
  C --> D[Doubt review<br>finds faults in the page]
  D --> E[Contradictions<br>re-read on venue pages]
  E --> F[Site and data]
```

AI agents (Claude) read the public pages. Written rules decided what counts as an answer, and every answer keeps its source link. Second agents reopened 269 of the 300 answers.

**47 of 300 first answers changed.** 35 of them had been too generous. The [agent evaluation](docs/04-agent-evaluation.md) shows what went wrong and what to do differently.

### What it can't tell you

- "Not found" means the pages read did not say it. It doesn't mean the venue doesn't have it.
- The venues are not a random sample, and this is not a ranking.
- No visitors have been interviewed yet. That comes next.
- It makes no claim about whether a venue follows the law.

## Something wrong?

Venues change their pages, and agents miss things. If any information here is wrong or out of date, write to **[kalkaroguzhan@gmail.com](mailto:kalkaroguzhan@gmail.com)** with the venue and, if you can, a link. I'll check it and correct it.

## What is in here

| Folder | Content |
|---|---|
| [`site/`](site) | The website. Plain HTML, English and German, no tracking |
| [`data/`](data) | Answers with sources, contradictions, and every step from first to final answer |
| [`docs/`](docs) | Brief, protocol, findings, requirements, agent evaluation, interview guide, decisions |
| [`.claude/agents/`](.claude/agents) | The instructions the agents worked from |
| [`analyse.py`](analyse.py) | Rebuilds the tables and counts from the checked data |

<details>
<summary>Run it on your computer, or add a language</summary>

```
python3 analyse.py
cd site && python3 -m http.server 8000
```

Then open http://localhost:8000. To add a language, copy `site/i18n/de.json`, translate the right-hand side and add one line to `LANGS` in `site/index.html`.

</details>

---

Round one, checked on 24 December 2026. An independent project by Oguzhan Kalkar, Berlin. No venue commissioned or approved it.
