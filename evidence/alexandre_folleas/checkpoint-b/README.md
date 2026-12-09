# Checkpoint B — AlexAsh12

- Name: Alexandre Folleas
- GitHub: @AlexAsh12
- Team: G04 / T03 — AlexAsh12/esilv-marketpulse-g04-t03
- Evidence folder: evidence/alexandre_folleas/checkpoint-b/
- Evidence PR: #17 (added), then moved to this folder

## My contributions (TD05–TD08)

- TD07: `fe0536e`, `d0cda55` (normalize CSV price rows), `3df570c` (reusable market comparison analytics) — PR #8
- TD08: `2fa57e0` (Yahoo provider wired into `src/main.py`) — PR #9
- TD08 role: Integrator (branch `feature/yahoo-provider`, `src/main.py`, PR opened and merged)

## Pull Request authored

- PR #9 — Feature/yahoo provider — https://github.com/AlexAsh12/esilv-marketpulse-g04-t03/pull/9
  (`feature/yahoo-provider` -> `main`, merged)

## Pull Request reviewed

- None during TD05–TD08. `02_code_review.png` is not provided.
  This was reported to the instructor, who accepted it.

## Files

- 01_pull_request.png — PR #9, authored by AlexAsh12, merged into `main`
- 02_code_review.png — not provided (see above)
- 03_yahoo_market_data.png — real remote Yahoo retrieval, `python src/main.py` run on the TD08 code (commit `25c3854`), 2026-12-09
- 04_instrument_benchmark.png — AAPL + SP500, lookback 1 month, interval Daily (same run)
- yahoo_output.txt — earlier Yahoo run saved as text (2026-11-27), kept as extra evidence

## Note

Checkpoint B was captured late (2026-12-09, after TD08). The Yahoo screenshots come from
a fresh run of the merged TD08 code (`25c3854`), because current `main` now uses the
Bloomberg stage (TD10).
