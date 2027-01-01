# Source Terms Research — InternshipShield Discover pilot (issue #3)

Checked: **2027-01-01**. Public web only. No accounts created, no listing data scraped, nothing bypassed.
This is research notes, not legal advice. Where a terms page could not be found or read, that is stated plainly.

## Summary table

| Source | Terms URL | Scraping / automated access stance | API / RSS / partner route | Link-out risk (title/company/deadline + link, no copied description) | Recommendation |
|---|---|---|---|---|---|
| AICTE National Internship Portal | https://internship.aicte-india.org/terms-and-conditions | Silent on scraping listings. Bans automated collection of *other users' data* and unauthorised access/interference. Portal text/logos/software belong to AICTE/licensors. | None found (no public API/RSS/partner program surfaced). | Low–medium: factual metadata + link to official listing is far lower risk than copying descriptions, but there is no express licence; ask AICTE for permission for systematic use. | **Link-only** (curated, manual) + seek permission |
| Internshala | https://internshala.com/terms#student | **Expressly prohibited**: "use data mining, scraping, or similar data extraction methods"; no copying/retransmitting content without authorization; automated extraction for AI/ML purposes banned without prior written consent + formal agreement. Robots.txt disallows `/internship/details/`, `/internship/search/`, `/api/` for `*`. | No public developer API found. Terms note Internshala itself may republish employer listings to partners like LinkedIn/Indeed — that is their distribution, not an open program. | Medium: even link-out at scale requires obtaining the metadata somehow; systematic collection would breach the scraping ban. A handful of manually added links is lower risk but still unlicensed. | **Avoid** unless written permission |
| Unstop | Not found/read (see notes) | Terms of use could not be located/read in search on 2027-01-01, so stance is **unverified**. Robots.txt allows `/internship/`, `/job/`, `/api/public/*` for `*` but disallows `/api/*` generally and blocks named scraper bots. Robots permission is not a reuse licence. | No official public developer API found; third-party scraper APIs exist but are not Unstop's and don't confer rights. | Medium: robots stance is permissive for indexing, but without readable terms there is no basis to assume republication is allowed. | **Needs permission** |
| PM Internship Scheme (PMIS) portal | Not found/read (see notes) | No terms/copyright/disclaimer page surfaced for the portal in search on 2027-01-01 — **unverified**. Listings sit behind registration/Aadhaar-based candidate flow per official descriptions. | No public API found. However, PMIS internships are now also discoverable via **NCS One** (see NCS row), which is the sanctioned integration route. | Low for linking to the official portal/scheme page; medium for republishing individual listings obtained from behind login. Do not scrape the portal. | **Link-only** to portal; get listings via NCS One |
| National Career Service (NCS) + NCS One | https://ncs.gov.in/terms&condition and https://one.ncs.gov.in/terms-of-use | Main NCS terms are minimal (accuracy/liability/governing law) and silent on scraping/reuse. NCS One terms are marked draft. No scraping ban found, but also no reuse licence. | **Yes — NCS One open network**: job-seeker apps can join free, use a seeker kit + one jobs API, sandbox test, then approval. Organisations must be registered in India, host in India, agree to participant terms. NCS One search covers NCS jobs **and PM Internship Scheme internships**. | Low via the sanctioned network (that is its purpose: "Show NCS jobs and PM internships in your app"). Scraping ncs.gov.in directly is unnecessary and unlicensed. | **Pilot** (apply as seeker app; needs approval) |
| Public ATS boards (Greenhouse / Lever) | Greenhouse docs: https://docs.greenhouse.io/job-board.html ; Lever docs: https://github.com/lever/postings-api/blob/HEAD/README.md | Greenhouse: public Job Board API, only application POST needs auth; docs address building careers pages, third-party aggregation not expressly licensed. Lever: README says published postings are "publicly viewable" and "may be scraped by third parties". Employer owns posting content in both cases. | **Yes — official public JSON APIs**, no key for reads: `GET https://boards-api.greenhouse.io/v1/boards/{board_token}/jobs` and `GET https://api.lever.co/v0/postings/{site}?mode=json`. | Low: use metadata (title/company/location/deadline if present) + link to employer's `absolute_url`/`hostedUrl`; don't republish full descriptions as our own; remove closed postings; cache and rate-limit politely. | **Pilot** |

## Per-source notes

