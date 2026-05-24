# Research: sources/base-system/shadow/tests/failures/chage/01_chage_openRW_passwd_failure/config.txt

Source group: `group-005172-650da6521dcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/chage/01_chage_openRW_passwd_failure/chage.test`

**Purpose**
- Negative test for `chage`: verifies it reports an error and exits with status `1` when opening `/etc/passwd` for read/write fails.

**Important symbols / configuration**
- `set -e`: abort on unexpected command failures.
- `trap ... 0`: cleanup-on-exit; marks failure unless script reaches explicit success path.
- Shared helpers:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
  - Uses `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/passwd`
- Privilege/path behavior:
  - Temporarily removes `setgid` from `/usr/bin/chage` (`chmod g-s`) and restores it (`chmod g+s`).
- Assertions:
  - `chage -I 12 bin` must fail.
  - Exit status must be `1`.
  - stderr must match golden file: `diff -au data/chage.err tmp/chage.err`.
  - System account DB files must remain unchanged via `compare_file.pl` checks for passwd/group/shadow/gshadow.

**Dependencies**
- System binary: `/usr/bin/chage`.
- Test utilities/scripts: `open_RDWR_failure.so`, `compare_file.pl`, config/log shell helpers.
- Baseline/golden files under `config/etc/*` and `data/chage.err`.
- Writable `tmp/` directory for captured stderr.

**Integration role**
- Part of shadow test suite “failures/chage”; validates robust error handling and no unintended mutations under I/O failure conditions.

**Risks / fragility**
- Test mutates `/usr/bin/chage` mode bit; interrupted runs could leave incorrect permissions.
- Relies on `LD_PRELOAD` behavior and exact stderr text, which can be libc/localization/version sensitive.
- Assumes ability to modify `/etc/*` test environment safely via harness setup.

**Study notes**
- Key pattern: inject syscall-level failure + verify both user-visible error contract and filesystem state invariants.
- `&& exit 1 || { status=$?; }` captures expected failure status while still failing if command unexpectedly succeeds.

---

### FILE: `sources/base-system/shadow/tests/failures/chage/01_chage_openRW_passwd_failure/config.txt`

**Purpose**
- Minimal fixture declaration for this test scenario.

**Important symbols / configuration**
- `group foo, GID 1000`: defines a group entry expected in test-configured account files.

**Dependencies**
- Consumed by common test config machinery (`change_config`/`save_config` flow), not directly by `chage.test`.

**Integration role**
- Supplies deterministic account database content so post-test file comparisons are stable.

**Risks / fragility**
- Sparse fixture; if other tests/harness assumptions require additional users/groups, coupling may be implicit and non-obvious.

**Study notes**
- Even failure-path tests keep explicit baseline identity data so “no change” assertions are meaningful.

