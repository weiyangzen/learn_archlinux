# Research: sources/base-system/shadow/tests/grouptools/groupadd/09_groupadd_locked_gshadow/groupadd.test

Source group: `group-006042-313636526d0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupadd/09_groupadd_locked_gshadow/config.txt`

**Purpose**
- Documents the fixture state for account/group relationships used by this test case, especially intentional `/etc/group` vs `/etc/gshadow` inconsistencies.

**Important symbols / configuration**
- Commented credentials:
  - `root` password: `rootF00barbaz`
  - `myuser` password: `myuserF00barbaz`
- User/group mapping notes for `foo`:
  - `users` appears only in `/etc/group`
  - `tty` appears only in `/etc/gshadow`
  - `floppy` normal membership
  - `disk` as admin
  - `fax` as admin + member
  - `cdrom` as admin + member only in `/etc/gshadow`

**Dependencies**
- Consumed indirectly by the test harness fixture setup (`save_config` / `change_config` / `restore_config`) and expected config tree under `config/etc/*`.

**Integration role**
- Serves as human-readable fixture intent for the `09_groupadd_locked_gshadow` scenario, helping explain why file comparisons after failure must preserve a non-trivial baseline.

**Risks / edge cases**
- Fixture intentionally contains split-brain group metadata; if setup scripts normalize these files, the test’s assumptions could silently break.
- Credential comments are sensitive-style data (even if test-only); avoid reuse outside isolated test environments.

**Study notes**
- The key learning is that this case validates lock handling, not group membership logic; this file mostly preserves a realistic pre-state with mixed group/gshadow entries.

---

### `sources/base-system/shadow/tests/grouptools/groupadd/09_groupadd_locked_gshadow/groupadd.test`

**Purpose**
- Verifies `groupadd` fails cleanly when `/etc/gshadow` is locked (`/etc/gshadow.lock` exists), with correct exit status and no mutation of account databases.

**Important symbols / configuration**
- `set -e`: fail-fast shell behavior.
- Harness includes:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Logging lifecycle:
  - `log_start ...`
  - trap on exit: logs failure, restores config, removes lock
  - explicit success path: `log_status ... "SUCCESS"`, `restore_config`, disable trap
- Lock simulation:
  - `touch /etc/gshadow.lock`
- Command under test:
  - `groupadd foo 2>tmp/groupadd.err && exit 1 || { status=$?; }`
- Assertions:
  - exit status must equal `"10"`
  - stderr must match `data/groupadd.err` via `diff -au`
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match fixture copies via `compare_file.pl`

**Dependencies**
- Requires root-level write access to `/etc/*` and lock file creation/removal.
- Relies on common harness functions and Perl comparator script.
- Depends on expected stderr snapshot file: `data/groupadd.err`.

**Integration role**
- Negative-path regression test in shadow’s `groupadd` suite: enforces robust lock-file handling and transactional safety (no partial writes).

**Risks / edge cases**
- Hardcoded status `10` couples test to implementation-specific errno/exit mapping; upstream behavior changes could cause false failures.
- Strict stderr diff is brittle to wording/localization changes.
- Running outside isolated test environment risks touching real system auth files.
- Cleanup robustness depends on trap; abnormal termination outside shell control could leave stale lock artifacts.

**Study notes**
- Pattern worth reusing: force failure condition, assert precise exit code/message, then verify full file immutability.
- The `&& exit 1 || status=$?` construct is intentional to guarantee failure is captured while still running under `set -e`.

