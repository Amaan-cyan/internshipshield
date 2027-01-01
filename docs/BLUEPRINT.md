# InternshipShield — Final Product and Engineering Blueprint

**Find real openings. Capture in bulk. Check before you pay.**

Version 3.0 · Final consolidated document · 1 January 2027

Prepared for Amaan Qureshi and project partner. This document supersedes the three source documents listed in Appendix C. Where they disagreed, this version makes one decision and records why.

> **Status, honestly:** InternshipShield is a pre-build concept. No code, users, partnerships, or measured results exist yet. Every number in this document is a target, an example, or a planning estimate unless it is explicitly described as measured. Nothing here may be quoted as an achievement until it has been earned and verified.

## Executive summary

InternshipShield is an India-first web platform for engineering students that joins three jobs that are usually separate:

1. **Find** genuine internship openings from official or permitted sources, with eligibility, deadline, source, and last-verified time on every listing.
2. **Track without data entry** by capturing applications in bulk — paste links, tap Save, or Quick Add — instead of filling a form per application.
3. **Check before paying** by explaining the warning signs in a suspicious offer, guiding manual verification, and, later, anonymously detecting the same fake-offer campaign across students.

The wedge is not "another job board" and not "another tracker." It is **verified-source discovery + hassle-free capture + explainable protection**, designed around how Indian students actually apply: in sprees, across scattered sources, under deadline pressure, with fake offers arriving on WhatsApp and email.

**One-line promise:** Every real opening for your batch that we can verify, captured in seconds, with deadlines you cannot miss — and a shield against the fake ones.

### The ten locked decisions

| # | Decision | Final position |
|---|---|---|
| 1 | Product shape | Five layers: Discover, Capture, Check (OfferCheck), Tracker/Today, Campaign Radar. Radar is flagship but gated, not MVP-critical. |
| 2 | Discover | Core from day one, pilot-first: up to 3 permitted sources, provenance on every listing. Volume never beats freshness or permission. |
| 3 | Capture | Bulk link paste is the heart. Forms are fallback only. Missing fields never block saving. |
| 4 | Safety logic | Explainable rules with hard safety floors. A payment demand can never be cancelled by positive signals. |
| 5 | Verdict language | Low Risk / Needs Verification / High Risk, plus a separate confidence level. Never "genuine" or "scam" as a verdict. |
| 6 | Build order | Differentiator first: check one offer and save the result, then capture + tracker, then Discover pilot. |
| 7 | Stack | Python, FastAPI, Jinja2 server-rendered pages with small progressive-enhancement JavaScript, PostgreSQL, SQLAlchemy, Alembic, pytest. One modular monolith. |
| 8 | Accounts | Guest check is ephemeral and stores nothing. An account is required before anything personal is saved. |
| 9 | Privacy | Raw suspicious messages are not stored by default. Campaign fingerprints use keyed hashes (HMAC), consent, small-count suppression, and expiry. |
| 10 | Proof | Labelled evaluation, usability timing, and checkpoint gates decide what ships next. No checkpoint starts merely because the previous one is coded. |

### What success looks like for the MVP

A student in the beachhead cohort can, in one sitting: find a relevant verified-source opening, apply on the official site, capture a whole application spree in under two minutes (target), paste one suspicious WhatsApp offer and understand exactly why it is risky, and open Today the next morning to see the single most important next action. If those five things work for real students, the product has earned the right to grow. If they do not, no extra feature will save it.

## Contents

0. How to use this document
1. What the three source documents said — and what changed
2. Problem, users, and beachhead
3. Product principles and non-goals
4. Scope: MVP, later, and never
5. Screens and user journeys
6. Functional specification
7. Architecture
8. Data model
9. Interface contract
10. Security, privacy, and abuse resistance
11. Testing and evaluation
12. Validation plan
13. Roadmap by checkpoint
14. Metrics and analytics
15. Risks and failure modes
16. Team operating model
17. Demo and honest positioning
18. Remaining decisions
19. Appendices

## 0. How to use this document

This is the single source of truth for product and engineering decisions until real user evidence replaces an assumption. It is written so that:

- A partner can read Sections 1–6 and understand exactly what is being built and why.
- A developer can start Checkpoint 1 from Sections 6–11 without inventing missing behaviour.
- Either partner can challenge a decision by pointing at the decision log (Section 1.2 and Appendix C) and bringing new evidence, not preference alone.

**Reading rule for numbers:** targets are labelled "target," examples are labelled "example," and estimates are labelled "estimate." If a number has no label and no measurement behind it, treat it as an error and fix the document.

**Change rule:** when a locked decision changes, update this document, the decision log, and any affected acceptance criteria in the same pull request. A decision that lives only in chat does not exist.

## 1. What the three source documents said — and what changed

Three documents were analysed in full:

- **Source A — Context Pack v1.0 (29 Dec 2026, 8 pages).** The original concept: Discover, Trust, Track; TSEC / University of Mumbai beachhead; FastAPI + MongoDB; 10–20 listing sources; tracker-first roadmap; weighted OfferCheck scoring.
- **Source B — Hassle-free Idea Document (29 Dec 2026, 11 pages).** The correction: Capture as its own layer, Campaign Radar and Proof Chain, hard safety floors, 3-source Discover pilot, relational database, differentiator-first roadmap.
- **Source C — Partner Idea Document v2 (1 Jan 2027, 11 pages).** The partner-facing consolidation: Discover confirmed core, five screens, ownership split, partner decisions listed, checkpoint order refined.

Source B fixed Source A's real failure modes. Source C confirmed the product shape but left engineering choices open. This final version keeps B's corrections, accepts C's confirmations, restores A's useful specificity (beachhead, API surface, scoring weights, metrics), and closes the remaining engineering gaps.

### 1.1 What each source contributed

| Source | Kept | Superseded |
|---|---|---|
| A: Context Pack | Beachhead, batch-aware India-first positioning, scoring weights as starting point, API sketch, metrics, demo script, honest resume rule | MongoDB, 10–20 sources at launch, tracker-first order, cancellable weighted score |
| B: Hassle-free | Capture-first design rules, hard floors, Proof Chain, Campaign Radar, relational DB, 3-source pilot, kill criteria | Owner/beachhead left generic; framework left open |
| C: Partner v2 | Discover core confirmation, five screens, ownership split, partner decision list, refined checkpoints | Accounts deferred to Checkpoint 5; stack and frontend left open |

### 1.2 Conflicts resolved

| Conflict | Resolution | Reason |
|---|---|---|
| 3 layers vs 5 layers | Five layers. Capture and Radar are named layers. | Capture decides adoption; Radar is the differentiator. Hiding them inside other layers caused the original tracker-abandonment risk. |
| 10–20 sources vs 3 sources | Up to 3 permitted sources in the pilot; expand one at a time behind a freshness gate. | Listing maintenance and terms compliance are the scarcest resources. Three fresh sources beat twenty stale ones. |
| MongoDB vs relational | PostgreSQL from day one, including local development via Docker. | The data is relational: users own applications; applications have stage events, checks, reminders, verification steps. Foreign keys and constraints prevent whole classes of bugs. |
| Tracker first vs checker first | Checker vertical slice first, with guest mode + minimal account-to-save. | A generic tracker proves nothing. The checker is the reason this product exists. |
| Accounts late vs early | Guest check stores nothing; account required to save anything personal. | Saving personal pipelines without per-user isolation is a security defect, not a roadmap choice. |
| Flask vs FastAPI | FastAPI. | Typed request/response models, built-in validation, and automatic OpenAPI documentation reduce partner coordination cost. |
| Server-rendered vs SPA | Server-rendered Jinja2 + small vanilla JavaScript, progressive enhancement. No separate frontend build chain in the MVP. | Two students should maintain one codebase, one auth model, and one deployment. A SPA can be reconsidered only with evidence. |
| Weighted score alone | Weighted score + hard floors + separate confidence. | Arithmetic must not talk a student out of a payment warning, and missing evidence must not look like safety. |
| "Anonymous" hashed fingerprints | Keyed HMAC fingerprints, consent, banded counts, suppression below threshold, expiry. | A plain hash of a phone number or UPI ID is reversible by dictionary attack. Calling it anonymous would be false. |
| Bulk links fetched for extraction | Parse the URL only in the MVP. Fetch only allowlisted official domains, later, with SSRF controls. | Fetching arbitrary user-supplied URLs from the server is a server-side request forgery risk and a terms risk. |

