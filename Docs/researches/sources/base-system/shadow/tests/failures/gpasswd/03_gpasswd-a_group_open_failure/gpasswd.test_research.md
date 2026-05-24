# Research: sources/base-system/shadow/tests/failures/gpasswd/03_gpasswd-a_group_open_failure/gpasswd.test

Source group: `group-005229-3ed7fa7d42f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/shadow/tests/failures/gpasswd/03_gpasswd-a_group_open_failure/config.txt](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/gpasswd/03_gpasswd-a_group_open_failure/config.txt)
- **Purpose:** Minimal fixture data defining test group `foo` with `GID 1000`.
- **Important symbols/config:** `group foo, GID 1000` is the target group used by `gpasswd -a root foo`.
- **Dependencies:** Consumed by the shared test harness (`change_config` flow) that materializes `config/etc/group` before test actions.
- **Integration role:** Provides deterministic group state so the failure being tested is file-open failure, not missing/invalid group data.
- **Risks:** Very sparse fixture; if broader defaults are required by surrounding harness, hidden coupling may exist outside this file.
- **Study notes:** Confirm how this line is transformed into `/etc/group` entries by common test setup scripts.

## [sources/base-system/shadow/tests/failures/gpasswd/03_gpasswd-a_group_open_failure/gpasswd.test](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/gpasswd/03_gpasswd-a_group_open_failure/gpasswd.test)
- **Purpose:** Negative test verifying `gpasswd` reports an error and exits with status `1` when `/etc/group` cannot be opened for read/write.
- **Important symbols/config:**
  - `set -e` for fail-fast behavior.
  - Harness hooks: `. ../../../common/config.sh`, `. ../../../common/log.sh`, `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Failure injection: `LD_PRELOAD=../../../common/open_RDWR_failure.so` with `FAILURE_PATH=/etc/group`.
  - Validation points:
    - Command must fail and capture `status`.
    - `test "$status" = "1"`.
    - stderr must match golden file: `diff -au data/gpasswd.err tmp/gpasswd.err`.
    - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must remain unchanged via `compare_file.pl`.
- **Dependencies:**
  - Runtime: `sh`, `gpasswd`, `diff`, `cat`.
  - Test infra artifacts: preload library `open_RDWR_failure.so`, expected output `data/gpasswd.err`, `compare_file.pl`, common config/log scripts.
- **Integration role:** Part of Shadow’s `tests/failures/gpasswd` suite; ensures robust error handling and no unintended account-db mutation under I/O failure conditions.
- **Risks:**
  - Golden stderr comparison is text-fragile (locale/message wording changes can break test).
  - Reliance on `LD_PRELOAD` can fail in constrained runtimes or with hardened loader settings.
  - Script touches `/etc/*` paths, so correctness depends on harness isolation and proper `save/restore` behavior.
- **Study notes:**
  - Check `data/gpasswd.err` to understand exact expected diagnostic contract.
  - Review `open_RDWR_failure.so` behavior to confirm only `/etc/group` open calls are faulted.

