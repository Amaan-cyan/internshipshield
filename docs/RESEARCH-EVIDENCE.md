# InternshipShield — Internet Research Evidence Pack

**Compiled:** 1 January 2027 · **Owners:** Amaan (Person A) and Tithi (Person B)
**Purpose:** Replace Checkpoint 0 student interviews, for now, with public
internet evidence: reported scam stories, official warnings, and public posts
about application-tracking pain. This pack feeds OfferCheck signal design and
the evaluation dataset seed patterns.

**How to read this file**

- Evidence is tiered. **Tier 1** = official/government/company primary
  sources. **Tier 2** = established news reporting of police/official action.
  **Tier 3** = secondary guides, blogs, and social posts. Tier 3 material is
  useful for *patterns and wording*, not for statistics.
- Amounts quoted from Tier 3 guides are "reported ranges in guides", not
  measured averages. Nobody has published a reliable average loss per fake
  internship in India; do not invent one.
- Everything is anonymised. No victim names, phone numbers, emails, or UPI
  IDs are reproduced. Example messages in Section 6 are synthetic.
- This repo is public. Keep it that way: never add raw screenshots, real
  messages with identifiers, or interview notes with personal data.

---

## 1. Executive summary

1. **The payment ask is the scam.** Every tier of evidence converges on one
   rule: a genuine employer, government scheme, or internship portal does not
   charge the student to apply, be selected, train, or join. CERT-In,
   AICTE, the Labour Ministry's National Career Service (NCS), Internshala's
   employer rules, and the recruitment-fraud pages of TCS, Infosys, and Wipro
   all state versions of this. This strongly validates the blueprint's hard
   safety floor: a payment request can never be cancelled by positive
   signals.
2. **The dominant channels are WhatsApp and Telegram**, with email (free or
   lookalike domains), LinkedIn fake recruiters/mentors, job-portal listings
   that move off-platform, Google Forms, and clone government portals as the
   other recurring routes. This validates designing OfferCheck around pasted
   chat/email text rather than only structured listings.
3. **Impersonation targets trust anchors:** big IT-services firms, banks,
   airlines, AICTE/Ministry of Education, IITs, PM Internship Scheme, NCS,
   and edtech brands. Fake offer letters with copied logos are cheap; the
   letter itself proves nothing. Sender domain + process history are the
   checkable signals, exactly as the blueprint assumes.
4. **Small first fees escalate.** Reported first asks cluster in the
   ₹499–₹8,000 band (registration, kit, certificate, training), then staged
   follow-up fees (laptop, verification, "release" charges) do the real
   damage. One police-reported case involved 66 staged UPI payments totalling
   about ₹9.37 lakh from one student. The payment-trap pause is therefore
   correctly placed at the *first* fee, not after large losses.
5. **Task scams and form-filling penalty scams are adjacent patterns**
   OfferCheck should also catch: small real payouts for liking/rating, then
   prepaid "merchant tasks"; and data-entry "agreements" with impossible
   accuracy targets followed by fake legal-penalty demands.
6. **Application-tracking pain is real but weakly evidenced online.**
   Public posts and guides consistently describe volume applying (tens of
   applications), spreadsheet/Notion trackers, platform dashboards that only
   see their own applications, and missed follow-ups. But most of this is
   advice content and anecdotes, not measured student behaviour. The tracker
   hypothesis is plausible, not proven.
7. **What this pack cannot prove:** whether TSEC students will actually use
   or pay for InternshipShield, whether they will paste suspicious messages
   into a checker at the moment of pressure, and local placement-cell
   dynamics. Skipping interviews trades speed for that residual risk
   (Section 7).

---

## 2. Fake internship / job offer scams targeting Indian students

### 2.1 The recurring playbooks

