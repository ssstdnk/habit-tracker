---
status: Draft
owner: "stadnyk"
updated_at: "2026-12-18"
depth: "medium"
---

# Idea brief — habit-tracker

## 1. Raw idea

> хочу зробити телеграм бот з трекером звичок з нуля

## 2. Problem

- No concrete observed problem reported yet. The owner has not used other habit trackers / habit bots (owner-reported, Q3).
- Stated ambition: take the best aspects of existing solutions and do better (owner-reported, Q3). What "better" means is not yet defined — see §8.
- Core daily scenario (owner-reported, Q5):
  - Example habits: sport 3×/week, 2 L water daily, reading 30 min daily — i.e. both daily and N-per-week schedules.
  - The bot sends a reminder; after a set time passes it asks "done?" (yes / no); on "no" it asks the owner to do it again (re-prompt).
  - Over time the owner wants charts and statistics of completion and success trend.
- Desired observable outcome (owner-reported, Q4): in 3 months the owner personally uses the bot every day. Other public users are a bonus, not the primary success criterion.

## 3. Users

- Long-term audience: public Telegram users, i.e. anyone can start the bot (owner-reported, Q2: "public bot"). Narrowed for v1 by the Q7 decision below.
- Primary user = the owner (owner-reported, Q4: success = "I use it daily myself"); public users are secondary.
- Implication (assumption): a public bot stores personal data of strangers and has to run reliably without the owner's manual help.
- **Decision (owner-accepted, Q7):** the first version serves only the owner, possibly plus a few acquaintances. Public launch is a separate, later step taken after the owner has validated the idea on themselves. Designing for multiple users from the start, so the public step needs no rewrite, is a proposal for `specify`/`design`, not yet a confirmed constraint.

## 4. Why now

- Main driver: the owner's own need. They want a working daily habit tracker for themselves now, and Telegram is the form they want it in (owner-reported, Q6). Learning/portfolio and product ambition are secondary.
- No external trigger or deadline established.
- Implication: trying an existing app or bot first is a credible cheaper alternative and stays on the table (see §7).

## 5. Out of scope

- Public launch for strangers in v1, together with what it requires: privacy policy, self-service data deletion, multi-timezone reminder delivery at scale, unattended operation. Deferred to a later step (owner-accepted, Q7).
- Charts / trend visualisation in v1. v1 has a plain-text summary in the chat; charts come in a later step, built on the completion history v1 already records (owner-accepted, Q8).
- Monetisation (Telegram Stars etc.): not a current goal (§6 ledger).
- Owner-required constraint: the product is a Telegram bot (raw idea, §1).

## 6. Risks

1. **Weakest assumption: the owner keeps using the bot daily for 3 months.** Median abandonment of lifestyle apps is ~70% within 100 days. Reported reasons include tedious entry, irritating alerts and boredom (ledger, Kidman et al. 2024; not habit-tracker-specific). The owner's own pattern is unknown because they have not used a tracker before (owner-reported, Q3). The re-prompt on "no" (§2) could feel like an irritating alert. Hypothesis, not observed. Check: the owner's own daily usage over the first weeks of v1.
2. **"Better than existing solutions" is undefined** (Q3). This doesn't block a personal v1, but it matters before a public launch.
3. **Operational ownership (assumption):** the owner hosts and runs the bot. If the bot is down, reminders are silently missed, which directly hurts risk 1. Reversibility is high: v1 is personal, with no external users or public contract.
4. **Telegram constraint (source-verified, ledger):** the bot can only message a user who started it first. That's fine for a personal bot.

Independent critique: not dispatched. With v1 limited to the owner, there is no consequential access, data or public-contract change and no hard-to-reverse commitment. It should be done before the public-launch step.

Evidence ledger:

Evidence collected by the `sdd:researcher` subagent (competitive mode, 2026-12-18). Sources are as cited by the subagent; not re-inspected by the interviewer.

