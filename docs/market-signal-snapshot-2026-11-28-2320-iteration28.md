# PARADIGMA market-signal snapshot — Iteration 28
**Captured:** 2026-11-28 23:20 BRT (2026-11-29 02:20 UTC)  
**Scope:** Wero1Mercados / Wero1Divulgação only. Read-only infrastructure, SQL, GitHub, and Metricool inspection. No production or staging writes, no deploy, no publication, no synthetic commercial events.

## Executive decision
**HOLD.** Production Wero1Mercados is not healthy. Render lists no PostgreSQL instances; requested database `dpg-db2h93h7lnhs73ev17og-a` returns 404. The production service repeatedly fails startup because DNS cannot resolve that hostname. Neon production is reachable but has zero public tables and no snapshots or snapshot schedule. Staging is readable, but its last persistence probe is old and there is no restore proof.

## Render
### Wero1Mercados production
- Service `srv-db2fvq4s728c73cahjq0`, `main`, auto-deploy enabled, Free plan, health-check path unset.
- Latest Live deploy remains commit `80018a1c3b4a41d8bb052ddf798b11b10d613afa` (2026-10-23).
- Render Postgres inventory: no instances. Direct lookup of `dpg-db2h93h7lnhs73ev17og-a`: 404.
- Five newest events on 2026-11-28 (23:24–23:34 UTC) are `server_failed`, exit code 3.
- Application logs show `psycopg.OperationalError: failed to resolve host 'dpg-db2h93h7lnhs73ev17og-a'`, followed by `Application startup failed. Exiting.`
- CPU, memory, instance count, HTTP request count, and latency metrics returned empty series.
- The previously reported free-database expiry date 2026-11-05 has passed; the resource is currently absent from Render inventory.

### Wero1Mercados staging
- Service `srv-db6k648473hc73dkvk70`, branch `dev/p0-provider-reconciliation-20261012`, auto-deploy disabled, health-check path unset.
- Latest Live deploy: 2026-10-13, commit `9a3741d30f18d172b2cacc147427b686100694a4`.
- No events returned in the inspected window. Candidate PR #142/#143 has not been deployed to this staging service.

### Wero1Divulgação staging
- Service `srv-db79kdm7bikc73a1rv20`, branch `feat/wero1divulgacao-bootstrap`, auto-deploy disabled, health-check path unset.
- Latest Live deploy: 2026-11-25, commit `e07b255cd6dd400ee418a8747ad19446723ce430`; build and deploy events succeeded.
- No new deploy performed. Runtime HTTP health was not confirmed.

## Neon
### Production project `long-tooth-35390946`
- PostgreSQL 17; default branch `main` is Ready.
- Read-only SQL `SELECT current_database(), current_schema(), CURRENT_TIMESTAMP` succeeded.
- `get_database_tables` returned zero public tables.
- Snapshots: 0; automatic snapshot schedule: empty.
- Project is on `free_v3`; quota reset is reported as 2026-12-01 00:00 UTC. This is a quota reset, not a database expiry.

### Staging project `floral-hat-53843763`
- PostgreSQL 17; default branch `main` is Ready; 15 public tables.
- `ops_persistence_probe`: 62 rows; latest `checked_at` 2026-11-28 17:18 UTC (about nine hours before this snapshot). No new probe was written in this iteration.
- Snapshots: 0; automatic snapshot schedule: empty.
- Catalog counts: `offers` 20 total / 19 active; `product_offers` 19 total / 19 active.
- Among active product offers: available 0; provider-verified 0; positive price 0; positive commission 0; refreshed in the last seven days 0.
- Partners: Amazon Brasil active; Shopee Brasil inactive.
- Funnel: clicks 0; conversions 0; conversion audit 0; commission ledger 0; outbound tokens 0.
- Eligible offers for commercial publication: 0.

## GitHub — code and Double Check
### Wero1Mercados
- PR #142, Draft/open, head `099fd0c1e3744f42a32f4e8749c81cdfcedc3663`: 4/4 associated workflows completed successfully.
- PR #143, Draft/open, head `fbad1abd0e769e3045a53bc64d1d29988a2f067a`: 4/4 associated workflows completed successfully; stacked on #142.
- Current `main` still has a zero-click ranking defect: `/api/tags/trends` and `/api/premium/ai-ranking` do not exclude active offers with zero or stale clicks.
- Current `main` GET `/go/{offer_id}` writes landing visits; POST `/out/{offer_id}` inserts a click without a landing-issued token. The legacy Amazon route also inserts clicks on GET.
- Candidate #142 adds a positive/recent-click filter, a prefetch guard, short-lived offer-bound single-use action tokens, atomic consume-plus-click, and rejects manual conversion ingestion. `AUTHENTICATED_ADAPTER_AVAILABLE=False` keeps partner conversion ingestion closed.
- Candidate #143 requires explicit durable-persistence/restore verification before `/ready` can return 200.
- CI runs use disposable PostgreSQL 17/18 databases. They do not prove Render runtime, Neon staging identity, restore, or deployed HTTP behavior.

### Wero1Divulgação
- The deployed staging branch's `intent.py` requires TAG1 > 0 and TAG2 > 0 independently for consultative ranking.
- Its `/api/intent/rank` endpoint still returns an empty result with `BLOCKED_NO_AUTHORIZED_SIGNAL_SOURCE` because request-body signals are caller-supplied and unauthenticated. Publication and paid ads remain disabled.
- PR #47 is Draft/open and has 2/2 workflows successful; PR #50 is Draft/open and has 2/2 workflows successful. Both are stacked on non-main branches and must not be merged independently.
- No authorized server-side catalog or public-signal adapter was found.

## Metricool
- Brand ID `7259526`; timezone `America/Sao_Paulo`.
- Connected Instagram username: `neymaresoloficial`; desired account: `neymaresol` (mismatch). Facebook and TikTok are connected.
- Analytics window 2026-11-22 to 2026-11-28: Facebook feed-post rows 0; Instagram feed-post rows 0; SmartLinks timeline rows 0.
- TikTok query returned 11 post rows: 274 views, 23 likes, 0 comments, 0 shares in the returned rows.
- Scheduled posts 2026-11-29 to 2026-12-05: 0.
- Relative best-time scores: Facebook Wednesday 12:00 (15,834), Monday 10:00 (15,247), Tuesday 10:00 (14,999); TikTok Thursday 10:00 (1,471), Wednesday 10:00 (1,432), Friday 10:00 (1,379). Instagram scores are all zero. Scores are relative platform estimates, not sales forecasts.
- SmartLinks attribution is not evidenced. No post was created or scheduled.

## Financial integrity and release gates
Staging records show zero clicks, conversions, commissions, and payments. Production could not be reconciled; these staging zeros do not establish absence of sales outside accessible records.

Before any promotion:
1. Recover or migrate the production database and prove Render-to-database connectivity.
2. Configure snapshots and demonstrate an isolated restore.
3. Provision staging database identity/fingerprint through a secure channel.
4. Deploy and validate the candidate on isolated staging; validate `/health`, `/ready`, `/go/`, and `/out/` without generating commercial events.
5. Integrate a server-side authenticated partner adapter before accepting conversions or qualifying INT.1/INT.2.
6. Demonstrate rollback before production promotion.

No merge, deploy, database write, publication, paid ad, synthetic click, conversion, sale, commission, or payment was performed. Wero1Operário and Wero1Elétrico were not modified.