### 1.3 Senior-review additions not in any source

These are new in this version and are deliberate:

1. **Confidence separate from risk.** A two-line message with no sender, link, or company evidence cannot be Low Risk; it is Needs Verification with low confidence.
2. **No arbitrary URL fetching.** Bulk capture extracts from URL structure and known-source patterns, never by crawling whatever a user pastes.
3. **PII redaction before storage.** Pasted text is scanned for Aadhaar-like, PAN-like, bank, and card patterns; the user is warned and those spans are masked before any save.
4. **User-verified is an attestation, not an override.** The system verdict stays visible beside "I verified this myself on [date]."
5. **Quarantine is a flag, not a stage.** A high-risk item keeps its stage history but is excluded from pipeline counts and next-action promotion until resolved.
6. **Evaluation splits by campaign and company** to prevent near-duplicate leakage inflating accuracy.
7. **Idempotent bulk capture and undo.** Retrying a paste must not double a pipeline; a whole batch can be undone.
8. **Source registry with permission status.** Every listing source has an owner, terms-checked date, access method, and kill switch.

## 2. Problem, users, and beachhead

### 2.1 Four failures at once

| Failure | What happens | Cost to the student |
|---|---|---|
| Discovery scatter | Openings hide across career pages, LinkedIn, college notices, and WhatsApp forwards. Batch, degree, and lateral-entry eligibility is rarely clear. | Deadlines pass before the student hears about the role. |
| Fake offers | Scammers use real company names, personal email IDs, lookalike domains, unrealistic stipends, and urgent payment pressure: registration fees, training charges, security deposits. | Money and identity documents handed to impersonators. |
| Tracking loss | Applications live in screenshots, spreadsheets, and memory after a many-role sitting. | Follow-ups, assessment dates, and deadlines slip; the student cannot list where they applied. |
| Manual-entry hassle | A tracker that needs a filled form per application is abandoned after the first few. | The tool that was meant to help becomes another chore, so nothing is tracked at all. |

**Key insight:** pasting a full message is only worth the effort when an offer looks suspicious. Routine tracking must be bulk, one-tap, or automatic. Every design decision in this document is downstream of that sentence.

### 2.2 Primary user

An Indian engineering student, graduation batch 2027 or 2028, applying to roughly 30–100 SDE, AI/ML, Data, or Product internships in a season, often in sprees of 10–20 applications in one sitting. They use WhatsApp forwards and college groups as an information channel, may be a diploma or lateral-entry student whose eligibility is often ambiguous, and cannot easily tell a lookalike domain from a real one under time pressure.

**Jobs to be done:**

- "Show me real openings I am actually eligible for, before they close."
- "Remember everywhere I applied without making me do data entry."
- "Tell me, in plain language, whether this message is safe to trust — before I pay or share documents."
- "Tell me the one thing I should do today."

### 2.3 Beachhead

**Initial beachhead (to validate, not a partnership claim):** TSEC / University of Mumbai IT students in the January–March 2027 internship season, per Source A. Preloaded real deadlines and a known cohort kill the empty-state problem and make interviews and concierge tests reachable.

If access to that cohort proves unrealistic, the fallback is any single college community where the team can recruit 10 interviewees and 5 concierge students within two weeks. One dense cohort beats a thin public launch: Campaign Radar, word of mouth, and deadline coverage all need density.

**Secondary users, later:** college placement cells (impersonation alerts, verified listings for their students) and companies (impersonation reports). They are beneficiaries in the MVP, not customers with dashboards.

**Non-users, deliberately:** experienced professionals, non-student job seekers, and global-first audiences. Serving them early dilutes batch-aware eligibility, INR stipends, Indian locations, and the trust wedge.

## 3. Product principles and non-goals

### 3.1 Principles that decide arguments

| Principle | In practice |
|---|---|
| Capture first, forms last | Links, one-tap saves, and imports bring data in. Forms fill gaps later, optionally. |
| One tap where possible | Save, Mark Applied, Add all. If it needs typing, ask why. |
| Bulk over one-by-one | Application sprees happen in batches, so capture works in batches. |
| Defaults do the work | Date = today, status = Applied, reminder = sensible default, timezone = Asia/Kolkata unless changed. Edit only exceptions. |
| Paste only for suspicion | Full-message paste is for OfferCheck, not routine tracking. |
| Next action over list | Home answers "what do I do now?", not "here are 40 rows." |
| Explain every verdict | Every risk level lists exact reasons, evidence, and what to verify manually. No black boxes. |
| Honest wording | Listings are "verified-source," never "100% genuine." Verdicts are risk levels, never "definitely a scam." |
| Precision where it counts, recall where it protects | Be precise before High Risk; be generous with Needs Verification. A small startup using Gmail alone lands in Needs Verification, not High Risk. |
| Privacy by default | Store the minimum, warn against pasting ID or bank details, allow export and delete, share only anonymous patterns with consent. |
| Ship in checkpoints | Each checkpoint is independently usable and demoable, with a continue/kill criterion. Nothing big-bang. |

### 3.2 Never list

- Never publicly label a company a "scam" on a score or on unreviewed reports alone.
- Never circumvent site logins, paywalls, robots restrictions, or terms of use.
- Never sell user data or use pasted messages for advertising.
- Never auto-apply to jobs on a user's behalf.
- Never ask a student to pay anything to verify an offer, and never present a payment link inside a risk report.
- Never claim accuracy, users, or impact that has not been measured.

## 4. Scope: MVP, later, and never

### 4.1 MVP (the sharp vertical slice)

| Area | In the MVP |
|---|---|
| Check | Paste a suspicious offer → verdict, confidence, exact reasons, guidance, payment-trap pause, quarantine, Proof Chain checklist. Guest mode stores nothing; signed-in users can save the result. |
| Capture | Bulk link paste with URL-only extraction, dedupe, one review screen, Add all, undo. Quick Add with two fields. CSV import if it stays simple. Capture inbox (dump now, triage later) in lite form. |
| Tracker | Stages, deadlines, risk badges, quarantine separation, notes, resume version, stage history. |
| Today | Next actions first: closing deadlines, assessments, follow-ups, pending verifications. In-app reminders; email reminders once a provider is configured. |
| Discover pilot | Up to 3 permitted official sources, provenance and freshness on every listing, eligibility filters, explainable Top matches, one-tap Save, Apply on official site. |
| Quality | Labelled OfferCheck evaluation set, auth-isolation tests, capture usability test, listing freshness measurement. |
| Accounts | Sign up, log in, log out, password reset, data export, account deletion. Per-user isolation enforced server-side on every query. |

### 4.2 Explicitly later

Browser extension and share-sheet save; email parsing (privacy-gated, approval-based); screenshot OCR for WhatsApp forwards; offer-letter PDF and email-header forensics; JD–resume match score; Campaign Radar with real opt-in data at scale; placement-cell dashboard; anonymous cohort benchmarks; MCP access; mobile app; monetisation.

"Later" means after the MVP is used by real students in season. It does not mean next weekend.

### 4.3 Scope guardrail

Any feature request must answer three questions before it enters a checkpoint: Which of the four failures does it fix? What manual work does it remove or what harm does it prevent? What existing item leaves the checkpoint to make room? If it cannot answer, it goes to the later list without debate.

## 5. Screens and user journeys

### 5.1 Five screens

| Screen | What it shows | Main action |
|---|---|---|
| Today | "What should I do now?" Closing deadlines, assessments, follow-ups, pending verifications, and later Radar alerts. | Act on the next step |
| Discover | Verified-source listings matched to batch and skills, with source, last-verified time, stipend, deadline, filters, and Top matches with reasons. | Save, or Apply on official site |
| Capture | Bulk link paste, extraction review, duplicates removed, Quick Add, CSV import, capture inbox. | Add all as Applied today |
| Check | Paste a suspicious message; verdict, confidence, exact reasons, Proof Chain, quarantine state, and later Radar matches. | Check this offer |
| Tracker | Pipeline by stage, risk badges, deadlines, next action per application, quarantined items separate. | Update stage, follow up |

