# Research: sources/base-system/shadow/tests/failures/grpunconv/03_grpunconv_open_gshadow_failure/grpunconv.test

Source group: `group-005365-ebfa2dd7a56a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/grpunconv/03_grpunconv_open_gshadow_failure/config.txt`
- **Purpose:** Minimal fixture content for a test scenario; defines a single group entry (`foo`, GID `1000`).
- **Important symbols/configuration:** One line, `group foo, GID 1000`; likely used to seed expected `/etc/group` state through the shared `change_config`/fixture machinery.
- **Dependencies:** Indirectly consumed by the test harness (not by itself executable).
- **Integration role:** Supports a failure-path test for `grpunconv` by providing deterministic group data before command execution.
- **Risks:** Very small fixture may not cover edge cases (multiple groups, special group passwords, unusual IDs).
- **Study notes:** Treat this as baseline test data, not logic; behavior comes from the shell test and common helper scripts.

### FILE: `sources/base-system/shadow/tests/failures/grpunconv/03_grpunconv_open_gshadow_failure/grpunconv.test`
- **Purpose:** Verifies `grpunconv` fails cleanly when `/etc/gshadow` cannot be opened, and confirms no account database files are modified.
- **Important symbols/configuration:**
  - `set -e` for fail-fast shell behavior.
  - Sources shared helpers: `../../../common/config.sh`, `../../../common/log.sh`.
  - Failure injection: `LD_PRELOAD=../../../common/open_RDONLY_failure.so` with `FAILURE_PATH=/etc/gshadow`.
  - Captures stderr to `tmp/grpunconv.err`; asserts exit status equals `1`.
  - Exact stderr check via `diff -au data/grpunconv.err tmp/grpunconv.err`.
  - Integrity checks via `../../../common/compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
  - Cleanup/recovery: `save_config`, `restore_config`, and `trap` that logs `FAILURE` unless cleared.
- **Dependencies:** `grpunconv` binary, preload fault-injection `.so`, common test shell helpers, Perl compare script, fixture files under `config/etc/*` and `data/grpunconv.err`.
- **Integration role:** Negative test in the `shadow` failure suite; enforces regression protection for error handling and transactional safety on group/shadow conversion.
- **Risks:**
  - Brittle to exact stderr text changes (localization/message wording may break diff).
  - Assumes stable exit code `1` for this failure mode.
  - Depends on test environment allowing controlled manipulation/comparison of `/etc/*` (likely sandbox/chroot harness-dependent).
- **Study notes:** Core verification pattern is “inject open failure -> assert error code/message -> assert zero file mutation,” which is reusable across other failure-path tests.

