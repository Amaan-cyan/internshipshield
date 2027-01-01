# OfferCheck Design Notes

Owner: Person B (Tithi Shah)
Status: Draft for review
Rules version: offercheck-1.0

## 1. Purpose

OfferCheck helps a student understand whether an internship or job offer message looks risky before paying money or sharing documents.

OfferCheck must never say an offer is definitely genuine or definitely a scam.

It returns only one of these verdicts:

- Low Risk
- Needs Verification
- High Risk

Every verdict must include:

- confidence: low, medium, or high
- score
- raw score before floors
- floor applied, if any
- reasons with evidence
- guidance for what the student should do next
- rules version

## 2. Inputs

OfferCheck may receive:

- pasted message text
- claimed company name
- sender email, if available
- pasted link, if available
- structured fields from Capture or Tracker, if available
- process history, if available, such as application date, assessment, or interview

Missing fields must not crash the checker. Missing evidence lowers confidence and may prevent a Low Risk verdict.

## 3. Extractors

Before scoring, extract what is available:

- claimed company
- role
- stipend amount
- deadline or urgency wording
- sender email and sender domain
- links and link domains
- payment request and payment method
- pay-to-unlock wording, such as deposit to unlock tasks, earnings, withdrawal, or higher-value work
- phone or UPI identifiers only for consented fingerprinting later
- process claims such as "no interview" or "direct selection"

Extractors only find facts. They do not decide the verdict.

## 4. Checkers

Each checker looks for one signal and returns a reason if found.

Initial checker modules:

- payment checker
- pay-to-unlock-earnings checker
- personal email brand claim checker
- lookalike domain checker
- urgency checker
- guaranteed selection checker
- suspicious link checker
- unrealistic stipend checker
- secrecy checker
- weak company footprint checker
- positive evidence checker
- insufficient evidence checker

Later checkers:

- impossible timeline checker using tracker history
- confirmed campaign match checker using Campaign Radar
- domain age and DNS/MX checker, cached and asynchronous

## 5. Starting weights

Weights are a starting point. They may change only after evaluation against labelled cases.

Risk signals:

| Reason code | Weight | Meaning |
| --- | ---: | --- |
| payment_request | +40 | Asks for fee, deposit, training charge, registration charge, or similar payment |
| pay_to_unlock_earnings | +25 | Asks the student to pay or deposit money to unlock tasks, earnings, withdrawal, or higher-value work |
| lookalike_domain | +30 | Sender or link domain resembles a known brand but is not the official domain |
| personal_email_brand_claim | +25 | Claims to be a known company but writes from Gmail or another personal email provider |
| impossible_timeline | +25 | Offer arrives with no believable process history |
| guaranteed_selection | +20 | Promises selection, direct joining, or no interview |
| campaign_match | +20 | Matches a reviewed campaign pattern reported by other students |
| urgency | +15 | Pressures the student to act or pay quickly |
| suspicious_link | +15 | Link uses a shortener, mismatched domain, or suspicious download |
| unrealistic_stipend | +10 | Stipend is far above the believable range for the role |
| secrecy_request | +10 | Asks the student not to tell college, family, or placement cell |
| weak_company_footprint | +10 | No official careers page or company domain could be matched |

Positive evidence:

| Reason code | Weight | Meaning |
| --- | ---: | --- |
| verified_official_domain | -25 | Sender domain matches the company's official domain |
| role_on_official_careers_page | -20 | Role is listed on the official careers page |
| genuine_process_history | -15 | Student had assessment or interview through an official channel |

Positive evidence is capped at -35 total.

The displayed score is clamped between 0 and 100 after floors are applied.

## 6. Hard safety floors

Hard floors override arithmetic. Positive evidence can lower a score, but it can never erase a money demand.

Floor rules:

