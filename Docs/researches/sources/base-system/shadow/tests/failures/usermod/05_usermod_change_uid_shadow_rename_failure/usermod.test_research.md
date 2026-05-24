# Research: sources/base-system/shadow/tests/failures/usermod/05_usermod_change_uid_shadow_rename_failure/usermod.test

Source group: `group-005600-95fec0a8a91f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/usermod/05_usermod_change_uid_shadow_rename_failure/config.txt`

### Purpose
Defines initial group fixture state for the test environment: a single group `foo` with `GID 1000`.

### Important symbols / configuration
- `group foo, GID 1000`: seed input consumed by the shared test harness (`change_config`) to materialize `/etc/group` test data.

### Dependencies
- Indirectly depends on the common test framework scripts that parse/apply `config.txt` into `config/etc/*` and system test files.

### Integration role
- Provides baseline identity data so `usermod -l bar foo` has a valid target user/group naming context in this failure scenario.

### Risks
- Minimal fixture scope can hide interactions with multi-user/multi-group states.
- If parser expectations change (format, delimiters), this fixture can silently stop applying as intended.

### Study notes
- This file is intentionally tiny; behavior under test is in rename failure handling, not account topology complexity.

---

## FILE: `sources/base-system/shadow/tests/failures/usermod/05_usermod_change_uid_shadow_rename_failure/usermod.test`

### Purpose
Negative-path regression test: verifies `usermod -l bar foo` fails cleanly when writing `/etc/shadow` fails due to injected `rename(2)` failure.

### Important symbols / configuration
- `set -e`: fail-fast shell behavior.
- Common harness:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
  - `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
- Fault injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/shadow`
- Command under test:
  - `usermod -l bar foo`
- Assertions:
  - exit status must be `1`
  - stderr must match golden file: `diff -au data/usermod.err tmp/usermod.err`
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match expected snapshots via `compare_file.pl`.

### Dependencies
- Runtime tools: `usermod`, `diff`, Perl (`compare_file.pl`), shell.
- Test assets: `data/usermod.err`, `data/passwd`, `config/etc/{group,shadow,gshadow}`.
- Shared preload library: `rename_failure.so`.

### Integration role
- Part of the `shadow` failure-suite coverage, ensuring transactional integrity: if shadow update fails, account DB files remain unchanged and error reporting is stable.

### Risks
- Log text says `"groupmod reports failure..."` though test runs `usermod`; likely copy/paste drift, can confuse diagnostics.
- Strict stderr diff is brittle against harmless wording changes/localization.
- Hardcoded `/etc/shadow` path assumes conventional layout and harness isolation correctness.

### Study notes
- Key invariant tested: no partial mutation across auth/account files on rename failure.
- The trap (`trap ... restore_config`) plus explicit success path cleanup ensures environment restoration even on early exits.

