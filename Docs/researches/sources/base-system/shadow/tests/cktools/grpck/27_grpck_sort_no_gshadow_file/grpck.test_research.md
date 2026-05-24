# Research: sources/base-system/shadow/tests/cktools/grpck/27_grpck_sort_no_gshadow_file/grpck.test

Source group: `group-004910-2457e5438d79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` (sources/base-system/shadow/tests/cktools/grpck/27_grpck_sort_no_gshadow_file/config.txt)

- **Purpose**: Declares test fixture assumptions for account credentials and membership used by this `grpck` scenario.
- **Important content**:
  - Comments note expected test passwords for `root` and `myuser`.
  - Declares `foo` as a user in `users` group.
- **Dependencies**:
  - Consumed indirectly by shared test harness logic (`save_config`/`change_config`) that prepares `/etc/*` files from fixture data.
- **Integration role**:
  - Provides human-readable setup context so expected files (`config/etc/passwd`, `config/etc/shadow`, `data/group`) align with this test case.
- **Risks**:
  - If fixture comments and actual fixture files diverge, debugging failures becomes harder.
  - Implicit assumptions about existing users/groups can break in altered test environments.
- **Study notes**:
  - Treat this as scenario metadata, not executable logic.
  - Cross-check with `config/etc/*` and `data/group` when diagnosing mismatches.

## `grpck.test` (sources/base-system/shadow/tests/cktools/grpck/27_grpck_sort_no_gshadow_file/grpck.test)

- **Purpose**: Verifies `grpck -s` sorts `/etc/group` correctly even when `/etc/gshadow` is absent.
- **Important symbols/configuration**:
  - `set -e`: fail fast on any command error.
  - `. ../../../common/config.sh` and `. ../../../common/log.sh`: imports shared setup/restore and logging helpers.
  - `save_config`, `change_config`, `restore_config`: test environment lifecycle.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on exit.
  - Core operation: `rm -f /etc/gshadow` then `grpck -s`.
  - Assertions via `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`; explicit `test ! -f /etc/gshadow`.
- **Dependencies**:
  - System tool: `grpck`.
  - Shared test infrastructure under `tests/common/`.
  - Fixture files: `config/etc/passwd`, `config/etc/shadow`, `data/group`.
- **Integration role**:
  - Regression test in Shadow’s `cktools/grpck` suite covering behavior without `gshadow`.
  - Confirms `grpck -s` mutates only intended file(s), preserving passwd/shadow and not recreating gshadow.
- **Risks**:
  - Operates on `/etc/*`; unsafe outside isolated test environment (container/chroot).
  - Assumes deterministic sort/output format for `/etc/group`.
  - Exit trap on `0` (EXIT) requires careful ordering to avoid false failure logs; script neutralizes trap at successful end.
- **Study notes**:
  - Key behavioral contract: missing `gshadow` must not block sorting or force gshadow creation.
  - Useful companion checks: neighboring `grpck` tests for cases with present/corrupt gshadow to compare expected side effects.

