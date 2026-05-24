# Research: sources/base-system/shadow/tests/grouptools/groupmod/24_groupmod_change_gid_and_name_error_locked_gshadow/groupmod.test

Source group: `group-006250-97d771bf417b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [groupmod.test](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupmod/24_groupmod_change_gid_and_name_error_locked_gshadow/groupmod.test)

- **Purpose**: Verifies `groupmod` fails safely when `/etc/gshadow` is locked, specifically for a combined rename+GID change (`-g 1001 -n bar foo`).
- **Important symbols/configuration**:
  - `set -e`: aborts on unexpected command failures.
  - Sources shared helpers: `../../../common/config.sh` and `../../../common/log.sh`.
  - `save_config` / `change_config` / `restore_config`: snapshot + test fixture setup + cleanup.
  - `trap '...; restore_config; rm -f /etc/gshadow.lock' 0`: ensures cleanup and failure logging on any exit path.
  - Lock simulation via `touch /etc/gshadow.lock`.
  - Expected exit code is `10` (`test "$status" = "10"`).
  - Error text is validated by diffing `tmp/groupmod.err` against `data/groupmod.err`.
- **Dependencies**:
  - Runtime tools: `groupmod`, `diff`, `cat`, shell utilities.
  - Project helper script: `../../../common/compare_file.pl`.
  - Writable system auth files under `/etc` and permission to create `/etc/gshadow.lock`.
- **Integration role in suite**:
  - Negative-path regression test for lock handling in group tools.
  - Confirms both behavior and invariants: operation fails, message matches expected output, and `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` remain unchanged.
- **Risks / fragility**:
  - Requires privileged/system-level test environment; unsafe on a real host without isolation.
  - Compares exact stderr text; can fail on message wording/localization changes.
  - Hard-coded exit code contract (`10`) may break if upstream semantics change.
- **Study notes**:
  - The test intentionally uses `cmd && exit 1 || { status=$?; }` to assert failure while still capturing the real return code.
  - Cleanup is defensive: explicit lock removal both in trap and after the failure check path.
  - Good example of lock-file fault injection plus full postcondition validation of critical auth databases.