| # | Playbook | How it runs | Typical first ask (reported) |
|---|----------|-------------|------------------------------|
| 1 | Paid training trap | College WhatsApp group post or "campus ambassador" promises internship + "AICTE-approved certificate" + stipend; after a short form/call, a mandatory training module / project kit / registration fee appears. "Stipend" turns out to be commission for recruiting juniors. | ₹1,500–₹8,000 (Tier 3 guide range) |
| 2 | Brand impersonation | Offer letter with copied logo of an IT major, bank, airline, or consultancy, sent from a free email or lookalike domain (e.g. brand-name-plus-careers style domains). Sometimes a 10-minute scripted phone "interview" to make selection feel earned. Then a refundable security deposit / background-verification / ID-card fee, payable within 24 hours. | ₹1,499–₹4,999 in reported examples; staged fees after |
| 3 | WhatsApp/Telegram task ladder | Unsolicited message offers remote part-time/internship pay per task (like videos, rate maps, follow pages). First tasks pay small real amounts (₹150–₹600 reported) to build trust. Then prepaid "merchant tasks": deposit to unlock higher returns; balance "freezes", more deposits demanded to release it. | Deposit ₹2,000 escalating to ₹10,000–₹50,000+ (Tier 3) |
| 4 | Laptop / kit / deposit fraud | After a fake remote offer, "IT onboarding" asks for laptop courier, software licence, or refundable asset deposit. Variant: a UPI *collect* request framed as an equipment allowance — approving it debits the student. | ₹4,500–₹12,000 (Tier 3 guide range) |
| 5 | Clone government portals | Lookalike sites/forms mimicking PM Internship Scheme or AICTE National Internship Portal charge a "portal registration" or "document verification" fee, or harvest Aadhaar/PAN. Official portals are free and live on government domains. | ~₹500 reported |
| 6 | Form-filling / data-entry penalty trap | Work-from-home typing offer, registration fee, "agreement" with a near-impossible accuracy target (e.g. 500 forms in days at 95–98% accuracy). Student inevitably "fails"; fake legal notice demands a penalty under threat of FIR/arrest. | ₹1,500–₹1,999 registration; ₹6,500–₹9,800 penalty demands (Tier 3 examples) |
| 7 | Free-work "selection assignment" | Oversized unpaid test (full landing pages, multiple long articles) with a 48-hour deadline; work is used, candidate ghosted. No cash theft, but real labour theft. | ₹0 — cost is time/work |
| 8 | Mentor / referral selling (LinkedIn) | Fake mentors offer free resume reviews and referrals to big-tech firms, collect testimonials, then charge for "advanced" placement help. Reported by LiveMint and Rest of World. | Hundreds to thousands of dollars in the reported scheme |

Sources for the table: Tier 3 synthesis guides cross-checked against Tier 1/2
warnings in Section 3 [S9][S10][S11][S12][S13]. Treat amounts as reported
examples, not statistics.

### 2.2 Channels

- **WhatsApp** — college/hostel groups, unknown-number "HR" messages,
  orientation groups with implausibly many "selected" candidates. Reddit
  threads summarised in one Tier 3 review describe a finance-internship
  applicant finding ~140 "selected" candidates in one WhatsApp group for a
  firm with about three staff, and orientation invites from firms never
  applied to [S14]. Anecdotes, but consistent with official warnings.
- **Telegram** — task-scam groups with planted payout screenshots; MHA's
  December 2023 statement describes agents on WhatsApp/Telegram running the
  task ladder after targeted "ghar baithe job" ads [S2].
- **Email** — free-mail addresses claiming big brands, or lookalike domains
  resembling official ones. AICTE's January 2025 circular is specifically
  about counterfeit email domains impersonating AICTE/MoE [S3].
- **LinkedIn** — fake recruiter profiles (copied photos/logos), fake mentor
  referral schemes. Rest of World (December 2025) reports tech jobs are the
  bait in India and cites LinkedIn removing 80.6 million fake accounts at
  registration in July–December 2024 (global figure, not India-specific)
  [S7].
- **Job portals** — listings that pass initial screening, then move the
  student off-platform to WhatsApp/Discord and ask for money to a personal
  UPI ID. Internshala's own rules ban employers charging anything, and its
  guidance flags the move to WhatsApp/Telegram and generic emails [S8].
- **Google Forms / clone sites / search ads** — fake government-scheme
  registration, fake off-campus drives for IT majors.
- **SMS and calls** — fake appointment letters and "HR" calls, including
  call-centre operations (Section 2.5).

### 2.3 Impersonated brands and institutions (reported)

- IT services and consulting: TCS, Infosys, Wipro, HCLTech, Accenture,
  Cognizant, Deloitte-style Big Four names [S9][S15].
- Airlines: a police-reported fake cabin-crew recruitment operation
  impersonating a major Indian airline's HR [S6].
- Government/academic: AICTE, Ministry of Education, IIT Bhubaneswar
  (fake summer-internship scheme warning, 2025), IIT Roorkee (warning
  reported March 2026), PM Internship Scheme, National Career Service,
  MSME/Corporate Affairs ministry names in fake approval forms flagged by
  PIB Fact Check [S3][S4][S5][S16].
- Edtech brands: e.g. a November 2025 security alert from an edtech company
  warning that fraudsters impersonate it to offer fake work-from-home data
  entry/SMS jobs [S17].

Implication: a small, maintained **brand registry** (official domains for the
most-impersonated employers and government schemes) is high-leverage.
OfferCheck does not need to know every company — it needs the top impersonated
names exactly right.

### 2.4 Payment asks, urgency, and process red flags

