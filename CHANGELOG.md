## Unreleased

### Feat

- add lakehouse make task for ready datasets
- **ci**: switch to commitizen, release workflow
- **sentry**: integrate sentry logging via anystore

### Fix

- **ci**: annotated tag
- license identifier

## v5.4.1 (2026-11-25)

### Feat

- apply procrastinate 3.12 and our optimizations

### Fix

- **pool**: async shutdown #80
- **docs**: apply new domains / branding

## v5.4.0 (2026-11-04)

### Feat

- compress entities payload to avoid psql json bloat
- **defer**: dedupe via queuing lock
- **tracer**: opt-out of entity tracing
- **status**: filter for batch id
- **sql**: force custom plan for task checkout
- **make**: publish documentation

### Fix

- **repository**: adapt new archive signature, test delete
- **manage/db**: properly deserialize jobs from db
- add missing module

## v5.3.4 (2026-09-09)

### Fix

- **github/ci**: drop python3.11 for e2e as well
- **util**: keep mimeType at dehydration

## v5.3.3 (2026-08-25)

### Feat

- **repo/archive**: add healthz

### Fix

- **settings/tracer**: pass through dataset

## v5.3.2 (2026-08-24)

### Feat

- **tracer**: track for lakehouse auto flush
- add repository transition to lakehouse

### Fix

- **repository**: improve db writer handling
- **repository**: short circuit for local archive
- **settings**: correctly handle default in-memory dbs

## v5.3.1 (2026-07-15)

### Feat

- **ci**: add py3.14 to e2e tests

### Fix

- **util**: add ancestors to dehydrated entity
- **settings**: dehydrate by default
- **settings**: make sure env vars get not hostiled by downstreams
- **defer**: honor dehydration setting

## v5.3.0 (2026-05-21)

## v5.2.2 (2026-04-07)

## v5.2.1 (2026-03-04)

### Feat

- Add simple tracer
- **cli**: Add rebuild indexes command

### Fix

- Ensure file properties are passed through
- **helpers**: Make sure to use sha1 for servicelayer archive

### Perf

- Optionally don't dehydrate entity payloads

## v5.2.0 (2026-02-02)

### Feat

- Add ftm-translate service to queues

### Fix

- erf
- Create custom stalled detection because of removed FK

## v5.1.3 (2025-12-17)

## v5.1.2 (2025-11-07)

### Perf

- **cli**: Requeue using generator

## v5.1.1 (2025-11-04)

### Feat

- **cli**: Retry failed jobs

### Fix

- **status**: Handle not yet migrated timestamp fields
- **db**: Fix psycopg handling
- **sql**: Use proper ts index

### Perf

- psql optimizations
- **tasks**: Add async decorator

## v5.1.0 (2025-10-08)

## v5.0.0 (2025-09-01)

## v0.0.30 (2025-08-28)

## v0.0.29 (2025-08-28)

## v0.0.28 (2025-08-28)

## v0.0.27 (2025-08-26)

### Fix

- **status**: Pass through active_only everywhere

### Perf

- **status**: Add job summary query for only active datasets
- **app**: Make psql pool thread safe

## v0.0.26 (2025-08-18)

### Refactor

- Refactor status and cancellation via db

### Perf

- **psql**: Refine indexes

## v0.0.25 (2025-08-14)

### Perf

- **psql**: Add generated dataset column and indexes

## v0.0.24 (2025-08-12)

### Feat

- **tasks**: Add cancel_dataset task

## v0.0.23 (2025-08-11)

### Fix

- **tasks**: Use sync app for cancelling, fix Priorities

## v0.0.22 (2025-08-11)

### Feat

- **util**: Add mask_uri helper

## v0.0.21 (2025-08-07)

## v0.0.20 (2025-08-06)

## v0.0.19 (2025-08-06)

## v0.0.18 (2025-08-03)

## v0.0.17 (2025-08-03)

### Fix

- that was dumb

## v0.0.16 (2025-08-03)

### Fix

- **app**: Don't add a pool for in-memory
- Use shared conn pool, run test worker with async app

## v0.0.15 (2025-07-31)

### Feat

- Add random job priorities

## v0.0.14 (2025-07-29)

## v0.0.13 (2025-07-29)

### Fix

- **defer/export_xref**: Make it a proper DatasetJob
- **app**: Ensure global in-memory connector for testing

## v0.0.12 (2025-07-22)

## v0.0.11 (2025-07-18)

## v0.0.10 (2025-07-18)

### Fix

- **cli**: Fix wrong import

## v0.0.9 (2025-07-16)

## v0.0.8 (2025-07-03)

## v0.0.7 (2025-07-01)

### Fix

- **app**: Actually use correct db setting

## v0.0.6 (2025-06-27)

### Feat

- Configure queues to allow prioritizing
- **defer**: Add ftm-assets
- **cli**: Add initdb command

### Fix

- **cli**: Brute-force fix a weird pooling issue
- dmnit

### Perf

- **app**: Tweak connection handling

## v0.0.5 (2025-06-17)

### Refactor

- Simplify stages logic, add known defers

## v0.0.4 (2025-06-11)

## v0.0.3 (2025-06-06)

## v0.0.2 (2025-06-06)

## v0.0.1 (2025-05-13)

### BREAKING CHANGE

- Always use multiple entities payload

### Refactor

- Remove servicelayer and replace ro-archive with anystore
