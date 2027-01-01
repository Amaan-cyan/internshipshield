# Setup for two: Amaan and Tithi

Do this together on a call. It takes about 30 minutes.

## 1. Create the shared repo (one person, 5 minutes)

1. On GitHub, create a **private** repository named `internshipshield`.
   Do not initialise it with a README, licence, or .gitignore.
2. Unzip this kit, open a terminal in the `internshipshield/` folder, and run:

   ```bash
   git init
   git add .
   git commit -m "chore: shared project kit, blueprint, and team division"
   git branch -M main
   git remote add origin <your-repo-url>
   git push -u origin main
   ```

3. In the repo: Settings -> Collaborators -> invite the other partner.
   The invited partner accepts, then clones:

   ```bash
   git clone <your-repo-url>
   cd internshipshield
   ```

## 2. Protect main (5 minutes)

Settings -> Branches -> add a rule for `main`:

- Require a pull request before merging
- Require 1 approval (the other partner)
- Require status checks to pass (the CI workflow)
- Do not allow force pushes

Nobody pushes directly to `main` after this. All work arrives by pull request.

## 3. Create the shared board (5 minutes)

In the repo: Projects -> New project -> Board. Columns:
`Backlog`, `This week`, `In progress`, `In review`, `Blocked`, `Done`.

Create labels: `person-a`, `person-b`, `shared`, `checkpoint-0`, `checkpoint-1`,
`blocked`, `decision-needed`.

Create milestones: `Checkpoint 0 - Validation`, `Checkpoint 1 - Check one offer`.
Copy the tasks from `docs/BOARD.md` into issues and assign each to its owner.

## 4. Fill in the team details (5 minutes)

- In `docs/TEAM.md`: write who is Person A and who is Person B, weekly
  timebox each, and your fixed weekly demo slot.
- In `.github/CODEOWNERS`: replace the placeholder usernames with your real
  GitHub usernames.
- Agree where you talk day to day (one chat), and that decisions made there
  get copied into `docs/DECISIONS.md` within 24 hours.

## 5. Verify both machines work (10 minutes)

Each partner, on their own machine:

```bash
docker compose up -d db
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

Both should see the smoke test pass. Then each person opens one small pull
request (for example, adding their name to `docs/TEAM.md`) and the other
reviews and merges it. That proves the whole loop before real code starts.

## Working rhythm after setup

- One issue at a time per person. Move it across the board as it progresses.
- Branch per issue: `a/<issue>-short-name` or `b/<issue>-short-name`.
- Small pull requests, reviewed within 48 hours.
- One weekly demo at the fixed slot: show your area working, however small.
- Blocked for more than two working sessions? Say so immediately and take a
  support task from the other column.