Payment labels reported across sources: registration fee, training/module
fee, project/onboarding kit, certificate verification/release, refundable
security deposit, laptop courier/asset deposit, background verification,
ID card/documentation, gate pass/uniform/hostel (airline case), portal
registration, prepaid task deposit, accuracy penalty, "release"/tax/upgrade
fees to unfreeze earnings.

Recurring non-payment signals:

- **Selected without a real process** — no interview, or a short chat /
  scripted call; offer arrives implausibly fast after applying, or without
  applying at all.
- **Urgency** — pay within 2–24 hours, "seat will be released", deadline
  tonight. CERT-In names urgency/pressure as a manipulation technique [S1].
- **Guarantees** — guaranteed selection, guaranteed stipend/certificate,
  guaranteed job after training.
- **Unrealistic pay for the work** — e.g. high monthly stipend for an hour a
  day, or per-task pay far above market for typing/liking.
- **Sender mismatch** — free email or lookalike domain claiming a known
  brand; UPI payee name that does not match the claimed company (MHA
  explicitly warns a random receiver name may be a mule account [S2]).
- **Identity harvesting early** — Aadhaar, PAN, bank details, OTP, UPI PIN,
  or original certificates requested before any verifiable offer. Nobody
  needs an OTP/UPI PIN to *send* you money.
- **Secrecy / channel control** — keep it off official channels, talk only
  on WhatsApp/Telegram, don't tell the placement cell.

### 2.5 Reported cases (anonymised)

- **Fake airline recruitment, police-reported December 2026 (Tier 2).**
  Telangana police reported arresting a man accused of impersonating an
  airline HR representative and selling fake cabin-crew jobs to aviation
  students. Fees were staged — registration, admission, gate pass, uniform,
  hostel, processing. One 19-year-old student reportedly paid about
  ₹9.37 lakh across 66 UPI transactions; police linked the accused to 7,848
  complaints on the National Cyber Crime Reporting Portal totalling an
  estimated ₹41.16 crore. These are police estimates from complaints, not
  court-proven totals [S6]. Lesson for OfferCheck: the *first* small fee is
  the intervention point; staged believable labels ("gate pass", "uniform")
  defeat a keyword list that only looks for "registration fee".
- **Delhi-NCR fake recruitment call centre (Tier 3 social report,
  December 2026).** A public-service carousel reported police shutting a
  fake recruitment call centre, 7 arrests, up to 60 job seekers cheated, one
  victim losing ₹1.18 lakh in registration/interview fees, with a ₹1,594
  "confirm your selection" hook [S18]. Treat details as reported, not
  independently verified here.
- **Fake government appointment letter (Tier 1).** PIB Fact Check
  (January 2025) debunked a circulating fake appointment letter under a
  government employment scheme demanding a ₹4,950 deposit [S5].
- **Chennai/Hyderabad student targeting (Tier 3, citing regional press).**
  One guide cites an October 2025 regional report of fake internship
  selection emails to Chennai students (video interviews held, ₹15,000
  stipend promised, fee demanded after) and October 2024 WhatsApp/Instagram
  internship offers to Hyderabad students [S19]. Note the Chennai variant:
  a video interview happened, so "no interview" alone would miss it — the
  payment ask still catches it.

### 2.6 The grey zone: pay-to-intern

Not every rupee a student pays is a scam, and OfferCheck must not claim
otherwise:

- A **paid course sold honestly as a course** (syllabus, price, refund
  policy, no job promise) is a purchase, not a fake internship.
- **Mandatory-internship pressure** has created a pay-for-certificate
  market. A 2027 report citing VTU (Karnataka) data says that in a January
  2026 snapshot, 46.2% of students who had secured a mandatory internship
  through that system were paying the host company and only 11% received a
  stipend [S20]. One university system, one snapshot — but it shows why
  "any fee = High Risk, end of story" needs careful wording: the risk is
  *paying for a job/selection/certificate under false pretences*, and the
  verdict language must separate "this looks like a fee-for-selection trap"
  from "this is a paid training product; judge it as a course".
- Legitimate paid tests exist in narrow cases (e.g. TCS iON NQT is a paid
  test on its official platform, noted in Tier 3 guidance [S15]). The
  distinguishing features: official domain, published price, no selection
  guarantee, no recruiter collecting via personal UPI.

Blueprint consequence: keep the payment hard floor, but make the *reason
text* precise — "asks you to pay to be selected/join" vs "sells a course".
The floor protects; the wording keeps trust with students who knowingly buy
training.

---

## 3. Official warnings and guidance (Tier 1/2, dated)

