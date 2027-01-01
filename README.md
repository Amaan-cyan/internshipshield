# InternshipShield

Find real openings. Capture in bulk. Check before you pay.

India-first internship platform for engineering students: verified-source discovery,
bulk application capture, explainable fake-offer checking (OfferCheck), tracking
with next actions, and later anonymous Campaign Radar.

**Team:** Amaan Qureshi and Tithi Shah
**Status:** pre-build concept. No code, users, or metrics exist yet. Every number in
the docs is a target or a labelled example, not a claim.

## Start here (both partners)

1. Read `docs/BLUEPRINT.md` sections 1-6.
2. Read `docs/TEAM-DIVISION.md` and choose Person A / Person B together.
3. Follow `SETUP-FOR-TWO.md` to create the shared GitHub repo and board.
4. Pick your first tasks from `docs/BOARD.md`.

## Run locally

```bash
docker compose up -d db
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

The app itself starts at Checkpoint 1. Until then this repo holds the shared
docs, contracts, board, and test skeleton so both partners work from one truth.
