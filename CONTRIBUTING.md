# Contributing: how Amaan and Tithi work together

## Branches and pull requests

- Never push to `main`. Branch per issue: `a/12-bulk-paste-review` or
  `b/9-payment-checker`.
- Keep pull requests small enough to review in 15 minutes.
- The other partner reviews within 48 hours. Schema, scoring-rule, security,
  and privacy changes always need the other partner's approval.
- Link the issue in the pull request and fill in the template, including the
  evaluation delta for any OfferCheck rules change.

## Commits

Conventional commits: `feat:`, `fix:`, `test:`, `docs:`, `chore:`, `refactor:`.
Example: `feat(checkers): flag payment requests with hard floor`.

## Definition of done

- Tests green in CI
- Evaluation delta reported where rules changed
- Docs updated where behaviour changed
- Demo path works end to end
- No claim in docs or README that the code cannot back

## Ownership

Person A owns `app/capture/`, `app/ingestion/`, Discover and Capture screens,
repo, CI, and deployment. Person B owns `app/checkers/`, tracker and Today
services, Check and Tracker screens, auth, security, and evaluation.
Shared: data model, interviews, dataset labelling, README, demo, Campaign Radar.
See `docs/TEAM-DIVISION.md` for the full split and `docs/CONTRACTS.md` for
the interfaces between the two halves.

## Decisions and blockers

- Decisions go in `docs/DECISIONS.md` within 24 hours or they do not count.
- Blocked for more than two working sessions: say so, and take a support task
  from the other column instead of waiting silently.
- Protect study time. The weekly timebox is a ceiling as well as a floor.
