# Research: sources/base-system/shadow/tests/passwd/02_passwd_-S_root_valid_account/passwd.test

Source group: `group-006838-3f47b4218006`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/passwd/02_passwd_-S_root_valid_account/passwd.test`

### Purpose
Validates that `passwd -S foo` (run as root in the test harness) correctly reports account status for an existing valid account, and that this query operation does not mutate account databases.

### Important symbols and configuration
- `set -e`: fail fast on any command error.
- `cd $(dirname $0)`: normalizes relative paths to test directory.
- Sourced helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Logging/lifecycle functions:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Exit trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Ensures cleanup + failure logging on abnormal exit.
- Test assertion points:
  - Output check: `diff -au data/passwd.out tmp/passwd.out`
  - File immutability checks via `../../common/compare_file.pl` against:
    - `/etc/passwd`
    - `/etc/group`
    - `/etc/shadow`
    - `/etc/gshadow`

### Dependencies
- Runtime tools: `sh`, `passwd`, `diff`, `cat`, `rm`.
- Local harness scripts/functions from `common/`.
- Perl comparator script: `compare_file.pl`.
- Fixture files:
  - expected output: `data/passwd.out`
  - baseline config snapshots under `config/etc/*`.
- Requires privilege/context where `passwd -S` behavior for root is valid and test fixtures are applied by `change_config`.

### Integration role
This is a behavior + non-regression test in Shadow’s `passwd` test suite:
- Behavior: confirms account status reporting format/content for a target user.
- Safety: confirms read/query action doesn’t alter auth/account files.
- Harness integration: uses shared config swapping and standardized log/status semantics consistent with neighboring tests.

### Risks / fragility
- Output is strict text-matched; minor upstream format/localization changes can fail test without semantic regression.
- Assumes user `foo` is present in prepared test config; missing fixture consistency will cause false failures.
- Trap uses `0` (EXIT) and logs failure by default unless explicitly cleared at end; early success-path mistakes could misreport status.
- External command availability/permissions (`passwd`, file writes in temp area) are environmental failure points.

### Study notes
- Good example of “query command should be side-effect free” testing pattern.
- The sequence `save_config -> change_config -> assert -> restore_config` is central to this suite’s isolation model.
- Compare with nearby `passwd -S` tests for invalid/missing users to map expected output variants and privilege-dependent behavior.

