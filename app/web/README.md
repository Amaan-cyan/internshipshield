# app/web

Owner: Person A (Amaan) - routes, templates, static assets, design tokens.

Run locally:

```bash
pip install -r requirements-dev.txt
uvicorn app.web.main:app --reload
```

Then open http://127.0.0.1:8000 - home plus the five screens
(`/discover`, `/capture`, `/check`, `/tracker`, `/today`) as empty states.

Boundary: this package is the shared shell only. It computes no risk
verdicts (Person B, `app/checkers/`) and writes no application data
(Person B, `app/services/`). See `docs/TEAM-DIVISION.md` and
`docs/CONTRACTS.md`.