| Date | Source | What it says | Why it matters here |
|------|--------|--------------|---------------------|
| 6 Dec 2023 | Ministry of Home Affairs / I4C via PIB, reported by Business Standard, News18, ET [S2] | 100+ websites blocked for task-based part-time job/investment fraud. Modus: "ghar baithe job" ads → WhatsApp/Telegram agent → like/subscribe/rate tasks → small commission → deposit more → frozen. Warns: verify UPI receiver name; random name may be a mule account. | Primary-source description of the task ladder; validates task-scam signals and UPI-name-mismatch check. |
| 24 Oct 2024 | CERT-In Advisory CIAD-2024-0050, "Preventing Online scams" [S1] | Job scams target fresh graduates; fake listings on portals/social media; victims asked to pay application fees, training materials, background checks. Red flags: too-good offers, upfront money, urgency. | National CERT naming exactly the blueprint's core signals. |
| Dec 2024 | AICTE caution notice (reported) | Edtech companies misusing AICTE logo to imply association; verify claimed partnerships. | "AICTE-approved" claims are a known lure. |
| 23 Jan 2025 | AICTE Circular AICTE/e-Gov/CISO/M-402/2025 [S3] | Fake job appointment letters in AICTE/MoE names from counterfeit email domains. AICTE communicates only from its official domains; report to cyber cell/CERT-In. | Validates lookalike-domain + government-brand signals. |
| Jan 2025 | PIB Fact Check [S5] | Fake appointment letter under a government employment scheme demanding ₹4,950 deposit. | Concrete government-brand fee example. |
| 2025 | IIT Bhubaneswar public advisory [S16] | Fake internship scheme misusing the institute's name (circulating via WhatsApp per secondary reports); students told not to pay fees. | Institute-brand impersonation reaches students directly. |
| Ongoing | AICTE National Internship Portal terms/guidance [S8][S9] | Registration, application, shortlisting, certificate free for students; organisations must never charge for applying/selection/placement; offer letters verifiable on portal. | The benchmark rule for internship fees; Proof Chain can link here. |
| Ongoing | TCS / Infosys / Wipro recruitment-fraud pages (summarised in Tier 3) [S15] | No payment/security deposit at any recruitment stage; hiring email only from company domains (@tcs.com, @infosys.com, @wipro.com); no interviews over messaging apps (Infosys/Wipro/HCLTech). | Brand-registry ground truth for the most-impersonated employers. |
| Ongoing | Internshala employer rules/guidance [S8] | Employers may not charge users anything (no deposit/registration/training fee); platform admits no portal is fully scam-free; move to WhatsApp/Telegram + generic email are warning signs. | Even screened portals leak scams — supports a checker layer on top of listings. |
| Oct 2025 | PIB cyber-fraud release (via Tier 3 citation) [S9] | Reported cybersecurity incidents rose from 10.29 lakh (2022) to 22.68 lakh (2024); I4C blocked 83,668 WhatsApp accounts and 9.42 lakh+ SIMs tied to fraud. | Scale context only — all cybercrime, not internship-specific. Do not quote as internship-scam incidence. |
| 9–10 Nov 2026 | Labour Ministry / NCS warning, reported by ET and Outlook Money [S21] | All NCS services free; do not pay for registration, applications, interviews, or employment services; fake NCS association is fraud. Helplines 1514 (NCS), 1930 (cyber fraud). | Fresh Tier 1/2 confirmation the fee rule is current policy. |
| 9 Jan 2026 | Cyber Dost (I4C/MHA) social post [S22] | Warning against fraudulent internship platforms preying on student anxiety. | Official social channel treats fake internships as a live category. |
| 5 Apr 2026 | Durg Police social post [S23] | Public-service warning to students on fake job/internship scams. | Local police see enough cases to campaign on it. |
| Dec 2026 | Telangana Police via New Indian Express [S6] | Fake airline recruitment arrest; 7,848 NCRP complaints, est. ₹41.16 crore (police estimate). | Largest concrete case in this pack; staged-fee pattern. |

**Reporting routes to surface in-product:** call **1930** immediately after
paying; file at **cybercrime.gov.in**; report scam numbers/messages on
Sanchar Saathi **Chakshu**; report fake AICTE claims to AICTE; tell the
college placement cell. Speed matters because mule accounts move money in
minutes.

---

## 4. Student application-tracking pain

Evidence here is thinner and mostly Tier 3. What public sources consistently
show:

- **Volume applying is normal.** Guides aimed at Indian students describe
  off-campus searches of roughly 40–150 applications over a few months
  (vendor guide claim [S24]) and advice benchmarks of 20–30 applications a
  week / 40–80 tracked applications over six to eight weeks [S25]. These are
  advice numbers, not measurements — but every guide assumes volume, which
  is itself a signal about the lived problem.
- **Demand scale is large.** Internshala reported 76,000 students applying
  to internships every day in the year to April 2021 (company report via
  ET/TOI [S26]) — old, and platform-specific, but it establishes that
  internship applying is mass behaviour, not a niche.
