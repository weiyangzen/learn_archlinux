# Research: sources/base-system/shadow/tests/usertools/useradd/39_useradd_default_INACTIVE_invalid1/useradd.test

Source group: `group-007849-a00c030f9905`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/39_useradd_default_INACTIVE_invalid1/config.txt`
### Purpose
Defines the test fixture’s account/group state before running `useradd` in this scenario.

### Important symbols / configuration
- Human-readable setup notes only (not executable config).
- Declares intentionally irregular group membership/admin metadata for user `foo`:
  - present only in `/etc/group` for `users`
  - present only in `/etc/gshadow` for `tty`
  - mixed admin/member states for `disk`, `fax`, `cdrom`
- Password comments for `root` and `myuser` indicate known credentials for test harness access.

### Dependencies
- Consumed indirectly by the suite’s `change_config`/fixture restore flow (from shared scripts), not by shell execution directly.

### Integration role
Provides edge-case group/gshadow baseline so the test can confirm `useradd` failure does not corrupt or “normalize” existing inconsistent group databases.

### Risks
- Because this file is descriptive text, drift between comments and actual fixture files (`config/etc/group`, `config/etc/gshadow`) can mislead maintainers.
- Inconsistency is intentional; future cleanup efforts might accidentally “fix” it and weaken coverage.

### Study notes
- Cross-check with `config/etc/group` and `config/etc/gshadow` when auditing this case; this text alone is not authoritative state.


## FILE: `sources/base-system/shadow/tests/usertools/useradd/39_useradd_default_INACTIVE_invalid1/useradd.test`
### Purpose
Validates that `useradd -N foo` fails with a usage/error output when default `INACTIVE` is invalid (inferred from directory name), and that account DB files remain as expected.

### Important symbols / configuration
- `set -e`: abort on first command failure.
- Shared harness:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
- Lifecycle:
  - `save_config`
  - `trap '... restore_config' 0` for cleanup on exit/failure
  - `change_config` applies this case’s fixture/defaults
- Assertions:
  - stderr captured to `tmp/usage.out`
  - exact output match via `diff -au data/usage.out tmp/usage.out`
  - file integrity checks via `../../../common/compare_file.pl` for:
    - `/etc/passwd` vs `data/passwd`
    - `/etc/group` vs `config/etc/group`
    - `/etc/shadow` vs `data/shadow`
    - `/etc/gshadow` vs `config/etc/gshadow`

### Dependencies
- POSIX shell tools: `diff`, `cat`, `rm`.
- Project tooling: `config.sh`, `log.sh`, `compare_file.pl`.
- Test data/fixtures in `data/` and `config/etc/`.

### Integration role
A negative-path regression test in the `shadow` `useradd` usertools suite, focused on invalid default handling and non-modification guarantees for critical account files.

### Risks
- Exact stderr diff is brittle across version/help-text changes, localization, or minor formatting shifts.
- Log title says `"useradd uses the GROUP default value"`, which appears inconsistent with the case name (`INACTIVE_invalid1`), suggesting copy/paste metadata drift.
- Does not explicitly verify side artifacts (e.g., lock/temp files), only core DB files and message text.

### Study notes
- Confirm intended failure trigger in this case’s `change_config` implementation (likely invalid `INACTIVE` default setting).
- If modernizing tests, consider pattern-based error assertion to reduce false failures from harmless usage-text edits.

