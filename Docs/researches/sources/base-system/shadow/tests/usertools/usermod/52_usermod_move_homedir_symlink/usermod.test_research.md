# Research: sources/base-system/shadow/tests/usertools/usermod/52_usermod_move_homedir_symlink/usermod.test

Source group: `group-008220-bdeebe3306be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/52_usermod_move_homedir_symlink/config.txt`

- **Purpose**: Declares precondition for this test case: user `foo` must already exist in the test environment.
- **Important symbols/configuration**:
  - `user foo exists`: consumed by the shadow test harness to provision/validate initial account state.
- **Dependencies**:
  - Depends on harness-side parser/fixture loader for `config.txt`.
  - Implicitly depends on writable system account DB fixtures (`/etc/passwd`, `/etc/shadow`, etc.) in isolated test context.
- **Integration role**:
  - Supplies baseline identity state used by `usermod.test`; without this, ownership changes and `usermod ... foo` operations would fail for the wrong reason.
- **Risks**:
  - If harness semantics change or user creation fails, downstream assertions become misleading.
- **Study notes**:
  - This file is minimal by design; meaningful behavior is in `usermod.test`.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/52_usermod_move_homedir_symlink/usermod.test`

- **Purpose**: Regression/behavior test ensuring `usermod -m -d` **refuses** moving a home directory when current home is a symlink, and leaves account/filesystem state unchanged.
- **Important symbols/configuration**:
  - `set -e`: aborts on unexpected command failure.
  - Sources common harness libs: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Cleanup trap:
    - On exit: log failure, restore config, remove `/home/foo`, `/home/foo2/file`, `/home/foo2`.
  - Core operation under test:
    - `usermod -m -d /home/foo3 foo` with stderr captured to `tmp/usermod.err`.
  - Expected failure contract:
    - Exit status must be `12`.
    - Error output must match golden file `data/usermod.err` via `diff -au`.
  - State invariants checked post-failure:
    - Account DB files unchanged (`/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`).
    - `/home/foo` remains symlink.
    - `/home/foo2` and `/home/foo2/file` remain.
    - `/home/foo3` not created.
- **Dependencies**:
  - System tools: `mkdir`, `ln`, `chown`, `test`, `diff`, `rm`, `cat`.
  - Shadow utility: `usermod`.
  - Harness scripts/perl comparator: `../../../common/compare_file.pl`.
  - Fixture files: `data/usermod.err`, `data/passwd`, `config/etc/{group,shadow,gshadow}`.
- **Integration role**:
  - Part of shadow’s usermod tests; validates defensive behavior for unsafe home migration edge case (symlink source), protecting against unintended file moves or DB mutation.
- **Risks**:
  - Hard-coded expected status `12` may be version/platform-sensitive.
  - Assumes specific `usermod` stderr wording (golden-file brittle).
  - Operates on `/home/*`; requires isolated test environment to avoid host interference.
- **Study notes**:
  - Good example of negative-path testing: assert failure code, message, and strict non-modification of both metadata and filesystem.
  - Trap strategy intentionally marks failure by default and clears trap only on success path (`trap '' 0`).

