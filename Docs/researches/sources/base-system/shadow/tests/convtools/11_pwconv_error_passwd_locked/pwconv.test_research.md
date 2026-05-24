# Research: sources/base-system/shadow/tests/convtools/11_pwconv_error_passwd_locked/pwconv.test

Source group: `group-005058-f4469daccf8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/convtools/11_pwconv_error_passwd_locked/config.txt`

**Purpose**
- Defines test fixture intent for a `pwconv` failure-path case where `/etc/passwd` is locked.
- Documents credential assumptions for fixture accounts and a group-state edge condition.

**Important symbols / configuration**
- Comments indicate expected fixture users/passwords:
  - `root` / `rootF00barbaz`
  - `myuser` / `myuserF00barbaz`
- Key scenario line: `group foo with a password, not in gshadow`.
  - This implies a deliberate passwd/group/gshadow inconsistency to preserve or validate conversion behavior under failure.

**Dependencies**
- Consumed indirectly by shared test harness setup (`change_config`/fixture staging) in the sibling shell test.
- Relies on surrounding `config/etc/*` fixture files (not shown here).

**Integration role**
- Serves as human-readable scenario metadata for the test case directory.
- Helps explain why group/shadow files must remain unchanged after the forced `pwconv` failure.

**Risks**
- Comments can drift from actual fixture file contents, causing misleading test intent.
- Password strings in plain text (even for tests) can be copied into non-test contexts if hygiene is weak.

**Study notes**
- Verify whether “group foo … not in gshadow” is required for this specific lock-error test or inherited from a broader fixture template.
- Cross-check with `config/etc/group` and `config/etc/gshadow` to ensure the documented mismatch is real.

---

### FILE: `sources/base-system/shadow/tests/convtools/11_pwconv_error_passwd_locked/pwconv.test`

**Purpose**
- Validates that `pwconv` fails correctly when `/etc/passwd` is locked (`/etc/passwd.lock` exists).
- Asserts both:
  - precise exit status (`5`)
  - expected stderr error message
  - no mutation of passwd/group/shadow/gshadow files.

**Important symbols / configuration**
- `set -e`: abort-on-error baseline; script uses explicit `|| { status=$?; }` to capture expected failure.
- Shared harness imports:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure trap:
  - `trap '... restore_config; rm -f /etc/passwd.lock' 0`
  - Ensures cleanup + failure logging on premature exit.
- Assertions:
  - `test "$status" = "5"`
  - `diff -au data/pwconv.err tmp/pwconv.err`
  - `compare_file.pl` checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Runtime tools: `pwconv`, `diff`, `touch`, `rm`, POSIX shell.
- Repository helpers: `compare_file.pl`, common shell libs.
- Test data paths: `data/pwconv.err`, `config/etc/*`, `tmp/`.

**Integration role**
- Part of `shadow` conversion-tools regression suite.
- Guards a critical error-handling contract: lock contention must fail predictably and atomically (no partial writes).

**Risks**
- Uses real absolute paths (`/etc/*`), so safe execution depends on harness isolation/chroot/container; unsafe on host without sandboxing.
- Exit code `5` is contract-sensitive; upstream behavioral changes could cause brittle failures.
- Error text diff is exact-match; localization/message wording changes can break test without semantic regression.
- Requires reliable cleanup of `/etc/passwd.lock`; trap mitigates but abrupt external termination could still leak state.

**Study notes**
- Confirm from `pwconv` source/docs what exit code `5` formally represents.
- Check whether message matching should be pattern-based instead of full diff for portability.
- Review neighboring `convtools` tests for consistent lock-file handling patterns and shared assumptions.