### 1. AICTE National Internship Portal
- Official site: https://internship.aicte-india.org/ ; terms: https://internship.aicte-india.org/terms-and-conditions (read 2027-01-01).
- Operated by AICTE, Ministry of Education; free for students; organisations must "Never charge students any fee" (terms §5).
- §6 bans false/forged documents, impersonation, and: "Try to gain unauthorised access to any account or data, interfere with the Portal's operation, or collect other users' data by automated means." Note the automated-means ban is scoped to *other users' data*, not expressly to public listing metadata — but silence is not permission.
- §7: "The Portal's design, text, logos and software belong to AICTE or its licensors." Copying listing descriptions would sit badly with this; factual title/company/deadline + link is materially lower risk.
- Robots.txt: not verified in this pass (search did not surface the file's contents). Check https://internship.aicte-india.org/robots.txt directly before any automated fetching — and the recommendation is not to fetch automatically anyway.
- API/RSS/partner: none found. Contact in terms: internship@aicte-india.org — the route to ask permission.
- Verdict: **link-only**, manually curated entries pointing to official listings; email AICTE before any systematic ingestion.

### 2. Internshala
- Official site: https://internshala.com/ ; terms: https://internshala.com/terms#student (read 2027-01-01).
- Use of Platform clause: users must not "(m) copy, reproduce, distribute, or retransmit any content from the Platform without authorization; (n) use data mining, scraping, or similar data extraction methods; … (q) use the Platform or its content for any purpose other than its intended use."
- Separate clause: "expressly prohibited from using automated systems, software, bots, spiders, scripts, or manual processes to access, extract, scrape, crawl, data mine, reproduce, redistribute, or copy any content…" for AI/ML-related purposes "without obtaining prior written consent from SEPL and entering into a separate formal agreement".
- Robots: https://internshala.com/robots.txt (read 2027-01-01) — `User-Agent: *` disallows `/api/`, `/internship/details/`, `/internship/search/`, `/job/details/`, `/job/search/`, query-string URLs, etc. Named AI crawlers are largely disallowed except about/blog/competitions; user-triggered fetchers (ChatGPT-User, Perplexity-User, Claude-User) are allowed — that allowance is for user-initiated fetching, not for building a competing listing database, and does not override the terms.
- API/partner: no public developer API found. Employer terms say Internshala "reserves the right to publish the Job listing … on its social media handles and job board partners like LinkedIn, Indeed etc." — evidence they syndicate by arrangement, so a permission/partnership ask is the only legitimate route.
- Verdict: **avoid** for the pilot. Do not scrape, do not use third-party scraper APIs (they don't transfer rights). Revisit only with written permission.

### 3. Unstop
- Official site: https://unstop.com/
- Terms: **could not be found/read** via search on 2027-01-01. Registration pages reference agreeing to Unstop's "privacy policy and terms of use", and the privacy policy identifies FLIVE Consulting Private Limited as operator (mirrored at https://perspect.ai/legal/privacy-policy), but the terms text itself was not retrieved. Do not assume its contents.
- Robots: https://unstop.com/robots.txt (read 2027-01-01) — `User-agent: *` allows `/internship/`, `/job/`, `/competitions/`, `/hackathons/`, `/api/public/*`; disallows `/api/*` (other than the public allow), `/api/get-attachment/*`, registration and profile paths. Named "low-quality / scraper bots" and legacy downloaders are disallowed entirely. This is an indexing stance, not a licence to republish listings in a product.
- API/partner: no official public developer API found; visible "Unstop API" offerings are third-party scrapers, which confer no rights.
- Verdict: **needs permission**. Before any use beyond manual link-out, obtain and read the actual terms and/or written permission from Unstop (help@unstop.com appears in its privacy policy).

### 4. PM Internship Scheme portal
- Official portal: https://pminternship.mca.gov.in/ (Ministry of Corporate Affairs). PIB describes the portal + app and links https://pminternship.mca.gov.in/login/ and https://pminternship.mca.gov.in/explore-more/ (https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/may/doc2025522558101.pdf).
- Terms: **no terms/copyright/disclaimer page surfaced** in search on 2027-01-01 (site-restricted search returned no results). Stance unverified; do not guess.
- Access model: candidate registration with Aadhaar-based verification and applications inside the portal — listings are not a public feed. Scraping behind that flow would be inappropriate and likely unauthorised.
- API/partner: no public API found for the portal itself. The sanctioned discovery route is NCS One: https://one.ncs.gov.in states "PMIS internships are now on NCS One" and "Show NCS jobs and PM internships in your app".
- Verdict: **link-only** to the official portal for scheme information; source actual PMIS listings through NCS One membership, not the portal.

### 5. National Career Service (NCS) + NCS One
- Official sites: https://ncs.gov.in/ and https://one.ncs.gov.in/
- Main terms: https://ncs.gov.in/terms&condition (read 2027-01-01) — brief accuracy/liability/governing-law text; silent on scraping and reuse. No licence, no ban found.
- NCS One terms: https://one.ncs.gov.in/terms-of-use (read 2027-01-01) — explicitly "Draft for approval by the Ministry of Labour & Employment"; job details are provided by each provider; links to provider sites are for convenience.
- Partner route (the important part): https://one.ncs.gov.in/join (read 2027-01-01) — "job portals and job-seeker apps can join NCS One to publish vacancies to, or discover vacancies from, the national open jobs network." Seeker apps use a seeker kit and "call one simple jobs API"; sandbox + network test; organisation verification; approval activates the service. Requirements: "Organisations must be registered in India, host participant systems in India, and agree to the NCS One participant terms." Joining is free. Kit requests: pmu-ncs-mole@gov.in.
- Caveats: participant terms themselves were not read in this pass; eligibility of a pre-incorporation student project as an "organisation registered in India" is a real question to resolve before relying on this. NCS One also appears newly launched (terms still draft), so timelines/approval are uncertain.
- Robots.txt for ncs.gov.in: not verified in this pass; irrelevant if using the network API, which is the intended path.
- Verdict: **pilot** — apply as a seeker app. This one integration potentially covers both NCS jobs and PMIS internships legitimately.

### 6. Public ATS boards (Greenhouse / Lever)
- Greenhouse Job Board API docs: https://docs.greenhouse.io/job-board.html (read 2027-01-01). "With our Job Board API, you will have easy access to a simple JSON representation of your company's offices, departments, and published jobs." Only the application-submission POST requires Basic Auth; reads need no key. `GET https://boards-api.greenhouse.io/v1/boards/{board_token}/jobs` returns id, title, location, updated_at, absolute_url; `?content=true` adds full description (which we should not republish wholesale).
- Lever Postings API docs: https://github.com/lever/postings-api/blob/HEAD/README.md — "This API is designed to help you create a job site"; "all job postings in the `published` state are publicly viewable. These jobs may be scraped by third parties." `GET https://api.lever.co/v0/postings/{site}?mode=json` returns title (`text`), categories, hostedUrl/applyUrl, descriptions.
- Rights caveat: neither vendor grants a blanket reuse licence over employer content; postings belong to the employer. The defensible pattern is metadata + attribution + link-out to the employer's own posting, prompt removal when a posting disappears, polite caching/rate limits, and honouring any employer takedown request.
- Fit: many India-hiring tech companies run Greenhouse/Lever boards; filter to intern roles and India/remote-India locations. Coverage is employer-by-employer (need a curated board-token/site list), not a single national feed.
- Verdict: **pilot** — the only candidate with an official, public, no-key read API designed for job-site use (Lever expressly contemplates third-party scraping of published postings).

## Recommended 3 pilot sources

1. **Greenhouse + Lever public ATS boards (one ingestion category).** Official public JSON APIs, no scraping of HTML, no login, link-out to the employer's posting. Start with a small curated list of India-relevant employers, intern-title filter, metadata-only display (title/company/location/deadline-if-present + link), daily refresh, remove vanished postings. Lowest legal/technical risk and buildable now without anyone's approval.
2. **NCS One (seeker-app membership).** The sanctioned government route, and it covers both NCS jobs and PM Internship Scheme internships in one API — exactly the "verified source" story. Action: read participant terms, check whether a student project qualifies as an India-registered organisation (may need a registered entity/college backing), request the seeker kit from pmu-ncs-mole@gov.in, build against the sandbox. Approval timeline is the risk, so start the application early and don't block the pilot on it.
3. **AICTE National Internship Portal (link-only, curated).** Government, free, no-fee rule aligns with InternshipShield's safety positioning. Terms don't ban linking or factual metadata, but grant no licence — so: manually curated entries (title/company/deadline + link to official listing, no copied descriptions, no automated collection), plus a permission email to internship@aicte-india.org before scaling it.

Explicitly not in the pilot: **Internshala** (express scraping/retransmission bans + robots disallow on listing paths — permission or nothing) and **Unstop** (terms unread; robots allowance is not a licence — permission first). **PMIS portal** itself is link-only; its listings come via NCS One.

## Operating rules for whichever sources ship
- Metadata + link-out only; never republish full descriptions, logos, or contact details.
- Attribute the source on every card ("via Greenhouse — apply on the employer's site", "via NCS One", "via AICTE portal") with last-checked/freshness timestamp.
- Respect robots.txt and rate limits; identify our fetcher with an honest User-Agent and contact URL.
- Remove/expire listings promptly when the source drops them or the deadline passes.
- Keep a per-source record (this file) of terms URL + date checked; re-check terms before each checkpoint expansion.