Every screen must define its empty, loading, error, and stale-data states. An empty Discover feed says when listings were last verified and offers Capture and Check instead of a blank page. A failed ingestion run labels listings stale; it never silently presents old data as fresh.

### 5.2 Journeys, counted in steps

| Journey | Steps | Effort |
|---|---|---|
| Discover and apply | Open Discover → Top match for your batch → Apply on official site → one tap Mark Applied → reminders set. | 2 taps |
| Bulk application spree | Apply on official sites → paste all links → one review screen → Add all as Applied today. | 1 paste, 1 tap |
| Suspicious WhatsApp offer | Paste message → verdict with reasons → payment-trap pause if money is asked → quarantined with Proof Chain → optional anonymous Radar report. | 1 paste |
| Genuine recruiter email | Paste or Quick Add → Low Risk, fields pre-filled → enters pipeline at the right stage → follow-up reminder set. | Seconds |
| Daily next actions | Open Today → deadline closing, assessment tomorrow, silence follow-up, verification pending → act, done. | Glance + tap |

Notice what is missing: nobody fills a form per application, nobody pastes routine applications, and nobody has to remember deadlines. The only paste that asks for effort is the suspicious message — exactly the moment where effort protects the student.

## 6. Functional specification

### 6.1 Discover: verified-source listings

**Sources.** Only official company career pages, official applicant-tracking systems, or permitted hiring sources. Every source is entered in a source registry before ingestion: owner, access method (official API, permitted feed, manual curation, link-only), terms-checked date, rate limit, and kill switch. If a source does not permit ingestion, the team links out or curates manually with permission. Scraping against terms is out of scope permanently.

**Pilot shape.** Up to 3 sources. At least one may be manual curation of official links with structured fields; that is a legitimate pilot, not a shortcut to hide. A source graduates from pilot only after two consecutive weeks (target) of freshness within the service levels in Section 11.4.

**Listing card.** Company, role, track (SDE / AI-ML / Data / Product), location and remote/on-site, stipend in INR where stated, deadline where stated, eligibility (graduation batch, degree, lateral-entry note), skills, source name, source URL, first seen, last verified, and freshness state. Unknown fields say "not stated," never a guessed value.

**Freshness states.**

- **Verified:** source checked within 48 hours (target) and listing still present.
- **Stale:** not verified for over 7 days, or the last check failed. Shown with a stale label and demoted in ranking.
- **Expired:** deadline passed, or the official link is confirmed dead on re-check. Removed from the feed, kept in history for ghost-listing analysis. Never hard-deleted.

**Deduplication.** The same role from two sources becomes one card. Fingerprint: normalised company + normalised role tokens + location, with canonical source URL as a strong key. Fuzzy matches below the auto-merge threshold are queued for human review, not merged silently. Reposts update `last_seen_at` and increment a repost counter; long-lived repeatedly reposted listings with no deadline are flagged as possible ghost listings for review, not accused publicly.

**Filters.** Role/track, graduation batch, degree, skills, location, remote/on-site, stipend floor, closing-soon window. Ineligible listings are hidden by default with a visible "show ineligible" toggle that labels why each is ineligible. Hiding must never be silent.

**Ranking (deterministic and explainable in v1).** Top matches score, normalised to 100:

| Factor | Weight | Notes |
|---|---:|---|
| Eligibility match | 30 | Batch and degree match; unknown eligibility scores partial, never full. |
| Deadline urgency | 25 | Peaks inside 7 days; expired listings are excluded, not ranked. |
| Skill overlap | 20 | Student skills vs listing skills; missing skill data scores neutral. |
| Freshness | 15 | Decays with time since last verified; stale listings are penalised here and labelled. |
| Source quality | 10 | Official API above permitted feed above manual curation. |

Each card shows its top three reasons in plain language, for example "matches your batch; closes in 3 days; Python listed." Ranking learns from behaviour only after real usage data exists and an evaluation shows it helps; until then deterministic beats clever.

**One-tap handoff.** Save creates a tracker application in Saved stage with company, role, deadline, source, and link already filled. Apply on official site opens the official page; returning, one tap marks Applied and starts reminders. No re-typing at any point.

### 6.2 Capture: tracking without the data-entry job

**Target to test:** 15 applications captured in under 2 minutes by bulk paste, faster and calmer than the student's current spreadsheet method.

| Method | Student does | Effort | When |
|---|---|---|---|
| One-tap Save / Mark Applied | Taps once on a Discover listing. | 1 tap | MVP |
| Bulk link paste | Pastes 10–20 links, one per line; reviews one screen; Add all. | 1 paste + 1 tap | MVP, the heart |
| Quick Add | Types company + role; date and status default. | 2 fields | MVP |
| CSV import | Uploads their existing sheet; columns matched once, previewed, then imported. | 1 upload | MVP if simple |
| Capture inbox | Dumps links mid-spree with zero decisions; triages later in one batch. | Dump now, sort later | MVP-lite |
| Browser extension / share sheet | Saves from a careers page in one click. | 1 click | Later |
| Email capture | Confirmation and interview emails suggest stage updates; student approves each. | Approve only | Later, privacy-gated |
| Screenshot / WhatsApp share | OCR text sent to OfferCheck. | 1 share | Later |

**Extraction rules (MVP).** The server parses each pasted URL — host, path, and slug tokens — and matches known-source patterns to extract company and role where the URL itself carries them. It does not fetch arbitrary URLs. Unknown links are still saved with the host as a provisional company label and a gentle next action to confirm details. A half-filled saved record beats a perfect form abandoned halfway.

**Review screen.** One screen for the whole batch: ready items, duplicates removed or flagged, missing deadlines noted. Example wording: "14 ready, 2 duplicates removed, 3 missing deadlines." Missing fields never block saving; they become next actions such as "add deadline for BrightCode," not error messages.

**Duplicate handling.** Same canonical link, or same normalised company + role + deadline, is merged or flagged — never silently doubled. Uncertain matches are shown side by side in review for a one-tap decision.

**Idempotency and undo.** Each bulk submission carries a client-generated batch ID; resubmitting the same batch returns the original result instead of creating duplicates. A completed batch can be undone in one tap, which soft-deletes exactly the records that batch created and leaves pre-existing records untouched.

**CSV safety.** Import is capped (500 rows, 2 MB as starting limits), previewed before commit, and tolerant of column order and common header synonyms. Exported CSV cells beginning with `=`, `+`, `-`, or `@` are escaped so a spreadsheet cannot execute them as formulas.

### 6.3 Check (OfferCheck): explainable verdicts, hard safety floors

OfferCheck uses clear rules first, not AI. Every point traces to a named reason a student can understand and show a recruiter or placement officer. A learned model may be considered later only with labelled data, a measured improvement, and reasons that remain explainable.

**Input.** Pasted message text, a pasted link, or structured fields from capture. The extractor pulls what it can: claimed company, role, stipend, deadline, sender email and domain, links and their registrable domains, payment ask and method, phone or UPI identifiers (for fingerprinting only, with consent), and process claims such as "no interview."

**Before storage.** Pasted text is scanned for identity and financial patterns (Aadhaar-like, PAN-like, card-like, bank-account-like). If found, the student is warned, those spans are masked, and the raw text is stored only if the student explicitly chooses to save it. Guest checks store nothing at all.

**Signals and starting weights.** Weights are a starting point to tune only against the labelled evaluation set (Section 11.2). A rules change without an evaluation delta does not merge.

| Signal | Weight | Example evidence shown to the student |
|---|---:|---|
| Payment request (fee, deposit, training charge) | +40 | "Asks for a Rs 1,999 registration fee." |
| Lookalike domain impersonating a known brand | +30 | "Sender domain `g00gle-careers.in` resembles `google.com` but is not it." |
| Personal email claiming a known brand | +25 | "Claims to be Google but writes from a Gmail address." |
| Impossible timeline (offer with no process, payment same day) | +25 | "Offer arrived one day after applying, with no assessment or interview." |
| Guaranteed selection / no interview | +20 | "Promises selection without any interview." |
| Confirmed campaign match (Radar, later) | +20 | "Matches a reviewed campaign pattern reported by other students." |
| Urgency or pressure | +15 | "Demands payment within 2 hours." |
| Suspicious link (shortener, mismatched domain, download) | +15 | "Link goes to a shortened URL, not the company site." |
| Unrealistic stipend for role and city | +10 | "Stipend is far above the range for this role; verify on the official page." |
| Secrecy from college or family | +10 | "Asks you not to tell your placement cell." |
| Weak company footprint | +10 | "No official careers page or company domain could be matched." |
| Verified official domain match | −25 | "Sender domain matches the company's official domain." |
| Role found on official careers page | −20 | "This role is listed on the official careers page." |
| Genuine process history (official assessment/interview) | −15 | "You attended an assessment through the official channel." |

