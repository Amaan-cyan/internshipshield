# app/ingestion

Owner: Person A (Amaan) - permitted-source listing adapters and the source registry.

- `sources.json` - the registry: every candidate source, its status
  (`pilot` / `approved` / `link_only` / `needs_permission` / `avoid`),
  method, terms URL, and date terms were last checked.
- `registry.py` - loader + validation. Ingestion must refuse to fetch
  from sources that are not `pilot`/`approved`; `link_only` sources are
  title/company/deadline + link, never copied descriptions.
- `SOURCE-TERMS-RESEARCH.md` - the terms evidence behind each status
  (checked 2027-01-01).

Pilot (Checkpoint 3): Greenhouse + Lever public ATS boards via official
APIs. NCS One is the sanctioned government route but needs membership
approval first. AICTE is link-only curated. Internshala is avoid
(express scraping ban). Unstop needs permission (terms unread).

Operating rules: metadata + link-out only, attribute the source on
every card, show freshness, remove vanished/expired listings promptly,
respect robots.txt and rate limits, re-check terms before expanding.
