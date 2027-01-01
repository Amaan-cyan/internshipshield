# InternshipShield — Two-Person Team Division

**Person A finds and captures. Person B protects and tracks. Both own the proof.**

Companion to the Final Product and Engineering Blueprint v3.0 · 1 January 2027

> Team: **Amaan Qureshi** and **Tithi Shah**. **Person A = Amaan Qureshi** (chosen 2027-01-01 as the more frontend-heavy side: Discover and Capture screens, bulk-paste review UI, shared UI shell and templates) · **Person B = Tithi Shah** · Weekly timebox each = ______ hours. If your strengths are the reverse of this sheet, swap the two columns entirely. Do not split a single layer between both people — that is how merge conflicts, duplicated work, and "I thought you were doing it" happen.

## The division at a glance

| | Person A — Find and Capture Lead | Person B — Protect and Track Lead |
|---|---|---|
| Owns | Discover, listing ingestion, source registry, ranking, bulk capture, Quick Add, CSV import, dedupe, listing freshness | OfferCheck, Proof Chain, payment trap, tracker stages, Today queue, reminders, stats, quarantine |
| Also owns | Repository, CI, Docker, deployment, backups, UI shell and templates | Auth, security, privacy, evaluation harness, verdict wording and accessibility |
| Demo moment | "Paste 15 links, pipeline organised" and "Top match for your batch" | "Paste a fake offer, High Risk with reasons" and "Today tells you the next step" |
| Heaviest checkpoints | 2 (Capture) and 3 (Discover) | 1 (Check) and 4 (Today and Proof Chain) |
| Folder ownership | `ingestion/`, `capture/`, Discover and Capture templates | `checkers/`, tracker and Today services, Check and Tracker templates |

The workload evens out across the roadmap: Person B carries Checkpoint 1 while Person A builds foundations, Person A carries Checkpoints 2–3 while Person B integrates the tracker, and Person B carries Checkpoint 4 while Person A hardens data quality and infrastructure. Neither person is ever idle, and neither is the bottleneck for two checkpoints in a row.

## Detailed ownership

Ownership means: you design it within the blueprint, write its tests, watch its metrics, and answer for its kill criterion. The other person reviews every pull request and can contribute, but accountability does not move.

| Area | Owner | Support | Finished output |
|---|---|---|---|
| Discover listings and filters | A | B reviews eligibility wording | Feed with provenance, freshness states, explainable Top matches |
| Source registry and ingestion adapters | A | B checks terms wording | Up to 3 permitted sources, run reports, kill switch per source |
| Ranking | A | B sanity-checks reasons | Deterministic score with top-3 plain-language reasons per card |
| Bulk capture, Quick Add, CSV, inbox | A | B owns the application service it calls | Review screen, dedupe, idempotent batches, one-tap undo |
| OfferCheck extractors and checkers | B | A collects sample messages | Verdict, confidence, reasons, hard floors, rules version |
| Proof Chain and payment trap | B | A builds shareable report layout | Checklist in tracker, pause screen, shareable risk report |
| Tracker stages and history | B | A feeds it from Capture and Discover | Stages, append-only stage events, quarantine separation |
| Today queue, reminders, stats | B | A guarantees deadline data quality | Next actions, idempotent reminders, honest stats |
| Auth and per-user isolation | B | A reviews and writes isolation tests with B | Signup, login, reset, export, delete, 404 on foreign records |
| Repo, CI, Docker, deployment, backups | A | B reviews secrets and access | One-command local run, green CI, tested restore before beta |
| UI shell, templates, design tokens | A | B owns verdict copy and accessibility checks | Five screens, empty/stale/error states, mobile-responsive |
| Evaluation dataset and metrics | B leads harness | Both label cases independently | 60 cases for Checkpoint 1, 150 before beta, delta in every rules PR |
| Interviews and concierge test | Both, 5 interviews each | Both | Pain stories and feature requests ranked by frequency |
| Campaign Radar (later) | Both | A: fingerprint matching. B: consent, privacy, moderation | Simulated first; real data only after the privacy gate |
| README, demo, screenshots | Both, by feature | Both | 60-second demo with measured or labelled example data |

## Checkpoint by checkpoint

