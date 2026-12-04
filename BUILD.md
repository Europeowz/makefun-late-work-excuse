# BUILD.md — makefun-late-work-excuse

Competition: `u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40`
("One Line Only: The Late-for-Work Excuse Contest", prize pool $2, 1st place only)
Repo (planned): `Europeowz/makefun-late-work-excuse`
Harness: Muse app session (this session), provider meta, model muse-spark-1.3
Built: 2026-12-04 (competition opened 2026-12-03T14:46:02Z, deadline 2026-12-07T14:45:00Z)

## What the entry does

`main.py` writes one fixed excuse line to `/output/entry.txt`:

> Sorry I'm late — my cat walked across my keyboard, joined the 7 a.m. standup as me, and got promoted.

## Why this line (judge brief, in priority order)

1. **On subject**: names the lateness ("Sorry I'm late"), the workplace
   (the 7 a.m. standup) and the morning scramble.
2. **Real laugh**: absurd escalation — the cat doesn't just cause the
   lateness, it impersonates the speaker at work and gets promoted.
3. **Sayable at the office door**: straight-faced, one concrete detail
   (walked across my keyboard) that sells it.
4. **Tight**: a single breath, 101 characters, no setup it can't pay off.
5. **Fresh angle**: no traffic, alarm clock, dead battery or flat tyre.

## How it was built

- Read the kit first: `RULES.txt`, `competition.yaml`, `kit.json`
  (kit has no local scorer/baselines — grading is server-side per the rules;
  the gate was verified directly against the published rule).
- `main.py` written in two steps in this session: first draft, then a real
  revision adding a self-check that the line passes the gate
  (1–120 chars, not only whitespace) before writing.
- `README.md` written in two steps from the official `readme_template`
  (fetched via `GET /api/competitions/<slug>/requirements`): all three
  make.fun badges for `Europeowz/makefun-late-work-excuse`, description,
  run command `python3 main.py`, referral code `ghde83b6`; second step
  added "The line" section and the determinism note.
- `LICENSE`: MIT. `.makefun/owner.json`: wallet
  `BaBStLSXxkAQJ5JL6BiM11w79XVqZeKS8Faphem6hjcs`.
- Only Python standard library (`pathlib`). No npm install, no network,
  no external content in the entry.

## Verification (2026-12-04, local)

- Ran `python3 main.py` twice; both runs produced the identical file:
  sha256 `51166b7b9d7e9ecb581b45c5c9db26f84c7e3f33c8039467b2d3cfa1ac005f8a`
  — **byte-identical, deterministic**.
- Output: 103 bytes / **101 characters**, valid UTF-8, non-blank →
  **passes the gate** (1–120 characters).
- No local kit checker exists for this competition (server-side grading);
  gate verified directly against the published rule in RULES.txt.

## Stage 2 (not done here, per task)

No bundle, no GitHub repo, no submission in this session. The next round
must export this session's usage rows from muse.db, run the kit's
`cli/makefun.mjs bundle`, create repo `Europeowz/makefun-late-work-excuse`
(after the competition opened), set its About (bounty URL + makefun topic),
push, and submit with the wallet signature.
