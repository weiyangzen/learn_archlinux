# Research: sources/desktop/plasma-workspace/klipper/autotests/data/onetextentry/history3.sqlite

Source group: `group-012624-c14427962a0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/klipper/autotests/data/onetextentry/history3.sqlite`

**Purpose**
- Binary SQLite fixture used by Klipper autotests (`onetextentry`) to exercise clipboard history loading/parsing with pre-seeded data.
- Represents a small persisted history state rather than code logic.

**Important Symbols / Configuration**
- SQLite header: `SQLite format 3`, UTF-8 DB, 6 pages, schema cookie `4`, file counter `9`.
- Schema objects:
  - `version(db_version INT NOT NULL)` with value `3`.
  - `main(uuid char(40) PRIMARY KEY, added_time REAL NOT NULL, last_used_time REAL, mimetypes TEXT NOT NULL, text NTEXT, starred BOOLEAN)`.
  - `aux(uuid char(40) NOT NULL, mimetype TEXT NOT NULL, data_uuid char(40), PRIMARY KEY(uuid, mimetype))`.
  - Autoindexes: `sqlite_autoindex_main_1`, `sqlite_autoindex_aux_1`.

**Observed Fixture Data**
- `main` has 2 text/plain entries:
  - `e2ab...d002` text=`clipboard`, `added_time=1704067200.0`, `last_used_time=1725284843.0`.
  - `230a...f593` text=`Fushan Wen`, `added_time=1704067201.0`, `last_used_time=1725284843.0`.
- `aux` maps each `(uuid, mimetype)` to identical `data_uuid` (self-reference), both `text/plain`.

**Dependencies**
- Consumed by components/tests that can read SQLite clipboard history format v3.
- Implicit dependency on stable table/column names and v3 schema semantics in plasma-workspace/klipper test code.

**Integration Role**
- Provides deterministic seed data for regression coverage of one-text-entry/history behavior, UUID linkage (`main` ↔ `aux`), mime handling, and timestamped ordering/use-time fields.

**Risks**
- Binary fixture is opaque in diffs; accidental corruption is hard to review.
- Time fields are fixed epoch floats; tests may become brittle if logic assumes “current” time.
- Schema-coupling risk: future DB format changes can invalidate this fixture unless migration/compat logic is covered.

**Study Notes**
- Treat this as a golden test artifact; inspect via `python3 sqlite3`/`strings` when reviewing.
- If extending tests, keep `version.db_version` and `main/aux` cross-reference consistency aligned with runtime loader expectations.