| # | Checkpoint | Person A delivers | Person B delivers |
|---|---|---|---|
| 0 | Validation and foundations | Repo, CI, Docker, PostgreSQL, design tokens, source registry started; 5 interviews | Interview kit, evaluation dataset skeleton, checker design notes; 5 interviews |
| 1 | Check one offer + save result | Account-to-save flow, application and risk-check tables, migrations, deployment skeleton | Extractors, checker modules, floors, confidence, verdict screen, quarantine, 60-case evaluation |
| 2 | Bulk capture + tracker | Bulk paste, URL extraction, dedupe, review screen, Quick Add, CSV, undo | Tracker stages, stage events, risk badges, application service Capture calls |
| 3 | Discover pilot | Source adapters or curation flow, provenance, freshness jobs, filters, ranking | Save and Mark Applied integration, deadline feed into tracker, eligibility copy review |
| 4 | Today + Proof Chain + reminders | Email provider setup, deadline and freshness data quality, reminder job infrastructure | Today queue, silence rules, Proof Chain tracking, reminder logic, shareable risk report |
| 5 | Evaluation hardening + beta | Freshness and performance budgets, backups with tested restore, beta deployment | 150-case evaluation, published accuracy, privacy review, accessibility pass |
| 6 | Campaign Radar | Fingerprint and near-duplicate matching on simulated data | Consent flow, suppression and banding, moderation queue, privacy gate sign-off |
| 7 | Expand and polish | More permitted sources behind the freshness gate | Demo script, evaluation publication, verdict and guidance polish |

## The five contracts between you

Most two-person projects fail at the seams, not inside the parts. These contracts are agreed before Checkpoint 1 and changed only by both partners together.

1. **Capture and Discover create applications through one service.** Person B owns `create_application(user, fields, source, batch_id)`; Person A calls it from bulk capture, Quick Add, CSV, and listing Save. It is idempotent: the same batch submitted twice creates nothing new.
2. **Only OfferCheck computes risk.** Person A never calculates or edits a verdict. Capture and Discover display the risk badge that Person B's check result provides.
3. **A saved listing carries fixed fields.** Company, role, deadline, source, source URL, and listing ID. Person A guarantees these fields and their freshness; Person B's tracker and Today queue rely on them.
4. **Today reads, never writes, other modules' data.** Person B's queue reads deadlines, stages, and verification state. Completing an action calls the owning module's service.
5. **Schema changes need both signatures.** Whoever proposes a migration writes it with a rollback note; the other partner approves before merge. The same rule covers OfferCheck rules changes and anything touching privacy.

## First 14 days: concrete starting tasks

**Person A**

1. Create the repository, Docker Compose with PostgreSQL, CI running pytest, and the README skeleton with run-in-3-commands.
2. Build the UI shell: five screens as empty states, design tokens, mobile navigation.
3. Start the source registry: list candidate official sources, check terms, record permission status. No ingestion yet.
4. Run 5 Mom-Test interviews and write up pain stories within 24 hours of each.
5. Draft the `users`, `applications`, and `risk_checks` tables with Person B and write the first migration.
6. Collect 30 sample offer messages, genuine and suspicious, anonymised and with consent where needed.

**Person B**

1. Write the interview kit and the concierge-test plan; recruit the first 5 concierge students.
2. Build the evaluation dataset format and label the first 30 cases with Person A labelling independently.
3. Implement the first checker modules: payment, personal-email brand claim, urgency, guaranteed selection — each with unit tests.
4. Implement scoring, hard floors, confidence, and the verdict response exactly as specified in the blueprint.
5. Design auth: signup, login, session cookie, password hashing, and the isolation test list.
6. Write the verdict screen copy: reasons, guidance, payment-trap pause, Proof Chain steps.

**Together at the end of week 2:** compare interview findings against the build gate in the blueprint, agree the weekly timebox in writing, and demo the checker on sample offers to each other before showing any student.

## Working rules that keep the split fair

- **Review everything, merge nothing of your own alone** where it touches schema, scoring rules, security, or privacy. Small pull requests; review within 48 hours so nobody blocks.
- **One weekly demo, fixed slot.** Each person shows their area working, however small. Two consecutive weeks with no demoable progress triggers a scope cut, not longer hours.
- **Blocked rule:** if you are blocked for more than two working sessions, say so in the weekly demo or immediately in chat, and swap to a support task from the other column rather than waiting silently.
- **Decision rights:** the owner decides inside their area within the blueprint. Both decide scope changes, schema, scoring thresholds, privacy, and anything public-facing. Decisions go in the decision log within 24 hours.
- **Workload check each checkpoint:** if one person carried the last checkpoint, the other leads the next support-heavy work. The table above already alternates; do not renegotiate it mid-checkpoint.
- **Protect study time.** The timebox is a ceiling as well as a floor. Coursework and DSA time agreed in the timebox is not project overflow.

## Agreement

We accept this division, the five contracts, and the working rules. We will revisit the split only at a checkpoint boundary, with evidence, and record any change in the decision log.

Amaan Qureshi: ______________________  Date: ____________

Tithi Shah: ______________________  Date: ____________
