# Research: sources/base-system/shadow/tests/failures/newusers/04_newusers_open_gshadow_failure/newusers.test

Source group: `group-005383-8ba87f56639e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/newusers/04_newusers_open_gshadow_failure/config.txt`

- **Purpose**: Minimal test fixture input declaring a group entry: `group foo, GID 1000`.
- **Important symbols/configuration**:
  - `group foo, GID 1000`: defines expected group identity used by this failure test scenario.
- **Dependencies**:
  - Consumed by surrounding test harness/files in this case directory (exact parser/loader not shown in provided chunk).
- **Integration role**:
  - Provides baseline group-state context so `newusers` execution can be validated when `/etc/gshadow` open fails.
- **Risks**:
  - Sparse fixture means behavior depends heavily on external harness defaults; if harness format changes, this line may become invalid.
- **Study notes**:
  - Confirm in adjacent framework docs/scripts how `config.txt` is ingested (format semantics, merge vs replace behavior).

## FILE: `sources/base-system/shadow/tests/failures/newusers/04_newusers_open_gshadow_failure/newusers.test`

- **Purpose**: Negative test verifying `newusers` correctly fails (status `1`) and leaves account databases unchanged when opening `/etc/gshadow` fails.
- **Important symbols/configuration**:
  - `set -e`: abort on unhandled command failures.
  - `save_config` / `restore_config` / `change_config`: harness state management hooks.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup + failure logging on exit unless cleared.
  - Fault injection:
    - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
    - `FAILURE_PATH=/etc/gshadow`
  - Input/expected artifacts:
    - `newusers data/newusers.list`
    - compare stderr with `data/newusers.err`
  - Integrity checks:
    - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Shared tools: `open_RDWR_failure.so`, `compare_file.pl`.
  - Local fixtures: `data/newusers.list`, `data/newusers.err`, `config/etc/*`.
  - System binary: `newusers`.
- **Integration role**:
  - Part of `shadow` failure-regression suite for `newusers`; enforces transactional/rollback behavior under gshadow I/O failure.
- **Risks**:
  - Relies on exact stderr text (`diff -au`), so message wording/localization changes can cause brittle failures.
  - Requires functioning `LD_PRELOAD`; hardened/minimal environments may block preload injection.
  - Test assumes exit status `1`; upstream status-code policy changes would require update.
- **Study notes**:
  - Check sibling `tests/failures/newusers/*` cases to map status/error-message conventions.
  - Verify whether cleanup remains safe if early failure occurs before `tmp/newusers.err` creation (current script mostly handles this).