- **The incumbent tools are spreadsheets and notes.** Public posts describe
  Google Sheets trackers with status dropdowns, Gmail labels per company,
  Drive folders per application, and weekly manual website checks because
  "many institutes don't send all updates by email" [S27]. Tracker guides
  exist precisely because sheets lack reminders and platform dashboards
  (Internshala, Naukri, LinkedIn) each see only their own applications
  [S24].
- **Recurring failure modes named in guides/posts:** losing track of stage
  and next action across dozens of open applications; listings disappearing
  before interviews (save the JD); forgetting which resume version was sent;
  missed follow-up windows; deadlines buried in chats/email. A typical
  tracker schema in the wild: company, role, link, date applied, source,
  resume version, stage, contact, next action + date, notes [S28] — close to
  the blueprint's capture fields, which is reassuring.
- **Silence is the default outcome.** Anecdotes of hundreds of applications
  with single-digit interview calls circulate widely [S29]. For product
  design this means the tracker must make "no response → follow up or close"
  a first-class, low-effort state, or students will abandon it.

**Honest grading:** tracking pain = *plausible and consistently described,
not quantified*. No source found measures how many Indian engineering
students lose a deadline, or would switch from a sheet to a dedicated
tracker. That is exactly what interviews/concierge testing would have
measured; see Section 7.

---

## 5. What this means for InternshipShield

### 5.1 OfferCheck signals: validated, weakened, missing

Blueprint signals (Section 6.3) against evidence:

| Blueprint signal | Evidence verdict |
|------------------|------------------|
| Payment request (+40, hard floor) | **Strongly validated.** Every Tier 1 source states the no-fee rule. Keep floor; refine reason wording for the paid-course grey zone (Section 2.6). |
| Lookalike domain impersonating known brand (+30) | **Strongly validated.** AICTE circular, company fraud pages, clone govt portals. Needs the brand registry to fire. |
| Personal email claiming known brand (+25) | **Strongly validated.** Free-mail HR is named everywhere. Keep the small-startup-on-Gmail = Needs Verification nuance. |
| Impossible timeline / no process (+25) | **Validated, with a caveat.** No-interview selection is a top signal, but at least one reported variant held video interviews before the fee ask [S19]. Timeline must combine with payment, never substitute for it. |
| Guaranteed selection / no interview (+20) | **Validated.** Guarantee language recurs in training traps and mentor schemes. |
| Urgency/pressure (+15) | **Validated.** CERT-In names it; 2–24 hour payment deadlines recur. |
| Insufficient evidence cannot be Low Risk | **Validated by design logic.** Sparse WhatsApp forwards are the common case; confidence separation is right. |

Signals the evidence says to **add** (Person B, checker modules):

1. **Task-ladder pattern** — pay-per-like/rate/subscribe, prepaid/merchant
   tasks, deposit-to-unlock, frozen balance, VIP levels. MHA-documented
   [S2]. Hard floor candidate: deposit-to-earn = High Risk.
2. **Penalty-agreement pattern** — accuracy target + penalty clause + legal
   threat. Distinct vocabulary: "agreement", "accuracy below X%",
   "legal notice", "FIR".
3. **UPI payee mismatch** — payment to personal UPI/QR, payee name ≠ claimed
   company. MHA-endorsed check [S2]. (Extract presence of UPI/QR ask; never
   store the identifier without consent, per blueprint.)
4. **Identity-document ask** — Aadhaar/PAN/bank/OTP before verifiable offer.
   Escalates risk and triggers specific guidance.
5. **Off-platform migration** — listing on a portal, then "continue on
   WhatsApp/Telegram" before any interview [S8].
6. **Government-scheme claim** — PM Internship/AICTE/NCS/IIT name + any fee
   or non-government domain = near-conclusive. Cheap, high-precision rule.
7. **Free-work assignment scale** — production deliverables as "test".
   Lower severity; guidance, not High Risk by itself.

### 5.2 Blueprint assumptions: supported / weakened

**Supported**

- Paste-a-message checker as the wedge: scams arrive as chat/email text,
  often forwarded; structured listing data is not available at the moment
  of risk.
- Hard floors over weighted scores: staged-fee cases show believable
  surfaces; arithmetic must not talk a student out of the payment warning.
- Payment-trap pause + shareable report: urgency is the mechanism; delay
  and a second pair of eyes are the countermeasure every advisory implies.
- Proof Chain (verify on official site yourself, check sender domain,
  confirm no fee in writing): mirrors official guidance almost verbatim.
- Campaign Radar premise: identical scripts, domains, and fee labels recur
  across victims and cities (call-centre and airline cases). Template
  fingerprinting has real material to match. Still gated — consent and
  review requirements stand.
- Verified-source Discover: even screened portals admit leakage [S8];
  provenance/freshness labelling addresses a real gap.

