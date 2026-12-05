---
type: session
created: 2026-03-14
tags: [session, billing, migration]
up: "[[Billing Service]]"
source: Claude Code / stripe-webhook-retries
status: done
---

# Make Stripe webhook handler idempotent

## What was done
- Webhook handler now dedupes on `event.id`; replayed events are no-ops.
- Added a unique index on `processed_events.event_id`.
- Backfilled 3 weeks of events; found 14 duplicate charges, all refunded.

## How
- Reproduced with Stripe CLI `trigger` replays; confirmed double insert.
- Chose a DB unique constraint over an in-memory cache so it survives restarts.
- Tried a Redis lock first; dropped it, extra infra for no gain at this volume.

## Outputs
- PR #212 (merged), migration `0042_processed_events.sql`

## Open items
- [ ] Alert when the dedupe path fires more than 5x/hour
- [ ] Decide retention for `processed_events` (90 days proposed)

## Links
- [[Billing Service]] · [[Payments MOC]]