Positive evidence is capped at −35 total. The displayed score is clamped to 0–100 after floors are applied, and the result records the raw score, the floor applied if any, every reason with its weight, and the rules version.

**Hard safety floors — the fix that matters most.** In a plain weighted score, positive signals could cancel a payment demand and produce a dangerously low score. Floors override arithmetic:

1. Any payment request → at least **Needs Verification**, no matter what else looks good.
2. Payment plus urgency, secrecy, guaranteed selection, personal-email brand claim, or lookalike domain → **High Risk**, always.
3. Lookalike domain plus brand claim → at least **Needs Verification**; with any payment or urgency signal → **High Risk**.
4. Insufficient evidence — no verifiable sender, domain, link, or company match — cannot be **Low Risk**. It is Needs Verification with low confidence.
5. Positive evidence can lower a score, but it can never erase a money demand.

**Verdict bands.** Low Risk 0–29, Needs Verification 30–59, High Risk 60–100, subject to floors. Guidance is specific per verdict:

| Verdict | Meaning | Guidance shown |
|---|---|---|
| Low Risk | No major warning signs found. | Still verify sender-domain spelling and the offer letter before sharing personal documents. |
| Needs Verification | Some signals look off, or proof is missing. | Follow the Proof Chain before trusting or paying anything. |
| High Risk | Strong scam-pattern signals. | Quarantined out of the main pipeline. Do not pay; verify through the official website. |

**Confidence.** Reported separately as High, Medium, or Low, based on evidence completeness: identifiable sender and domain, a checkable link, a matched company record, and process history. Confidence answers "how much could we actually check?"; the verdict answers "what did the evidence show?" Conflating them is how sparse scam messages slip through as Low Risk.

**Domain checks.** Parse the registrable domain correctly, so `google.com.evil.example` is recognised as `evil.example`, not Google. Compare against the verified company registry using edit distance and homoglyph normalisation (for example `g00gle`, `goog1e`, `google-careers` variants). Free-email providers claiming a known brand are flagged; a small unknown startup using Gmail is Needs Verification, not High Risk. Domain age and DNS/MX presence may be added as cached, asynchronous signals; a slow lookup must never block the verdict, and an unavailable lookup lowers confidence rather than raising risk.

**Quarantine.** High Risk items are saved only if the student chooses, are clearly marked, and are excluded from pipeline counts, conversion stats, and next-action promotion. They remain visible in a separate quarantined section with their Proof Chain. Needs Verification items may enter the pipeline flagged "verification pending."

**User attestation.** After manual verification, the student can mark "I verified this myself," with date and method. The system verdict remains displayed beside the attestation. Attestation removes quarantine only for Needs Verification; a High Risk item additionally requires completing the Proof Chain steps. This protects the student from their own rushed tap while respecting their judgement.

**Feedback loop.** The student can mark an outcome: confirmed genuine, confirmed fake, paid (with a support-first response, never blame), or unsure. Feedback enters a review queue; pattern and domain updates happen only after human review. One report never changes a public label.

### 6.4 Proof Chain, payment trap, and timeline intelligence

**Proof Chain.** Every Needs Verification or High Risk result carries a checklist, ticked off inside the tracker so verification feels like progress:

1. Find the official careers page yourself — type the company domain, do not follow the message's link.
2. Compare the recruiter domain letter by letter with the official domain.
3. Confirm the role exists on the official page, or ask why it does not.
4. Send the polite proof request (Appendix B) asking the recruiter to reply from an official company email or share the official job link.
5. Confirm no payment is required at any stage, in writing.
6. Only then share documents, and only through the official channel.

**Payment-trap interruption.** If a message asks for a fee by UPI, QR code, or personal account, the product does not merely warn. It pauses the flow: "Do not pay yet. Send this risk report to a trusted person or your placement cell, and verify through the official website first." A shareable risk report — reasons and evidence, no private data, no payment identifiers — makes that one tap. Scams run on urgency; interrupting urgency is real protection.

**Timeline intelligence.** The tracker knows the history, so it can spot journeys that make no sense: applied yesterday, no assessment, no interview, offer today, payment demanded tonight. That combination is more suspicious than any single keyword, and only a tracker-plus-checker can see it. Timeline signals require the student's own recorded stage events; absent history lowers confidence instead of inventing a timeline.

### 6.5 Tracker, Today, reminders, and stats

**Stages.** Saved → Applied → Assessment → Interview → Offer Received, with Rejected and Withdrawn as terminal stages. Every transition writes an append-only stage event with timestamp and source (manual, capture, import, attestation). Current stage is stored for fast reads and must always agree with the latest stage event; a consistency test enforces this.

**Application fields.** Company, role, source, link, deadline, applied date, stage, resume version, notes, stipend where known, recruiter email where relevant, risk badge linked to the latest check, quarantine flag, and next action. Fields are optional at capture and completed over time.

**Today queue.** Computed, not stored as a list to maintain: deadlines closing within 7 days, assessments within 48 hours, silence beyond the follow-up threshold (default 14 days after Applied, 7 days after Interview, adjustable), pending verifications, and missing-field prompts capped so Today never becomes a guilt list. Each item states why it is there and offers one primary action. Completing or snoozing an item is one tap.

**Reminders.** In-app first; email when a provider is configured and the student opts in. Deadline reminders at 7, 2, and 1 days (defaults, adjustable); follow-up and verification reminders from the Today rules. All times are stored in UTC and displayed in the student's timezone, default Asia/Kolkata. Reminder jobs are idempotent: a deduplication key per application, type, and due date means a retried job never double-sends. WhatsApp reminders only through the official WhatsApp Business API, later, with explicit opt-in — never through unofficial automation.

**Stats.** Applied count, response, assessment, interview, and offer rates, median days per stage, deadlines caught versus missed, capture method mix. Stats are a by-product of tracking and a motivation aid, not the product. Quarantined items are excluded. Small-sample rates show their denominator ("2 of 9") so a student is not misled by percentages on tiny numbers.

### 6.6 Campaign Radar: one student warns the next

A single suspicious message is easy to doubt. A pattern is not. Campaign Radar changes the question from "does this message contain a bad word?" to "are students being targeted by this exact campaign right now?"

Example wording, with example counts: "High Risk. A band of 10–19 students reported a very similar message in the last 7 days. The same payment identifier and lookalike domain appeared across reviewed reports. This looks like an active campaign impersonating BrightCode."

**How it works, safely:**

- Opt-in only. With explicit consent, the system stores keyed-hash fingerprints (HMAC-SHA256 with a server-side secret and key version) of normalised indicators: recruiter domain, phone, payment identifier, and a near-duplicate template signature. Raw indicators and raw messages are not stored for Radar.
- Near-duplicate matching uses normalised template shingles so the same script matches even when name, stipend, or claimed company changes slightly. The matching threshold is tuned on simulated and labelled data before real data is accepted.
- Only banded counts are shown (5–9, 10–19, 20+). Counts below 5 distinct reporters are suppressed entirely, so nobody can work out who reported.
- Reports have states — pending, confirmed, rejected — and only reviewed patterns influence verdicts. Rate limits, account-age requirements, and reporter-history checks resist brigading. There is no public "scam" label on a company from reports alone; language stays at "risk signals found."
- Fingerprints expire after 90 days without a matching report (starting policy), and consent withdrawal deletes the student's fingerprints.
- Later, a placement cell could see "students are being targeted by fake offers impersonating these companies" and warn everyone early. That alert is aggregate-only and reviewed before sending.

**Gate:** Radar ships first on simulated reports to prove matching and privacy controls. Real opt-in data is accepted only after the privacy review in Section 10.3 and a minimum active cohort make suppression thresholds meaningful. A Radar that cannot protect reporters must not launch, however good the demo looks.

