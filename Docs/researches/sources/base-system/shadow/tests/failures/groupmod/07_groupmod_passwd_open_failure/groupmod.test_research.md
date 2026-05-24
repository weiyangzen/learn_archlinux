# Research: sources/base-system/shadow/tests/failures/groupmod/07_groupmod_passwd_open_failure/groupmod.test

Source group: `group-005312-5edf081b6766`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/groupmod/07_groupmod_passwd_open_failure/config.txt`

- **Purpose**
  - Defines fixture input state for this failure test: a single group entry `foo` with `GID 1000`.

- **Important symbols / configuration**
  - `group foo, GID 1000`: minimal precondition so `groupmod -g 1001 foo` has a valid target group.

- **Dependencies**
  - Consumed by the surrounding shadow test harness (not directly executable).
  - Paired with generated `config/etc/*` baseline files referenced by `groupmod.test`.

- **Integration role**
  - Acts as declarative test setup data for the `groupmod` failure-path scenario.
  - Keeps test deterministic by constraining initial group database content.

- **Risks**
  - Very sparse fixture; if harness assumptions change (extra users/groups required), this config may become insufficient.
  - Implicit coupling to parser/fixture-generation logic in common test tooling.

- **Study notes**
  - This file is intentionally minimal: it isolates failure behavior around `/etc/passwd` open errors rather than data-model complexity.


### `sources/base-system/shadow/tests/failures/groupmod/07_groupmod_passwd_open_failure/groupmod.test`

- **Purpose**
  - Validates that `groupmod` reports failure correctly when it cannot open `/etc/passwd` during a group GID change.

- **Important symbols / configuration**
  - `set -e`: abort on unexpected command failures.
  - `. ../../../common/config.sh`, `. ../../../common/log.sh`: imports shared harness functions (`save_config`, `change_config`, `restore_config`, `log_start`, `log_status`).
  - `trap '... restore_config' 0`: ensures cleanup and failure logging on exit unless cleared.
  - `LD_PRELOAD=.../open_RDWR_failure.so FAILURE_PATH=/etc/passwd`: fault injection; forces open-for-read/write failure on `/etc/passwd`.
  - `groupmod -g 1001 foo`: operation under test.
  - Expected exit code check: `test "$status" = "10"`.
  - Error-output golden check: `diff -au data/groupmod.err tmp/groupmod.err`.
  - Postcondition integrity checks: `compare_file.pl` verifies `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged.

- **Dependencies**
  - Shared harness scripts and logging/config helpers in `tests/common`.
  - Fault-injection shared object: `open_RDWR_failure.so`.
  - Expected stderr fixture: `data/groupmod.err`.
  - File comparator: `../../../common/compare_file.pl`.
  - System command under test: `groupmod`.

- **Integration role**
  - Part of shadow’s negative/failure regression suite for `groupmod`.
  - Confirms three contracts at once: correct nonzero status (`10`), correct diagnostic text, and no partial writes to account databases.

- **Risks**
  - Exit code (`10`) and stderr text are strict; upstream wording/code changes can break test without behavioral regression.
  - Depends on dynamic loader behavior (`LD_PRELOAD`); may be fragile across platforms or hardened environments.
  - Uses `trap ... 0` style cleanup; errors before `save_config/change_config` could complicate recovery if harness assumptions break.

- **Study notes**
  - Good example of failure-path testing via injected syscall-level fault.
  - The test explicitly guards against data corruption by checking all related auth/group files, not only the direct target file.