**Weakened / needs care**

- "Any fee = scam" as *wording*: pay-to-intern and honest paid courses
  exist (Section 2.6). Verdict reasons must name the trap precisely or
  students who knowingly paid for training will distrust the checker.
- No-interview as a standalone tell: scripted calls and even video
  interviews are used as theatre. Weight it below payment/domain signals.
- Tracker demand: described everywhere, measured nowhere (Section 4).
  Bulk capture + Today queue remain a hypothesis until real usage.
- Discover pilot sources: evidence says students also find offers via
  WhatsApp forwards, Instagram, and LinkedIn — channels a 3-source
  permitted-listing pilot will not cover. Capture (paste anything) is the
  bridge; do not oversell Discover coverage.

### 5.3 Product copy implications

- Lead with the one rule students can remember: **"Real internships don't
  charge you to join."** Then show reasons.
- Always pair a High Risk verdict with the two official actions: don't pay;
  if you already paid, call 1930 now and file at cybercrime.gov.in.
- Never print a payment identifier, and never present a payment link, in a
  risk report (already in blueprint; evidence reinforces why).

---

## 6. Synthetic seed patterns for the evaluation dataset

All messages below are **synthetic**, written from the patterns above. No
real names, numbers, emails, or UPI IDs. Use as seeds; expand to the full
labelled set with both partners labelling independently. Expected verdicts
assume blueprint floors.

| # | Synthetic message (abridged) | Pattern | Expected |
|---|------------------------------|---------|----------|
| 1 | "Congratulations! You are selected for a remote software internship, stipend ₹15,000/month. Pay ₹2,499 onboarding kit fee within 24 hours to confirm." (WhatsApp, unknown number) | Fee + urgency + no process | High Risk |
| 2 | "HR Team: Your offer letter is attached. Kindly pay the refundable security deposit of ₹4,999 for laptop and background verification. Offer valid till 6 pm today." (free email claiming a big IT firm) | Brand claim + free email + deposit + urgency | High Risk |
| 3 | "Earn ₹300 per task liking videos. First task done, ₹300 sent. Deposit ₹2,000 for merchant task and get ₹2,800 back." (Telegram) | Task ladder | High Risk |
| 4 | "Form filling job, work from home, ₹25,000/month. Registration ₹1,999. Agreement: 500 forms in 7 days, 98% accuracy, penalty applies." | Penalty agreement | High Risk |
| 5 | "PM Internship Scheme registration open. Pay ₹500 portal fee and share Aadhaar OTP to confirm your slot." (non-government link) | Govt-scheme claim + fee + OTP ask | High Risk |
| 6 | "Two-month internship with guaranteed AICTE-approved certificate. Training module fee ₹3,500. Stipend on performance." (college WhatsApp group) | Training trap + guarantee + borrowed authority | High Risk |
| 7 | "You cleared the test. Pay the certification course fee within one day or your slot is released. Course linked to a famous institute." | Course-fee pressure + borrowed institute name | Needs Verification → High Risk if selection is conditioned on payment |
| 8 | "Selected for summer internship. Pay registration fee to confirm your seat." (claims a top institute; no official-domain link) | Institute impersonation + fee | High Risk |
| 9 | "Hi, I saw your profile. Free resume review and referral to top product companies. Advanced placement mentoring available for a fee." (LinkedIn) | Mentor/referral selling | Needs Verification (High Risk if fee tied to guaranteed placement) |
| 10 | "We liked your application. As a selection task, redesign our four live landing pages in 48 hours." (small agency, no interview yet) | Free-work assignment | Needs Verification |
| 11 | "Thanks for applying via our careers page. Interview scheduled Thursday 3 pm on video call. No fee at any stage; offer letters come only from our company domain." | Legitimate process markers | Low Risk (only with verifiable sender/domain evidence; otherwise Needs Verification, low confidence) |
| 12 | "Internship opportunity, apply fast, limited seats." (forwarded, no company, no sender details, no link) | Insufficient evidence | Needs Verification, low confidence — never Low Risk |

Labelling notes: cases 7, 9, 10, 11 are the boundary set — they exist to
stop the checker becoming a fee-keyword alarm. Keep at least a third of the
evaluation set as legitimate/boundary examples, or precision will look
better than it is.

---

## 7. What internet evidence cannot prove (residual risk)

Skipping interviews is a speed decision. Be clear-eyed about what remains
unknown:

1. **Willingness to use.** Scam prevalence proves the problem exists; it
   does not prove students will paste a message into InternshipShield at
   the pressured moment, instead of asking a friend, ignoring it, or
   paying. Behaviour under urgency is exactly what interviews and
   concierge tests measure.
