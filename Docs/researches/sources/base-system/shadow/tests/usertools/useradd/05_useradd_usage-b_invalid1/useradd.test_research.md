# Research: sources/base-system/shadow/tests/usertools/useradd/05_useradd_usage-b_invalid1/useradd.test

Source group: `group-007713-37a988428abf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/05_useradd_usage-b_invalid1/config.txt`

### Purpose
Defines the initial account/group fixture state for this specific `useradd` negative-usage test case.

### Important Symbols / Configuration
- Comments document known credentials used by the broader test harness:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- Group-membership fixture for `foo` intentionally spans normal and inconsistent states:
  - `users` only in `/etc/group`
  - `tty` only in `/etc/gshadow`
  - `floppy` regular membership
  - `disk` admin only
  - `fax` admin + member
  - `cdrom` admin + member only in `/etc/gshadow`

### Dependencies
- Consumed indirectly by test setup helpers (`save_config` / `change_config`) from shared scripts.
- Relies on fixture materialization under `config/etc/*` used later for file comparisons.

### Integration Role
Acts as baseline system state so the test can prove `useradd` failure does not mutate account databases (`passwd`, `group`, `shadow`, `gshadow`).

### Risks
- Split-brain membership states (`/etc/group` vs `/etc/gshadow`) are intentional but fragile; fixture drift can cause false failures.
- Credential comments could be misread as runtime input rather than documentation.

### Study Notes
- This file is data, not executable logic.
- The asymmetric group entries are likely designed to catch unintended normalization or rewrite behavior by tools under test.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/05_useradd_usage-b_invalid1/useradd.test`

### Purpose
Verifies `useradd` returns the expected error and usage output when passed an invalid base directory argument containing `:` (`-b '/home/no:body'`), and confirms no account DB files are changed.

### Important Symbols / Configuration
- `set -e`: abort on unhandled command errors.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core assertion sequence:
  - Run invalid command, capture stderr to `tmp/usage.out`
  - Expect exit status `3` (`test "$status" = "3"`)
  - `diff -au data/usage.out tmp/usage.out` for exact usage text check
  - Compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixture via `compare_file.pl`

### Dependencies
- Shell environment with `useradd`, `diff`, `cat`, `test`, `rm`.
- Shared harness scripts and Perl comparator:
  - `../../../common/compare_file.pl`
- Expected output artifact: `data/usage.out`.

### Integration Role
Part of `shadow` usertools regression coverage for CLI validation behavior:
- Confirms argument validation path (`-b` invalid syntax).
- Confirms failure mode contract: status code + deterministic usage text + no side effects.

### Risks
- Strict full-output diff can break with minor upstream wording/format changes (localization/version sensitivity).
- Exit code expectation (`3`) is implementation-specific; porting across variants may fail.
- Writes to `tmp/usage.out` assumes writable temp path and clean test isolation.

### Study Notes
- Pattern demonstrates robust negative testing: validate both observable API (exit/output) and state invariance.
- The explicit final `restore_config` plus trap reset (`trap '' 0`) prevents fixture leakage across tests.

