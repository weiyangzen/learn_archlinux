# Research: sources/base-system/shadow/tests/usertools/usermod/38_usermod-u_lastlog_not_created/usermod.test

Source group: `group-008162-a07ef6898f97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — test precondition fixture

- **Purpose**: Declares the required account state before the test runs: user `foo` must exist with UID `1000`.
- **Important symbols/configuration**:
  - `user foo exists, UID 1000` is a human-readable fixture requirement, not executable shell.
- **Dependencies**:
  - Consumed indirectly by the test harness/fixture setup (not shown here) that provisions `/etc/{passwd,shadow,...}` test state.
- **Integration role**:
  - Anchors expected UID transition in `usermod.test` (`1000 -> 4242`) and expected file comparisons.
- **Risks**:
  - If fixture loader ignores or misapplies this line, `usermod -u 4242 foo` may fail or produce mismatched golden files.
- **Study notes**:
  - Verify how this text file is parsed by the surrounding shadow test framework, since semantics are implied rather than enforced in-file.

## `usermod.test` — regression test for `lastlog` non-creation

- **Purpose**: Validates that running `usermod -u` does **not** recreate `/var/log/lastlog` when that file is absent.
- **Important symbols/configuration**:
  - `set -e`: fail-fast behavior.
  - `log_start`, `log_status`: standardized test logging from `../../../common/log.sh`.
  - `save_config`, `change_config`, `restore_config`: environment snapshot/mutation helpers from `../../../common/config.sh`.
  - EXIT trap: `trap 'log_status ... "FAILURE"; restore_config; touch /var/log/lastlog' 0` for failure cleanup and status.
  - Core action: `usermod -u 4242 foo`.
  - Assertions:
    - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
    - `test ! -f /var/log/lastlog` checks non-creation.
- **Dependencies**:
  - External commands: `usermod`, `rm`, `test`, `touch`.
  - Shared harness scripts and Perl comparator under `../../../common/`.
  - Test data files: `data/passwd`, `config/etc/{group,shadow,gshadow}`.
- **Integration role**:
  - Part of shadow’s usermod test suite; specifically guards behavior around legacy accounting file handling during UID changes.
- **Risks**:
  - Test manipulates real path `/var/log/lastlog`; unsafe outside isolated test env.
  - Cleanup intentionally does **not** restore original lastlog content/metadata; only recreates empty file via `touch`.
  - `set -e` plus trap-based failure logging means any unexpected nonzero exit aborts immediately; good for correctness, but can obscure intermediate state unless logs are detailed.
- **Study notes**:
  - The wording “it will not be restored” is deliberate: this test checks creation semantics, not preservation semantics.
  - Success path neutralizes failure trap (`trap '' 0`) after explicit `SUCCESS` logging and restoration, preventing false failure status on normal exit.