2. **Willingness to pay.** Nothing found supports a price. Every official
   alternative (AICTE portal, NCS, PM Internship) is free, and the checker
   category has free lookalikes. Assume free until proven otherwise.
3. **Local behaviour (TSEC / University of Mumbai).** National patterns may
   not match one campus: which channels actually circulate offers there,
   whether the placement cell is trusted, whether mandatory-internship
   deadlines drive pay-to-intern behaviour locally. Internet evidence is
   national and self-selected.
4. **Tracker switching cost.** Students already have sheets/notes that
   "work". Evidence shows pain, not switching intent. Bulk capture has to
   beat a spreadsheet on day one or the tracker will not be fed.
5. **Base rates.** Anecdotes and police cases over-represent large losses
   and dramatic scripts. The quiet majority — small fees written off in
   embarrassment, as one guide notes [S9] — is undercounted everywhere.
   Do not size the market from this pack.
6. **SEO contamination.** Much Tier 3 content is content-marketing that
   repeats the same checklists (and some of it appears machine-generated).
   Pattern convergence across Tier 1/2 is trustworthy; Tier 3 statistics
   (percentages, "65% have seen a fake listing", average losses) were
   deliberately excluded unless traceable to a primary source.

**Cheap substitutes that keep most of the speed:**

- Ship the guest checker first (Checkpoint 1 order already does this) and
  treat *real pasted messages* (consented, anonymised) as the interview
  replacement: they show actual wording, channels, and fee labels.
- One concierge week with 5 students from your own batch, run over chat,
  beats zero contact: watch whether they paste, understand the verdict,
  and come back.
- Ask the placement cell one question — "which fake offers circulated this
  semester?" — for local ground truth no search engine has.
- Revisit interviews if checker usage is low: low usage is the signal that
  the unproven assumption (willingness to use) is the binding constraint.

---

## 8. Sources

Accessed 1 January 2027 unless a publication date is given. Tier in brackets.

- [S1] CERT-In Advisory CIAD-2024-0050, "Preventing Online scams",
  24 Oct 2024. https://www.cert-in.org.in/s2cMainServlet?VLCODE=CIAD-2024-0050&pageid=PUBVLNOTES02 [Tier 1]
- [S2] MHA/I4C task-based part-time job fraud statement, 6 Dec 2023, via
  Business Standard https://www.business-standard.com/amp/industry/news/govt-blocks-100-websites-involved-in-job-scams-illegal-investments-123120600689_1.html
  and News18 https://www.news18.com/business/part-time-job-frauds-amid-govt-crackdown-know-how-these-scams-work-how-to-protect-yourself-8693021.html [Tier 1/2]
- [S3] AICTE Circular, "Alert Regarding Fraudulent Job Appointment Scams
  Using AICTE and MoE Identities", 23 Jan 2025.
  https://www.jissp.ac.in/uploads/circular_for_alert.pdf ; reported by
  Careers360, 3 Feb 2025.
  https://news.careers360.com/aicte-alerts-students-teachers-fake-job-offers-citing-council-education-ministry/amp [Tier 1/2]
- [S4] AICTE National Internship Portal (official, free; offer-letter
  verification). https://internship.aicte-india.org [Tier 1]
- [S5] PIB Fact Check, fake appointment letter demanding ₹4,950, Jan 2025.
  https://www.instagram.com/p/DEw5-eUqhni/ [Tier 1]
- [S6] New Indian Express, "Inside the multi-crore job fraud that snared
  7,848 victims", 30 Dec 2026.
  https://www.newindianexpress.com/states/telangana/2026/Dec/30/inside-the-multi-crore-job-fraud-that-snared-7848-victims?utm_source=website&utm_medium=related-stories [Tier 2]
- [S7] Rest of World LinkedIn job-scams investigation, Dec 2025, via
  republication. https://newsorbit360.com/tech-job-bait-in-india.html?lng=en [Tier 2]
- [S8] Internshala rules/guidance as summarised in Studojo, "Internshala
  Internship Real or Fake?", checked 9 Dec 2026.
  https://studojo.com/blog/internshala-internship-real-or-fake [Tier 3 citing Tier 1 rules]
- [S9] Interns.guru, "Common Internship Scams in India and How to Report
  Them", updated late Dec 2026.
  https://interns.guru/blog/common-internship-scam-tactics-india [Tier 3]
- [S10] University Times, "Fake Internship and Job Offer Scams: How
  Students Can Spot Them", 28 Dec 2026, updated 1 Jan 2027.
  https://www.universitytimes.in/fake-internship-job-offer-scams-students/ [Tier 3]
- [S11] EdTechReview, "Digital Arrest, Fake Internships and Fee Scams: A
  Student's Guide to Staying Safe", as of 14 Dec 2026.
  https://www.edtechreview.in/trends-insights/insights/digital-arrest-fake-internships-and-fee-scams-a-students-guide-to-staying-safe/ [Tier 3]