## 7. Architecture

### 7.1 Shape: one modular monolith

InternshipShield is a single deployable application with strict internal module boundaries. Microservices, a separate SPA, and a message-queue fleet are explicitly rejected for the MVP: they multiply deployment, auth, and debugging cost for a two-student team without buying anything at beachhead scale. Modules communicate through typed service functions, so a module can be extracted later if evidence ever demands it.

```text
[Official sources] --scheduled, permitted--> [Ingestion adapters]
                                                    | normalise, dedupe,
                                                    | provenance, expiry
                                                    v
[Browser] <--> [FastAPI app: Jinja2 pages + JSON API]
                    |-- auth and per-user isolation
                    |-- capture service (URL parse, dedupe, bulk, CSV)
                    |-- OfferCheck engine (extractors, checkers, floors)
                    |-- discover service (filters, explainable ranking)
                    |-- tracker service (stages, Today queue, stats)
                    |-- reminder scheduler (idempotent jobs)
                    |-- radar service (later, gated)
                    v
               [PostgreSQL]        [Email provider, when configured]
```

### 7.2 Locked stack

| Layer | Choice | Why |
|---|---|---|
| Language and framework | Python, FastAPI, Pydantic | Typed validation, automatic OpenAPI docs, one language for web, ingestion, and evaluation. |
| Pages | Jinja2 templates, custom CSS design tokens, small vanilla JavaScript | No frontend build chain; pages work with JavaScript disabled for core flows; mobile-responsive. |
| Database | PostgreSQL, SQLAlchemy 2, Alembic migrations | Relational integrity, constraints, transactions for bulk capture, JSONB only where genuinely schemaless. |
| Background work | Separate worker process from the same codebase; cron-style scheduling initially | Ingestion, freshness checks, reminders. No Redis or Celery until job volume proves the need. |
| Auth | Email + password, Argon2id hashing, secure session cookie, CSRF protection on forms | Standard, auditable, no password ever stored or logged in plain text. |
| Testing | pytest, recorded ingestion fixtures, Playwright for critical journeys later | Fast unit tests for checkers; end-to-end only where it earns its keep. |
| Deployment | Docker Compose: app, worker, PostgreSQL, reverse proxy with HTTPS | Runs identically on a laptop and a small server; one-command local start. |
| CI | GitHub Actions: tests, evaluation harness, lint, type check | A red evaluation blocks a rules change. |

SQLite may be used for throwaway local experiments, but it is not the system of record and no feature may depend on SQLite-only behaviour. Developing against PostgreSQL from day one avoids a migration project disguised as a launch task.

### 7.3 Module boundaries

- `checkers/` — one module per signal family (payment, domain, pressure, promises, footprint, timeline). Each checker is a pure function from extracted evidence to reasons; independently unit-testable; no database access.
- `capture/` — URL parsing, known-source patterns, dedupe, bulk batches, CSV import. Never fetches arbitrary URLs.
- `ingestion/` — one adapter per source behind a common interface returning normalised listings; each run logs fetched, added, updated, expired, and failed counts.
- `services/` — tracker, Today queue, ranking, reminders, reports. Owns transactions.
- `web/` — routes and templates. Thin: validate input, call a service, render. Business rules never live in templates.
- `evaluation/` — labelled dataset loader, metrics, threshold reports. Runs in CI.

Rules are versioned. Every stored verdict records `rules_version`, so a past verdict can always be explained and re-evaluated against newer rules without rewriting history.

### 7.4 Repository layout

```text
internshipshield/
  app/
    checkers/        OfferCheck signal modules
    capture/         bulk paste, Quick Add, CSV, dedupe
    ingestion/       permitted-source adapters
    services/        tracker, today, ranking, reminders, radar
    web/             routes, templates, static assets
    models.py        SQLAlchemy models
    schemas.py       Pydantic request/response models
  migrations/        Alembic
  tests/             unit, API, ingestion fixtures, evaluation set
  docs/              this blueprint, ADRs, evaluation reports
  README.md          problem, demo, architecture, run in 3 commands, honest limits
```

Trunk-based development with small pull requests, conventional commits, issues labelled by checkpoint, and an architecture decision record (ADR) for stack, scoring, source, and privacy choices.

### 7.5 Reliability and performance budgets

- Feed, Today, and pipeline reads: p95 under 500 ms at beachhead scale (target).
- OfferCheck verdict for pasted text: under 2 seconds (target); slow domain lookups are cached or asynchronous and never block the verdict.
- Ingestion failure must not take down the product. Stale data is labelled, never silently wrong.
- Bulk capture of 20 links completes in one transaction per batch; partial failure returns per-item results, never a half-applied mystery state.
- Health endpoint reports app and database status. Structured JSON logs carry request IDs and never carry message text, passwords, or payment identifiers.
- Database backups run daily once real users exist, with a tested restore before public beta. An untested backup is a hope, not a backup.

## 8. Data model

All tables use UUID primary keys, `created_at` and `updated_at` timestamps in UTC, and soft deletion where user data or history matters. Foreign keys and unique constraints enforce invariants in the database, not only in application code.

| Entity | Key fields | Invariants |
|---|---|---|
| `users` | email, password_hash, name, college, graduation_year, degree, skills, preferred_locations, timezone, consent flags | Email unique and case-insensitive; password hash only; deletion cascades or anonymises per Section 10. |
| `companies` | name, normalised_name, official_domains, careers_url, verified, report_count | Normalised name unique; domains stored registrable-only. |
| `sources` | name, access_method, terms_checked_at, permission_status, rate_limit, owner, kill_switch | No ingestion run without `permission_status = permitted`. |
| `listings` | company_id, source_id, role, track, location, remote, stipend_inr, deadline, eligibility, skills, source_url, fingerprint, first_seen_at, last_verified_at, status, repost_count | Fingerprint unique among active listings; status in active/stale/expired; deadline may be null, never guessed. |
| `applications` | user_id, company_id nullable, listing_id nullable, company_name_text, role, source, link, deadline, applied_date, stage, resume_version, notes, quarantined, capture_batch_id | Every query scoped by user_id; stage agrees with latest stage event. |
| `stage_events` | application_id, from_stage, to_stage, source, at | Append-only; no updates or deletes except account deletion. |
| `risk_checks` | user_id nullable for guest audit counts, application_id nullable, score, raw_score, floor_applied, verdict, confidence, reasons JSONB, rules_version, evidence_summary, raw_text_stored flag | Reasons always present; guest checks store no message text and no identifiers. |
| `verification_steps` | application_id or risk_check_id, step_code, completed_at, method | Proof Chain progress survives across sessions. |
| `reminders` | application_id, type, due_at, sent_at, channel, dedupe_key | Dedupe key unique; a reminder sends at most once. |
| `capture_batches` | user_id, client_batch_id, item_count, result_summary, undone_at | `(user_id, client_batch_id)` unique for idempotency. |
| `reports` | reporter_id, risk_check_id, outcome, status, reviewed_at, reviewer_note | Status pending/confirmed/rejected; unreviewed reports affect nothing public. |
| `radar_fingerprints` | indicator_type, hmac_hash, key_version, template_signature, first_seen_at, last_seen_at, report_count, expires_at | No raw indicator stored; expiry enforced by job; consent required. |
| `ingestion_runs` | source_id, started_at, finished_at, fetched, added, updated, expired, failed, error_summary | Every run leaves a report, including failures. |

**Indexes that matter:** applications by `(user_id, stage)`, applications by `(user_id, deadline)`, listings by `(status, deadline)`, listings fingerprint, stage events by application and time, reminders by `(due_at, sent_at)`, fingerprints by `(indicator_type, hmac_hash)`.

**Retention defaults (starting policy, reviewed before public launch):** saved raw message text only on explicit save, deletable per item; risk-check evidence summaries kept while the application exists; Radar fingerprints expire after 90 days without a match; deleted accounts purged from live tables immediately and from backups within one backup cycle; exported data provided as JSON and CSV before deletion.

## 9. Interface contract

Pages are server-rendered; the JSON API below powers progressive enhancement, future clients, and tests. All endpoints require auth except the guest check, which is rate-limited and stores nothing. Errors use one shape: `{"error": {"code": "...", "message": "...", "fields": {...}}}` with correct HTTP status codes. Lists are paginated. Every response that contains a verdict includes reasons and rules version.