1. Any payment request means the verdict is at least Needs Verification.
2. Payment plus urgency, secrecy, guaranteed selection, personal-email brand claim, or lookalike domain means High Risk.
3. Payment required to unlock tasks, earnings, withdrawal, or higher-value work means High Risk, always.
4. Lookalike domain plus brand claim means at least Needs Verification.
5. Lookalike domain plus payment or urgency means High Risk.
6. Insufficient evidence cannot be Low Risk. It is Needs Verification with low confidence.
7. A verified official domain does not cancel a payment request.

Floor names for code and tests:

- payment_floor
- payment_plus_pressure
- pay_to_unlock_floor
- lookalike_brand_floor
- lookalike_plus_risk
- insufficient_evidence_floor

Example: seed case high-003 asks for a deposit to unlock merchant tasks and earnings. It receives payment_request and pay_to_unlock_earnings reasons, and pay_to_unlock_floor forces High Risk even if the raw score would otherwise fall in Needs Verification.

## 7. Verdict bands

After weights and floors:

- Low Risk: score 0-29, and no floor blocks Low Risk
- Needs Verification: score 30-59, or a floor requires verification
- High Risk: score 60-100, or a floor requires High Risk

Guidance:

- Low Risk: still verify sender-domain spelling and the offer letter before sharing personal documents.
- Needs Verification: follow the Proof Chain before trusting or paying anything.
- High Risk: do not pay. Verify through the official website and consider informing the placement cell.

## 8. Confidence

Confidence is separate from risk.

Confidence answers: "How much could we actually check?"
Verdict answers: "What did the evidence show?"

Confidence rules:

- High confidence: identifiable sender/domain, checkable link or company match, and enough message/process evidence.
- Medium confidence: some evidence is available, but one important check is missing.
- Low confidence: sparse message, missing sender, missing company evidence, or no checkable link/domain.

Sparse evidence must not become Low Risk just because no bad keyword was found.

## 9. Reason format

Every reason must be explainable to a student.

Reason object shape:

```json
{
  "code": "payment_request",
  "weight": 40,
  "explanation": "Asks for a Rs 1,999 registration fee."
}
```

Rules:

- Use stable reason codes.
- Explanation must mention the actual evidence found.
- Do not use vague wording like "looks fake".
- Do not accuse a company directly.
- Show risk evidence, not a final legal judgement.

## 10. Privacy and storage

- Guest checks store nothing.
- Raw suspicious messages are not stored by default.
- Saved checks require an account.
- Pasted text is scanned for Aadhaar-like, PAN-like, card-like, and bank-account-like patterns before storage.
- Sensitive spans are masked before any save.
- Logs must never contain message text, passwords, payment identifiers, or personal document numbers.
- Campaign Radar fingerprints require consent and use keyed HMAC hashes, not raw phone numbers or UPI IDs.

## 11. Quarantine and attestation

High Risk items are quarantined if saved. They are excluded from normal pipeline counts and next-action promotion until resolved.

Needs Verification items may enter the tracker with a verification-pending flag.

User-verified is an attestation, not an override. The system verdict stays visible beside "I verified this myself" with date and method.

Attestation can remove quarantine for Needs Verification. High Risk also requires Proof Chain completion.

## 12. Evaluation rules

OfferCheck changes must be tested against labelled cases.

Current seed dataset:

- 9 synthetic cases
- 3 low_risk
- 3 needs_verification
- 3 high_risk

Growth targets:

- 30 cases for early checker development
- 60 labelled cases for Checkpoint 1
- 150 labelled cases before beta claims
- at least one-third borderline cases

Important metrics:

- dangerous false negatives: confirmed fakes landing in Low Risk; target zero on labelled test set
- High Risk precision: target at least 90% before public claims
- Needs Verification recall: target at least 95% on labelled set

Synthetic cases test mechanics. They must not be reported as real-world accuracy.

## 13. First implementation order

Build in this order:

1. Reason and result data shapes
2. Payment checker
3. Pay-to-unlock-earnings checker
4. Personal email brand claim checker
5. Urgency checker
6. Guaranteed selection checker
7. Scoring and hard floors
8. Confidence calculation
9. Evaluation runner against seed cases
10. Lookalike domain checker
11. Positive evidence checker

Do not start with AI/ML. Explainable rules come first.