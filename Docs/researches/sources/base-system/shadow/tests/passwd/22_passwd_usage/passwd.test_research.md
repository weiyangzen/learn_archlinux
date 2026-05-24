# Research: sources/base-system/shadow/tests/passwd/22_passwd_usage/passwd.test

Source group: `group-006902-1fd195d028a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/passwd/22_passwd_usage/config.txt`

- **Purpose**: Human-readable fixture notes describing expected account/group topology for this test scenario.
- **Important symbols/config**:
  - Password comments: `rootF00barbaz`, `myuserF00barbaz` (documented only; not executable config here).
  - User/group relationships for `foo`, including asymmetric presence in `/etc/group` vs `/etc/gshadow` for specific groups (`users`, `tty`, `cdrom`).
- **Dependencies**: Used indirectly by test setup tooling (`change_config`/fixture generation), not parsed directly in this file.
- **Integration role**: Defines the intended baseline state that the test must preserve while only checking `passwd -h` output.
- **Risks / edge cases**:
  - Comments may drift from actual fixture files if not synchronized.
  - “Only in `/etc/group`” or “only in `/etc/gshadow`” cases are fragile and useful for catching permission/membership handling regressions.
- **Study notes**: Treat as scenario documentation; verify corresponding concrete fixture files under `config/etc/*` when debugging mismatches.

## `sources/base-system/shadow/tests/passwd/22_passwd_usage/passwd.test`

- **Purpose**: Regression test ensuring `passwd -h` prints the expected usage text and does not mutate account database files.
- **Important symbols/config**:
  - `set -e`: abort on command failure.
  - `log_start`, `log_status`: standardized test logging.
  - `save_config` / `change_config` / `restore_config`: fixture lifecycle management.
  - `trap '... restore_config' 0`: always restore state on exit; marks failure unless cleared at end.
  - Golden-output check: `diff -au data/usage.out tmp/usage.out`.
  - Integrity checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Shell helpers: `../../common/config.sh`, `../../common/log.sh`.
  - Perl comparator: `../../common/compare_file.pl`.
  - Fixture and expected-output files: `config/etc/*`, `data/usage.out`.
  - System binary under test: `passwd`.
- **Integration role**: Part of `shadow` passwd test suite; validates CLI help stability and non-destructive behavior under prepared config.
- **Risks / edge cases**:
  - Help text can vary by build options/locale/version, making `diff` brittle.
  - Assumes writable `tmp/` exists and environment permits fixture swapping.
  - If teardown logic changes, false positives/negatives can occur around restored state.
- **Study notes**:
  - This is a “no side effects” usage-path test, not authentication/permission logic.
  - When failures occur, inspect both `tmp/usage.out` diff and file integrity checks to separate output drift from unintended mutation.

