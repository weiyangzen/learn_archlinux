# Research: sources/base-system/shadow/tests/cktools/pwck/15_pwck_duplicate_entry_passwd_no_changes/config/etc/gshadow

Source group: `group-004979-d319beabfca7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/15_pwck_duplicate_entry_passwd_no_changes/config/etc/group`

- **Purpose**: Baseline `group` fixture for a `pwck` test focused on duplicate `passwd` entries, not group corruption.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `users`, `nogroup`, etc.).
  - `foo:x:1000:` aligns with test user `foo` GID 1000.
- **Dependencies**:
  - Must stay consistent with `gshadow` group-name set.
  - Must provide GID mapping for `passwd` entries (notably `foo` GID 1000).
- **Integration role**: Provides a “clean” group database so any `pwck` finding is attributable to `passwd` duplication.
- **Risks**:
  - If group/gshadow drift, test may fail for wrong reason (cross-file mismatch noise).
  - If `foo` group entry removed/changed, duplicate-user scenario becomes confounded.
- **Study notes**: This file is intentionally unremarkable; it acts as control data in the fixture set.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/15_pwck_duplicate_entry_passwd_no_changes/config/etc/gshadow`

- **Purpose**: Companion secure-group fixture matching `group` entries.
- **Important symbols/config**:
  - One line per group; mostly `*` locked passwords.
  - `crontab:x::` and `Debian-exim:x::` are explicit exceptions in password marker style.
  - `foo:*::` present to mirror `group`.
- **Dependencies**:
  - Name-level parity with `group` is required.
  - No direct duplicate trigger here; it supports consistency checks during `pwck`.
- **Integration role**: Ensures secure-group side is valid so the test isolates `passwd` duplication behavior.
- **Risks**:
  - Missing or extra group names vs `group` can produce unrelated validation errors.
- **Study notes**: Acts as structural support for the test, not the primary fault injector.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/15_pwck_duplicate_entry_passwd_no_changes/config/etc/passwd`

- **Purpose**: Primary fault-injection file for this test case.
- **Important symbols/config**:
  - Duplicate login name entries:
    - `foo:x:1000:1000::/home:/bin/sh`
    - `foo:x:1000:1000::/home:/bin/bash`
  - Same UID/GID, different shell; this is a duplicate account-name condition.
- **Dependencies**:
  - `foo` should exist in `shadow` and group data to avoid additional missing-account errors.
- **Integration role**: Triggers `pwck` duplicate-entry detection while other account files remain mostly coherent.
- **Risks**:
  - Duplicate names can cause ambiguous identity resolution in consumers using first/last match behavior.
  - If tooling auto-fixes this unexpectedly, test intent (“no changes”) may regress.
- **Study notes**: This fixture encodes a subtle duplicate (same UID/GID) rather than distinct UID collisions, useful for parser/validator edge-case coverage.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/15_pwck_duplicate_entry_passwd_no_changes/config/etc/shadow`

- **Purpose**: Shadow fixture corresponding to the account set, including a single `foo` entry.
- **Important symbols/config**:
  - One entry per non-duplicate logical user; `foo:!:...` is locked.
  - No duplicate `foo` here, contrasting with duplicated `passwd`.
- **Dependencies**:
  - Must align with expected unique usernames, though `passwd` intentionally violates uniqueness.
- **Integration role**: Helps verify `pwck` behavior when `passwd` has duplicates but `shadow` remains singular/valid.
- **Risks**:
  - Some validators may emit secondary mismatch diagnostics because two `passwd` `foo` rows map to one `shadow` row.
- **Study notes**: The asymmetry (`passwd` duplicated, `shadow` not) is central to testing duplicate-account handling without broad data corruption.