| Claim / question | Class | Source | Finding / limit |
|---|---|---|---|
| Bots cannot initiate a chat; user must message first | source-verified (subagent) | https://core.telegram.org/bots (2026-12-18) | Reminders only possible after the user starts the bot |
| Send limits ~1 msg/s per chat, ~30 msg/s bulk | source-verified (subagent) | https://core.telegram.org/bots/faq (2026-12-18) | Relevant only at scale of many simultaneous reminders |
| Mini Apps: web UI inside Telegram, per-user storage, home-screen shortcut | source-verified (subagent) | https://core.telegram.org/bots/webapps (2026-12-18) | Option for richer stats views |
| Digital goods in bots must be sold for Telegram Stars | source-verified (subagent) | https://core.telegram.org/bots/payments-stars (2026-12-18) | Only matters if monetised (not a current goal) |
| ~70% median abandonment of lifestyle/mental-health apps within 100 days; reasons: hard UI, tedious entry, irritating alerts, low personalisation/accountability, accounts, unexpected costs, boredom | source-verified (subagent) | https://pmc.ncbi.nlm.nih.gov/articles/PMC11694054/ (Kidman et al. 2024) | Only 6/18 studies reported reasons; not habit-tracker-specific |
| Streak reset to zero causes shame and quitting | weak / anecdotal | dev.to article by a competing-app author | Unsourced figure; treat as hypothesis |
| Loop: forgiving "habit strength" score, flexible schedules (e.g. 3×/week), check-off from notification | source-verified (subagent) | https://github.com/iSoron/uhabits | Android-only app |
| Habitify / Habitica: friend challenges, parties, gamification | source-verified (subagent) | habitify.me; Habitica App Store page | Pricing/analytics claims partly from snippets only |
| Existing Telegram habit bots (SETUP Habit Counter, MissionMate, Adola) are narrow: 1 habit / group-only / no stats | source-verified (subagent), limited | teletype.in, Product Hunt, dev.to | No user reviews or usage numbers found |
| Gap: no verified Telegram bot combines multi-habit + flexible schedules + one-tap check-in + forgiving progress + optional accountability | assumption (derived hypothesis) | synthesis of the above | Sample of bots is small; not exhaustive |

## 7. Recommendation

**Direction (owner-accepted, Q9):** a personal Telegram habit bot, built from scratch, for the owner first.
- v1 scope: habits with daily or N-per-week schedules; reminder; "done?" yes/no follow-up after a set time; re-prompt on "no"; plain-text progress summary in the chat (owner-accepted, Q8).
- Intended observable result: the owner uses the bot every day 3 months after launch (owner-reported, Q4).
- Major tradeoff: smaller v1 (no charts, no public access) in exchange for faster daily use and validating the idea on the owner first.
- Rejected alternatives:
  - Try an existing tracker for 1–2 weeks first. Credible and cheaper, but the owner chose to proceed directly (Q9).
  - Public bot from day one. Rejected for v1 (Q7): it adds privacy, deletion and operations scope before the core loop is proven.
  - Charts in v1. Deferred (Q8): little data exists in the first weeks.

Outcome: ready-for-specify

Next action: `/sdd:specify habit-tracker`, consuming this brief.

## 8. Open questions

| Unknown | Consequence | Blocking? | Verification action | Owner |
|---|---|---|---|---|
| What "better than existing solutions" means | Shapes differentiation for a public launch | Nonblocking for v1 | Revisit after some weeks of personal use, before the public step | stadnyk |
| Will the owner sustain daily use (risk 1)? | The success criterion fails | Nonblocking (v1 itself is the experiment) | Track own daily usage during the first weeks | stadnyk |
| Who hosts/operates the bot and how downtime is noticed | Missed reminders undermine daily use | Nonblocking; to settle in `specify`/`design` | Decide in spec NFRs | stadnyk |
| Design for multi-user from the start? | Rewrite cost at public launch | Nonblocking | Decide in `specify`/`design` | stadnyk |
