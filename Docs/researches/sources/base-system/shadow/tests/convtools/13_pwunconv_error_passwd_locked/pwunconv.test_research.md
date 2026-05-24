# Research: sources/base-system/shadow/tests/convtools/13_pwunconv_error_passwd_locked/pwunconv.test

Source group: `group-005064-9e4f48f65fa3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/convtools/13_pwunconv_error_passwd_locked/config.txt`
- **Purpose**: Defines the test fixture intent for a `pwunconv` error-path case where `/etc/passwd` is locked.
- **Important configuration**: Notes indicate no testsuite password entries, plus commented reference credentials for `root` and `myuser`; active scenario line states: a `group foo` has a password but is not present in `gshadow`.
- **Dependencies**: Consumed indirectly by the test harness (`save_config`/`change_config`) to materialize `config/etc/*` baseline files.
- **Integration role**: Documents the fixture state that should remain unchanged when `pwunconv` fails due to lock contention.
- **Risks**: Comment-only password hints could be mistaken as active config; the “group password not in gshadow” condition may introduce extra conversion edge behavior beyond the lock failure being tested.
- **Study notes**: Verify the generated `config/etc/group` vs `config/etc/gshadow` pair to confirm exactly how this mismatch is represented in fixture files.

### `sources/base-system/shadow/tests/convtools/13_pwunconv_error_passwd_locked/pwunconv.test`
- **Purpose**: Negative test ensuring `pwunconv` fails cleanly when `/etc/passwd.lock` exists, with expected exit code and error output, and without mutating account databases.
- **Important symbols/configuration**:
  - `set -e` for fail-fast shell behavior.
  - `trap '... restore_config; rm -f /etc/passwd.lock' 0` for cleanup and failure logging on exit.
  - `status` capture from failed `pwunconv`.
  - Expected exit code check: `test "$status" = "5"`.
  - Error-text assertion: `diff -au data/pwunconv.err tmp/pwunconv.err`.
  - File integrity checks via `../../common/compare_file.pl` for `passwd/group/shadow/gshadow`.
- **Dependencies**:
  - Shared helpers: `../../common/config.sh`, `../../common/log.sh`.
  - System command under test: `pwunconv`.
  - Perl comparator script and fixture files under `config/etc/*` and `data/pwunconv.err`.
  - Write access to `/etc` and ability to create `/etc/passwd.lock`.
- **Integration role**: Part of `shadow` convtools regression suite validating lock-handling semantics and transactional safety (no partial writes on failure).
- **Risks**:
  - Operates on real `/etc/*`; relies on harness isolation to avoid host impact.
  - Hard-coded status `5` may be brittle across platform/implementation changes.
  - Trap logs `FAILURE` by default until explicitly cleared at success end; premature exits depend heavily on cleanup correctness.
- **Study notes**:
  - Inspect `common/config.sh` to confirm how `save_config/change_config/restore_config` sandbox `/etc`.
  - Cross-check `data/pwunconv.err` stability against localization or message wording changes.
  - Confirm whether `/etc/passwd.lock` semantics are consistent across target distros/tool versions.