| Area | Endpoints |
|---|---|
| Auth | `POST /auth/signup` · `POST /auth/login` · `POST /auth/logout` · `POST /auth/password-reset` · `GET /me` · `GET /me/export` · `DELETE /me` |
| Check | `POST /check` (guest or signed-in; `save: true` requires auth) · `GET /applications/{id}/check` · `POST /applications/{id}/attest` · `POST /reports` |
| Capture | `POST /capture/bulk/preview` · `POST /capture/bulk/commit` · `POST /capture/batches/{id}/undo` · `POST /capture/quick-add` · `POST /capture/csv/preview` · `POST /capture/csv/commit` |
| Discover | `GET /listings?batch=&track=&location=&closing_days=` · `GET /listings/top` · `POST /listings/{id}/save` · `POST /listings/{id}/mark-applied` |
| Tracker | `GET /applications?stage=&risk=&search=` · `POST /applications` · `GET/PATCH/DELETE /applications/{id}` · `POST /applications/{id}/stage` |
| Today | `GET /today` · `POST /today/{item}/complete` · `POST /today/{item}/snooze` · `GET /deadlines?days=7` · `GET /stats` |

**Check response example (illustrative):**

```json
{
  "verdict": "high_risk",
  "confidence": "high",
  "score": 94,
  "raw_score": 90,
  "floor_applied": "payment_plus_pressure",
  "rules_version": "offercheck-1.0",
  "reasons": [
    {"code": "payment_request", "weight": 40,
     "explanation": "Asks for a Rs 1,999 registration fee."},
    {"code": "personal_email_brand_claim", "weight": 25,
     "explanation": "Claims to be Google but writes from a Gmail address."},
    {"code": "urgency", "weight": 15,
     "explanation": "Demands payment within 2 hours."},
    {"code": "no_interview_guarantee", "weight": 20,
     "explanation": "Promises selection with no interview."}
  ],
  "guidance": "Do not pay. Verify through the official careers page.",
  "quarantined": true
}
```

**Authorisation rule, without exception:** every application, check, batch, reminder, and report query is scoped to the authenticated user in the service layer. A request for another user's record returns 404, not 403, so record existence is not leaked. Auth-isolation tests cover every endpoint.

## 10. Security, privacy, and abuse resistance

### 10.1 Threat model

| Threat | Defence |
|---|---|
| Pasted message contains scripts or hostile markup | Treat all pasted text as untrusted; escape on render; never render raw HTML from user input; content-security-policy header. |
| Bulk paste tries to make the server fetch internal or arbitrary URLs (SSRF) | MVP never fetches user URLs. Any future fetching is allowlist-only, with private-IP blocking, redirect re-validation, timeout, and size caps. |
| One user reads another user's pipeline (IDOR) | Service-layer user scoping on every query; 404 on foreign records; isolation tests per endpoint. |
| Credential stuffing and account takeover | Argon2id, login rate limiting with backoff, secure HttpOnly SameSite session cookie, password reset tokens single-use and expiring. |
| CSV formula injection on export | Escape leading `= + - @` cells; cap import size and rows; preview before commit. |
| Student pastes Aadhaar, PAN, bank, or card details | Pre-storage scan, warning, masking; raw text stored only on explicit save; guest mode stores nothing. |
| Report brigading to defame a company | Reviewed report states, rate limits, account-age and history checks, banded counts, no public scam label from reports alone. |
| Radar fingerprint reversal | HMAC with server secret and key version, banded counts, suppression below 5 reporters, expiry, consent withdrawal deletes fingerprints. |
| Scraper abuse of the guest check endpoint | Rate limiting per IP and per account, request size caps, no bulk-check API in the MVP. |
| Secrets leaking into code or logs | Environment-only secrets, secret scanning in CI, logs exclude message text and identifiers, error reports scrubbed. |
| Listing source terms violation | Source registry with permission status and kill switch; official APIs first; attribution stored per listing. |

### 10.2 Privacy commitments

- Purpose-limited collection: account, pipeline, checks the student chooses to save, and consented Radar fingerprints. Nothing else.
- A plain-language privacy note inside the product, before the first paste: what is stored, what is not, and how to delete it.
- Export and delete are self-serve. Deletion is real, including fingerprints and saved message text.
- Reports shared with placement cells or companies are aggregate and reviewed; a student's identity and message are never shared without explicit consent.
- No advertising trackers. Analytics events carry no message content, company names from private pipelines, or payment identifiers.
- India's Digital Personal Data Protection Act considerations — consent notice, purpose limitation, grievance contact, breach process — are reviewed before any public launch. This document is an engineering plan, not legal advice; a qualified review is a launch gate, not an afterthought.

### 10.3 Privacy review gate for Radar

Before real Radar data is accepted, both partners sign off a one-page review covering: consent wording, HMAC key custody and rotation, suppression threshold, banding, retention and expiry job, withdrawal deletion, moderator access, and what a placement-cell alert may contain. Simulated data proves the mechanics first.

## 11. Testing and evaluation

### 11.1 Test layers

| Layer | Covers | Gate |
|---|---|---|
| Unit | Each checker module, floors, confidence, extraction, dedupe, ranking, Today rules | Runs on every pull request; floor tests are mandatory and named. |
| API | Auth, user isolation on every endpoint, bulk idempotency and undo, error shapes | Isolation failure blocks merge, no exceptions. |
| Ingestion | Recorded fixtures per source, normalisation, expiry, dedupe pairs | A source adapter without fixtures does not ship. |
| End-to-end | Check a fake offer, bulk capture, save from Discover, Today action | Critical journeys only; kept small and reliable. |
| Accessibility | Keyboard navigation, focus states, contrast, screen-reader labels on verdicts | Checked per checkpoint; verdict meaning never conveyed by colour alone. |

Definition of done per checkpoint: tests green, evaluation delta reported where rules changed, README updated, demo path works end to end, and no claim in the docs that the code cannot back.

### 11.2 OfferCheck evaluation

**Dataset.** Genuine, suspicious, and borderline offers, collected with consent and anonymised. Borderline cases matter most: the small startup on Gmail, the real company asking for a refundable deposit through official channels, the urgent but genuine deadline. Synthetic examples are labelled synthetic and reported separately; they test mechanics, never headline accuracy.

**Leakage control.** Train/tune and test splits are grouped by campaign and claimed company, so near-identical scam templates cannot appear on both sides and inflate the score.

**Metrics, per verdict band:** precision, recall, and false-positive rate for Low, Needs Verification, and High Risk. Headline metrics, in order:

1. **Dangerous false negatives:** confirmed fakes landing in Low Risk. Target: zero on the labelled test set; any occurrence is investigated before release.
2. **High Risk precision:** of everything labelled High Risk, how much is truly fake. Target: at least 90% on the labelled set before public claims.
3. **Needs Verification recall:** of true fakes, how many are caught at Needs Verification or above. Target: at least 95% on the labelled set.

Targets are starting gates to revise with data, not results. Slice results by claimed-brand size, sender type, and language so a good average cannot hide a bad failure mode. Every rules change prints the metric delta in CI and in the pull request.

**Dataset growth plan (targets):** 60 labelled cases to build Checkpoint 1, 150 before beta claims, with at least one-third borderline. Two people label independently where possible; disagreements are discussed and recorded, because label quality caps metric quality.

### 11.3 Capture and usability evaluation

- Time 5 students adding 15 applications by bulk paste versus their current method. Target: median under 2 minutes and clearly faster than the spreadsheet, with duplicates and missing fields handled without confusion.
- Measure extraction accuracy on real link batches: company and role correct, duplicate decisions correct, missing-field prompts understood.
- First-run test: a new student reaches a saved application or a completed check within 60 seconds of signup (target), without instructions.

### 11.4 Discover freshness service levels (targets)

- Dead-link rate under 2% of active listings, checked weekly.
- Stale listings under 10% of the active feed.
- Source change reflected in the feed within 24 hours for automated sources.
- A source breaching these for two consecutive weeks is paused or killed, however prestigious it is.

## 12. Validation plan

Validation runs before and alongside building, not after. The cheapest time to discover nobody wants this is before Checkpoint 3.