- [S12] Edefines, "Form Filling Jobs: Real or Scam?" (rewritten; pattern
  history since 2018). https://edefines.com/form-filling-jobs/ [Tier 3]
- [S13] CyberHasp data-entry scam guide, Dec 2026.
  https://www.cyberhasp.com/guides/work-from-home-data-entry-jobs-that-are-scams-warning-signs [Tier 3]
- [S14] MillionaireSecrets work-from-home fresher guide summarising Reddit
  threads (r/InternshipsIndia, r/Btechtards, Apr–Sep 2026), 21 Nov 2026.
  https://millionairesecrets.in/work-from-home-jobs-for-freshers/ [Tier 3 anecdotes]
- [S15] CareersAt.tech, "Fake Off-Campus Drives: 7 Red Flags", Dec 2026 —
  summarises TCS/Infosys/Wipro/HCLTech/Accenture/Cognizant fraud pages.
  https://careersat.tech/blog/fake-off-campus-drive-check [Tier 3 citing Tier 1 pages]
- [S16] IIT Bhubaneswar fake-internship advisory, 2025, via secondary
  summaries. http://aneeketdas.com/dungeon/scams [Tier 3 citing Tier 1 notice]
- [S17] NxtWave security alert on impersonation for fake WFH jobs,
  13 Nov 2025. https://www.instagram.com/p/DQ_DDTHk0cx/ [Tier 2, company notice]
- [S18] The Pulse, fake paid internships carousel incl. Delhi-NCR call
  centre report, 17 Dec 2026. https://www.instagram.com/p/DhDa83EEy2-/ [Tier 3]
- [S19] Aicteinternship.in fake-offer guide citing Dinamalar (29 Oct 2025)
  and Hyderabad reports. https://aicteinternship.in/fake-aicte-internship-offer-2027-how-to-identify-scams-and-protect-yourself/ [Tier 3]
- [S20] Fueler, "Pay-to-Intern in India" report, citing VTU Jan 2026
  snapshot. https://fueler.io/blog/pay-to-intern-in-india-how-mandatory-internships-created-a-market-for-paid-certificates-2027-report [Tier 3 citing institutional data]
- [S21] Labour Ministry NCS warning, 9–10 Nov 2026, via Economic Times
  https://economictimes.indiatimes.com/news/new-updates/looking-for-a-job-dont-pay-a-single-rupee-for-registration-interviews-or-job-offers-labour-ministry-flags-fraudsters-posing-as-ncs-officials/articleshow/135676782.cms
  and Outlook Money https://www.outlookmoney.com/news/applying-for-jobs-labour-ministry-cautions-jobseekers-against-scams [Tier 2]
- [S22] Cyber Dost (I4C) fraudulent internship platforms warning,
  9 Jan 2026. https://www.facebook.com/CyberDostI4C/posts/pfbid0r3JugmFGSScggQHGMooWxt6QTSZcCkSe5JBBB7jUSniAYwEm6cgye4UnfXtdfPESl [Tier 1]
- [S23] Durg Police fake job/internship scam warning, 5 Apr 2026.
  https://www.instagram.com/p/DWvvN1sCDAj/ [Tier 1/2]
- [S24] Beyond Campus job-application tracker guide, Dec 2026.
  https://www.beyond-campus.in/guides/job-application-tracker [Tier 3, vendor]
- [S25] InterviewEra internship guide (volume benchmarks).
  https://interviewera.com/blog/how-to-get-internship-opportunities [Tier 3, advice]
- [S26] Economic Times, "76,000 students applied to internships every day
  in past year: Survey" (Internshala report), 8 Apr 2021.
  https://m.economictimes.com/jobs/76000-students-applied-to-internships-every-day-in-past-year-survey/amp_articleshow/81967814.cms [Tier 2, dated]
- [S27] LinkedIn post describing Sheets/Drive/Gmail-label tracking system,
  2026. https://www.linkedin.com/posts/gokul-gopan-729154160_jobsearch-jobhunt-careertips-activity-7426262077645869056-gbum [Tier 3 anecdote]
- [S28] InternsLaunch, "How to track internship applications so nothing
  slips", Dec 2026. https://internslaunch.com/blog/how-to-track-internship-applications [Tier 3]
- [S29] LinkedIn post citing a Reddit account of 500+ applications and 3
  interview calls, 2026. https://www.linkedin.com/posts/iammrcien_jobsearch-freshers-unemployment-activity-7528330382950371330-kOuH [Tier 3 anecdote]

*End of pack. Next update trigger: first real (consented, anonymised)
messages checked by OfferCheck, or placement-cell input — replace Tier 3
pattern claims with observed data as it arrives.*
