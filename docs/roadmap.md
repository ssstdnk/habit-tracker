---
status: living
updated_at: "2026-12-18"
---

# Roadmap — habit-tracker

> **A decomposition, not a promise.** The overall idea broken into incremental steps: what each
> step is, where it comes from, how big it is — or that nobody has looked at it yet — and in which
> order, and parallel lanes, we walk them. **No dates** (except shipped history), **no scores** —
> order is the prioritization. The *solution* for any step lives in its `docs/features/<slug>/`
> spec, not here.

## Destination

The owner uses a personal Telegram bot every day that reminds them of daily and N-per-week habits, asks "done?" with a re-prompt on "no", and shows their progress.

## Steps

| # | Step | Source | Size | Status |
|---|---|---|:---:|---|
| 1 | Project skeleton: the bot builds, boots, runs empty tests and migrations (`/sdd:scaffold`) | architecture-map.md §Stack | S | idea |
| 2 | Add habits and see them: `/start`, set a timezone, create a daily or N-per-week habit, list habits | idea-brief.md §2. Problem | S | idea |
| 3 | Reminder and "done?" loop: reminder at the set time, yes/no follow-up after a delay, re-prompt on "no", answers recorded | idea-brief.md §2. Problem | M | idea |
| 4 | Plain-text progress summary in the chat (e.g. "this week: sport 2/3, water 6/7") | idea-brief.md §7. Recommendation | S | idea |
| 5 | Bot runs continuously on a host, not only on the owner's machine | idea-brief.md §8. Open questions | S | idea |
| 6 | Charts and trends → see [Not yet specified](#not-yet-specified) | idea-brief.md §5. Out of scope | fog | idea |
| 7 | Public launch for other Telegram users → see [Not yet specified](#not-yet-specified) | idea-brief.md §3. Users | fog | idea |

## Not yet specified

| Area | What we'd have to learn | Blocks | How it gets sharpened |
|---|---|:---:|---|
| Charts and trends | What the owner actually wants to see once weeks of real data exist, and in what form (image in chat vs Telegram Mini App) | 6 | After a few weeks of daily use with step 4, a short conversation with the owner, then `/sdd:specify` |
| Public launch | What "better than existing solutions" means (D3); privacy, data deletion, multi-timezone delivery at scale, unattended operation; whether the owner's own usage validated the idea | 7 | Owner's own usage results, then `/sdd:interview` on the public step with an independent risk critique |

## Out of scope

- Monetisation (Telegram Stars etc.): not a goal (idea-brief.md §5).
- Running more than one bot instance: the foundation is single-process by design (ADR-0002). Revisit only within the public-launch area.

## Open decisions

| # | Question | Type | Owner | Blocks |
|---|---|:---:|:---:|:---:|
| D1 | Where does the bot run continuously, and how does the owner notice when it is down? | grilling | human | 5 |
| D2 | Should step 2 model users so a public launch needs no data rewrite (multi-user from day one)? | task | agent | 2 |
| D3 | What does "better than existing habit trackers" mean for this bot? | grilling | human | 7 |

## Decisions so far

- v1 serves only the owner; public launch is a later step → [`docs/idea-brief.md` §3](idea-brief.md)
- v1 has a plain-text summary; charts come later → [`docs/idea-brief.md` §5](idea-brief.md)
- Python 3.14 + aiogram 3, long polling, uv → [`docs/adr/0001-use-python-aiogram-long-polling.md`](adr/0001-use-python-aiogram-long-polling.md)
- Layered package + in-process DB-driven scheduler → [`docs/adr/0002-use-layered-domain-app-infra-bot-modules.md`](adr/0002-use-layered-domain-app-infra-bot-modules.md)
- SQLite + SQLAlchemy 2 + Alembic, UUIDv7, UTC → [`docs/adr/0003-use-sqlite-sqlalchemy-alembic.md`](adr/0003-use-sqlite-sqlalchemy-alembic.md)

## Dependency graph

```mermaid
flowchart LR
  s1["1 · Skeleton"] -->|needs package layout, DB and test harness| s2["2 · Add habits"]
  s1 -->|needs a runnable app to deploy| s5["5 · Run on a host"]
  s2 -->|reminders are scheduled per habit| s3["3 · Reminder + done loop"]
  s3 -->|summary counts recorded answers| s4["4 · Text summary"]
  s4 -->|charts extend the summary data| s6["6 · Charts (fog)"]
  s4 -->|public step follows validated personal use| s7["7 · Public launch (fog)"]
```

## Execution path

| Wave | Steps | Zone per step (why parallel-safe) | Unlocks |
|:---:|---|---|---|
| 1 | 1 | whole repo skeleton (new) | 2, 5 |
| 2 | 2 ∥ 5 | 2: `src/habit_tracker/{domain,app,bot}/` + `migrations/` (new) · 5: deployment files at repo root + `.github/workflows/` (new) (disjoint) | 3 |
| 3 | 3 | `src/habit_tracker/{domain,app,infra,bot}/` + `migrations/` (new) | 4 |
| 4 | 4 | `src/habit_tracker/{domain,app,bot}/` (new) | 6, 7 (after recon) |

## Shipped

| Step | Shipped | Link |
|---|---|---|