1. **Mom-Test interviews (target: 10 students).** Past behaviour only: "Tell me about the last deadline you missed." "Have you ever received an offer that asked for money? What did you do?" "Show me how you track applications now." No pitching, no "would you use this?"
2. **Concierge test (target: 5 students, one week).** Run their pipelines manually with a sheet and reminders; curate listings and check offers by hand. Every request they make becomes the real feature list, ranked by frequency.
3. **Bulk-capture usability test.** As in Section 11.3. If bulk capture is not clearly faster and calmer, fix capture before building anything else.
4. **Waitlist in class groups.** Measure signups and replies, but weight interview pain stories above waitlist politeness.

**Build gate for heavy investment:** at least 7 concrete pain stories across interviews and at least 5 students already maintaining some tracking system of their own. If the gate fails, shrink to the checker alone or pivot the beachhead — do not build Discover to compensate for unproven demand.

## 13. Roadmap by checkpoint

Each checkpoint is independently usable and demoable, with a continue/kill criterion. Effort ranges are planning estimates for two students working part-time; they assume the validation gate is respected and scope stays cut. A checkpoint starts because the previous one is used or validated, not merely because it is coded.

| # | Checkpoint | Usable result | Continue / kill criterion | Estimate |
|---|---|---|---|---|
| 0 | Validation and foundations | Interviews, concierge test, repo, CI, Docker, database, design tokens, source registry started. | Build gate in Section 12 met, or shrink/pivot. | 1–2 weeks |
| 1 | Check one offer + save result | Guest check with verdict, confidence, reasons, floors, payment trap; account-to-save; quarantine; 60-case evaluation set. | Verdicts on sample offers feel right and explainable to 5 students; zero dangerous false negatives on the set. | 2–3 weeks |
| 2 | Bulk capture + tracker | Bulk paste with review, dedupe, undo; Quick Add; CSV if simple; stages, deadlines, risk badges. | 15 applications captured under 2 minutes median in usability test, beating the spreadsheet. | 2–3 weeks |
| 3 | Discover pilot | Up to 3 permitted sources, provenance, freshness states, filters, Top matches, one-tap Save and Mark Applied. | Listings stay fresh per Section 11.4; students save and apply from the feed. Kill any source whose terms or maintenance cost too much. | 2–4 weeks |
| 4 | Today + Proof Chain + reminders | Next-actions queue, silence intelligence, Proof Chain tracking, in-app and email reminders, shareable risk report. | Students open Today during season and complete verification steps before paying. | 2 weeks |
| 5 | Evaluation hardening + beta | 150-case labelled set, published accuracy, accessibility pass, backups with tested restore, privacy review, closed beta in beachhead. | Precision/recall targets met on the labelled set; beta students return weekly. | 2 weeks |
| 6 | Campaign Radar, simulated then opt-in | Fingerprints and near-duplicate matching on simulated reports; privacy gate; then consented real reports with banded counts. | Matching works with suppression and no privacy leaks in review. Otherwise Radar stays simulated. | 2–3 weeks |
| 7 | Expand and polish | More permitted sources behind the freshness gate, README, screenshots, deployed demo, 60-second demo video. | Freshness holds as sources grow; a stranger can run and understand the project. | Ongoing |

**Explicitly not in this roadmap:** browser extension, email parsing, OCR, PDF forensics, placement-cell dashboard, mobile app, monetisation. Each re-enters only through the scope guardrail in Section 4.3 with user evidence.

## 14. Metrics and analytics

**North star:** useful next actions completed per active student per week — deadline met, follow-up sent, verification finished, suspicious offer checked before payment. Not signups, not applications stored. A product that stores 10,000 applications nobody acts on is failing.

| Area | Metric | Why it matters |
|---|---|---|
| Activation | Signup to first tracked application or completed check, target under 60 seconds | The first minute decides whether capture-first is real. |
| Capture | Median time to capture 15 applications; share captured without manual forms; undo and duplicate rates | Proves the anti-hassle wedge. |
| Retention | Weekly active students during internship season; Today action rate; reminder action rate | Proves the daily habit, in season when it counts. |
| Trust | Dangerous false negatives; High Risk precision; Needs Verification recall; Proof Chain completion; reports confirmed after review | Proves protection without false alarms. |
| Discovery | Active verified listings; median listing age; dead-link and stale rates; save-to-apply conversion | Proves the feed is fresh and used, not merely large. |
| Impact | Deadlines caught versus missed, as reported; high-risk offers flagged before payment, user-confirmed | The outcome the whole product exists for. |

Analytics events are minimal and content-free: `check_completed` with verdict band and rules version, `capture_committed` with item count and method, `today_action_completed` with action type, `listing_saved`, `proof_step_completed`. No message text, no private company names, no identifiers. Metrics are reviewed weekly during season against the checkpoint criteria, and any metric that starts being gamed is replaced, not defended.

## 15. Risks and failure modes

| Risk | Mitigation | Early warning signal |
|---|---|---|
| Scope creep: three products at once | Hard MVP cut, later list enforced, checkpoint kill criteria, scope guardrail. | A checkpoint grows without something leaving it. |
| Listing terms or maintenance burden | Permitted sources only, registry with kill switch, pilot small, provenance and freshness jobs, manual curation fallback. | Stale rate rising; one source consuming all maintenance time. |
| False positives flag genuine offers | Three verdicts, precision-first High Risk, reasons shown, user attestation, published evaluation. | Genuine startups repeatedly landing in High Risk. |
| False negatives miss smart scams | Hard floors, confidence separate from risk, domain checks, timeline intelligence, Radar patterns; never promise Low Risk means genuine. | Any confirmed fake in Low Risk. |
| Defamation or unfair labelling | Risk language only, reviewed reports, banded counts, timestamped checks with rules version. | Pressure to publish a public "scam list." Refuse. |
| Privacy breach or over-collection | Minimum storage, redaction, guest mode stores nothing, HMAC fingerprints, export/delete, privacy gates. | Any feature asking to store raw messages "just in case." |
| Cold start: empty feed, no reports | Checker and capture are useful for the first student alone; preloaded beachhead deadlines; Radar simulated first. | Demo depends on data that does not exist yet. |
| Generic drift against trackers and job boards | Protect the wedge: protection plus capture plus verified-source provenance, India-first and batch-aware. | Roadmap items that any generic tracker could ship. |
| Partner time versus coursework and DSA | Weekly timebox agreed in writing, checkpoint-sized work, each checkpoint demoable, DSA time protected. | Two consecutive weeks with no demoable progress. |
| No revenue | Portfolio and impact first; placement-cell dashboard is the later monetisation path, validated before building. | Building billing before retention. |

## 16. Team operating model

### 16.1 Ownership split

Suggested by layer; adjust to strengths once, then keep stable so accountability is clear.

| Area | Owner |
|---|---|
| Discover ingestion + Capture/extraction: sources, provenance, bulk paste, dedupe, CSV | Partner A |
| OfferCheck + Tracker/Today: extractors, checkers, floors, stages, next actions, reminders | Partner B |
| Shared: data model, screens, evaluation set, student interviews, README and demo | Both |
| Campaign Radar | Both, together, because it touches privacy |

Ownership means: you write the tests, you watch the metrics, you kill the feature if its criterion fails. It does not mean the other partner cannot review or contribute.

### 16.2 Working agreement

- **Weekly timebox** agreed honestly and written here once decided: hours per week, protected DSA/coursework time, and a fixed weekly demo slot where the current checkpoint is shown working, however small.
- **Small pull requests**, reviewed by the other partner. Rules changes include the evaluation delta. Schema changes include the migration and a rollback note.
- **Definition of done:** tests green, evaluation delta where relevant, README or blueprint updated, demo path works, no unmeasured claims.
- **Decision log:** every locked decision change is recorded with date, evidence, and what it supersedes. Chat agreements are copied into the log within 24 hours or they do not count.
- **Kill criteria are real.** If a checkpoint misses its criterion, the default action is shrink, pivot, or stop — continuing requires explicit evidence, not optimism.

## 17. Demo and honest positioning

### 17.1 The 60-second demo

