# Research: sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/data/gshadow

Source group: `group-007948-7833ec7cd2e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/data/group`
- **Purpose**: Static `/etc/group` fixture for test case `63_useradd-s`, providing baseline group state before running `useradd` with `-s`.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) with fixed low GIDs.
  - `foo:x:1000:` gives a regular user group at GID 1000.
- **Dependencies**:
  - Must align with `gshadow` entries by group name.
  - `foo` GID must match `passwd` user `foo` primary group (`gid=1000`).
- **Integration role**: Used by test harness as input state to verify `useradd` updates (or non-updates) to group databases.
- **Risks/edge cases**:
  - Duplicate/missing names across `group`/`gshadow` would invalidate test assumptions.
  - Distribution-specific baseline IDs could make fixture brittle if reused outside this controlled test.
- **Study notes**: This looks intentionally Debian-like to emulate realistic system defaults while still deterministic.

## `sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/data/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture for group security/admin metadata.
- **Important symbols/config**:
  - Most entries use `*` (no usable group password).
  - `crontab:x::`, `Debian-exim:x::` differ from `*`.
  - `foo:!::` marks group password locked for `foo`.
- **Dependencies**:
  - One-to-one name correspondence expected with `group`.
- **Integration role**: Ensures `useradd` behavior is tested against both group databases, not just `group`.
- **Risks/edge cases**:
  - Any missing pair vs `group` can cause tool behavior differences or test failures unrelated to `-s`.
- **Study notes**: Mixed `*`, `x`, and `!` values likely probe parser/compat handling in shadow utilities.

## `sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/data/passwd`
- **Purpose**: `/etc/passwd` fixture representing baseline users before the test action.
- **Important symbols/config**:
  - `foo:x:1000:1000::/tmp/foo:*/bin/dash` is the key crafted record.
  - `foo` shell contains `*/bin/dash` (nonstandard/invalid-looking path), likely deliberate for `useradd -s` shell-handling coverage.
- **Dependencies**:
  - `foo` UID/GID 1000 ties to `group` entry `foo:x:1000:`.
  - Usernames should align with `shadow`.
- **Integration role**: Baseline identity DB for validating whether `useradd -s` sets/replaces shell fields correctly.
- **Risks/edge cases**:
  - Malformed shell field can trigger parser or validation branch behavior; this is likely intentional but sensitive to implementation changes.
- **Study notes**: Presence of mostly normal system users isolates focus to the anomalous `foo` row.

## `sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/data/shadow`
- **Purpose**: `/etc/shadow` fixture for password and aging metadata paired with `passwd`.
- **Important symbols/config**:
  - `foo:!:@TODAY@:0:99999:7:12:13849:` is the notable test record.
  - `@TODAY@` is a template token, implying test-time substitution by harness to current day count.
  - `!` indicates locked password for `foo`.
- **Dependencies**:
  - Usernames must match `passwd`.
  - Token substitution requires harness/preprocessor support.
- **Integration role**: Provides realistic aging state so `useradd` behavior is validated in presence of shadow metadata, not just passwd text edits.
- **Risks/edge cases**:
  - If `@TODAY@` substitution fails, fixture becomes invalid and test semantics drift.
  - Aging fields (`inactive=12`, `expire=13849`) may trigger policy paths in some builds.
- **Study notes**: This fixture appears designed to keep password auth disabled while still exercising date-sensitive shadow parsing logic.