1. Paste a fake WhatsApp offer asking for a registration fee → High Risk, reasons light up, payment-trap pause appears, item quarantined with Proof Chain.
2. Paste 15 application links → duplicates removed, one tap Add all as Applied today → pipeline organised.
3. Open Discover → Top match for your batch with reasons and last-verified time → Save in one tap.
4. Open Today → deadline closing, assessment tomorrow, verification pending.
5. Close on the published evaluation: precision and recall per verdict band, measured on the labelled set.

Every count and listing in the demo is either real measured data or labelled as example data on screen. A demo that quietly fakes traction destroys the trust the product sells.

### 17.2 Resume and LinkedIn line, only once true

> Built InternshipShield, an India-first internship platform (Python, FastAPI, PostgreSQL) combining verified-source discovery, bulk application capture, and explainable fake-offer detection with hard safety floors; [X] active student users, [Y]% High Risk precision on a labelled test set, [Z] deadlines caught in one season.

Every bracket must be measured before it is written. Until then, the honest line is: "Building InternshipShield, a pre-build concept with a labelled evaluation plan," which is still a strong story when the reasoning is this clear.

## 18. Remaining decisions

Engineering decisions are locked in this document. Only decisions that need outside facts or partner agreement remain, each with a default so work never blocks on them.

| Decision | Default if undecided | Decide by |
|---|---|---|
| Final name and domain | Keep InternshipShield; check domain and trademark conflicts before public launch. | Before beta |
| Beachhead confirmation | TSEC / University of Mumbai IT cohort; fallback is any single reachable college community. | Checkpoint 0 interviews |
| First Discover sources | Start with manual curation of official links plus the first source that grants permitted access; add up to 3 behind the freshness gate. | Checkpoint 3 |
| Reminder channel | In-app plus email opt-in. No WhatsApp until official API access and opt-in exist. | Checkpoint 4 |
| Weekly timebox and ownership names | Split in Section 16.1; timebox set at the first weekly demo. | Checkpoint 0 |
| Placement-cell pilot | None in the MVP. Revisit only with beta evidence and a named college contact. | After Checkpoint 5 |
| Hosting provider | Smallest Docker-capable host with automated backups; provider choice must not change the architecture. | Checkpoint 5 |

## Appendix A: Worked OfferCheck examples

All three are illustrative examples, not real cases.

### A.1 High Risk: the classic fake

Message: "Selected for a Google internship, Rs 80,000/month, no interview. Pay Rs 1,999 registration fee within 2 hours. Contact: google.hr.internship@gmail.com."

| Reason | Weight |
|---|---:|
| Payment request | +40 |
| Personal email claiming a known brand | +25 |
| Guaranteed selection, no interview | +20 |
| Urgency | +15 |
| **Raw score** | **100, clamped** |

Floor `payment_plus_pressure` also applies. **Verdict: High Risk, confidence high.** Guidance: do not pay; check the official careers page; item quarantined; Proof Chain offered; optional anonymous Radar report.

### A.2 Needs Verification: the small startup

Message: a two-person startup writes from a Gmail address, describes a real interview process, asks for no money, and links a simple company page that cannot yet be matched to a verified registry entry.

| Reason | Weight |
|---|---:|
| Weak company footprint | +10 |
| No verified domain match | 0, but confidence reduced |

**Verdict: Needs Verification, confidence low** — not because the startup looks fraudulent, but because little could be checked. The Proof Chain asks for an official-domain reply or job link. After the student verifies, attestation is recorded beside the verdict. This is the precision principle working as designed: weak signals never become a High Risk accusation.

### A.3 Low Risk: the genuine process

The student applied on the official careers page, completed an assessment through the official channel, and receives an email from the company's verified domain with no payment ask.

| Reason | Weight |
|---|---:|
| Verified official domain match | −25 |
| Role found on official careers page | −20 |
| Genuine process history | −15 |
| Positive cap applied | −35 total |

**Verdict: Low Risk, confidence high.** Guidance still says: verify the domain spelling and offer letter before sharing personal documents. Low Risk means no warning signs were found; it never means guaranteed genuine.

## Appendix B: Proof Chain templates

**Polite proof request to the recruiter:**

> Hello, thank you for the update. Before I proceed, could you please reply from your official company email address or share the official job posting link for this role? My college placement cell asks us to verify internship offers this way, and to confirm that no fee or deposit is required at any stage. Thank you for understanding.

A genuine recruiter can satisfy this in one reply. Evasion, anger, or renewed urgency after this message is itself a strong signal and should be added to the check as feedback.

**Shareable risk report contents:** verdict and confidence, reasons with evidence, Proof Chain status, rules version, timestamp, and the guidance line. It never contains the student's name, the raw message, phone numbers, or payment identifiers.

## Appendix C: Source traceability and decision log

### C.1 Traceability

| Final section | Primary source |
|---|---|
| Problem, beachhead, metrics, API sketch, scoring weights, demo | Source A, Context Pack v1.0, 29 Dec 2026 |
| Capture layer, hard floors, Proof Chain, Campaign Radar, relational DB, kill criteria | Source B, Hassle-free Idea Document, 29 Dec 2026 |
| Discover core, five screens, ownership split, partner decisions, checkpoint order | Source C, Partner Idea Document v2, 1 Jan 2027 |
| Confidence, SSRF rule, PII redaction, HMAC fingerprints, idempotent capture, source registry, evaluation leakage control | New senior-review additions, Section 1.3 |

### C.2 Decision log

| Date | Decision |
|---|---|
| 29 Dec 2026 | Tracker alone rejected as generic CRUD; merged with OfferCheck trust layer. |
| 29 Dec 2026 | Reference listing-repo model reviewed; discovery adopted and upgraded to India-first, batch-aware, provenance-stamped; fork/CLI model rejected for accounts plus dashboard. |
| 29 Dec 2026 | Three verdicts with explainable reasons; never "definitely genuine" or "definitely scam." |
| 29 Dec 2026 | Bulk capture adopted: capture first, forms last; paste full message only for suspicious offers. |
| 29 Dec 2026 | Hard safety floors adopted: a payment demand can never be cancelled by positive signals. |
| 29 Dec 2026 | MVP cut to a vertical slice; Discover pilot of 3 permitted sources; relational database over MongoDB. |
| 29 Dec 2026 | Campaign Radar named flagship; simulated reports before any real opt-in data. |
| 1 Jan 2027 | Discover confirmed as a core feature, pilot-first rollout. Dummy interface of Today, Discover, Capture, Check, Tracker approved. |
| 1 Jan 2027 | This final blueprint locks FastAPI, PostgreSQL from day one, server-rendered pages, guest-check-plus-account-to-save, confidence separate from risk, URL-only capture extraction, HMAC Radar fingerprints, and the checkpoint gates. Superseded positions are recorded in Section 1.2. |

## Appendix D: Glossary

- **Beachhead:** the first dense cohort the product serves well before expanding.
- **Capture:** getting applications into the tracker with minimum student effort.
- **Confidence:** how much evidence OfferCheck could actually examine, reported separately from risk.
- **Fingerprint:** a keyed hash of a normalised indicator, used to match patterns without storing the indicator itself.
- **Floor:** a minimum verdict that arithmetic cannot go below, such as payment implying at least Needs Verification.
- **Ghost listing:** a long-lived, repeatedly reposted listing with no sign of real hiring.
- **Idempotent:** safe to retry; submitting twice has the same effect as submitting once.
- **Provenance:** where a listing came from and when it was last verified.
- **Quarantine:** separation of High Risk items from the main pipeline so they never look like progress.
- **Verified-source:** a listing taken from an official or permitted source. It describes origin, not a guarantee.
- **Wedge:** the narrow combination that makes the product different enough to win its first users.

---

**Closing.** InternshipShield does not just score one internship offer. It helps students find real openings, removes application-tracking work, detects fake-offer campaigns across students, explains the evidence, and guides verification before any payment. That combination — discovery, hassle-free capture, explainable protection, and collective warning — is what makes it useful and different from a generic tracker.

Still to prove with real students: bulk capture is faster, Discover listings stay fresh, verdicts are trusted and rarely wrong in the dangerous direction, and students return for next actions.

**Next step:** agree the Section 18 defaults and the weekly timebox, run the Checkpoint 0 interviews, then start Checkpoint 1 — check one offer, save the result, explain every reason, and show it to a real student.
