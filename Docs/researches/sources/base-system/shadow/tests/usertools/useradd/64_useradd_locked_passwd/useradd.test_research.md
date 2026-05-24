# Research: sources/base-system/shadow/tests/usertools/useradd/64_useradd_locked_passwd/useradd.test

Source group: `group-007949-831163f69db0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/64_useradd_locked_passwd/config.txt`

- **Purpose**: No content is present in the provided file snippet.
- **Important symbols/configuration**: None visible.
- **Dependencies**: None visible from this file alone.
- **Integration role**: Likely a placeholder or optional per-test config artifact in this test directory, but no active role can be confirmed from the provided content.
- **Risks**: Empty config can be ambiguous during maintenance (unclear whether intentionally empty or incomplete).
- **Study notes**: Confirm in repo history whether this file is intentionally blank and whether test tooling expects its existence.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/64_useradd_locked_passwd/useradd.test`

- **Purpose**: Verifies `useradd` behavior when `/etc/passwd` is locked (`/etc/passwd.lock` exists). It expects user creation to fail cleanly and system account databases to remain unchanged.
- **Important symbols/configuration**:
  - `set -e`: fail fast on unhandled command errors.
  - `. ../../../common/config.sh` and `. ../../../common/log.sh`: imports shared test harness helpers.
  - `save_config`, `change_config`, `restore_config`: snapshot/modify/restore test environment.
  - `trap '... restore_config; rm -f /etc/passwd.lock' 0`: cleanup and failure logging on exit unless cleared.
  - `useradd foo 2>tmp/useradd.err && exit 1 || { status=$?; }`: captures expected failure status.
  - `test "$status" = "1"`: asserts expected exit code.
  - `diff -au data/useradd.err tmp/useradd.err`: validates error output text.
  - `compare_file.pl ... /etc/{passwd,group,shadow,gshadow}`: asserts no database mutation.
- **Dependencies**:
  - Shadow test common scripts under `tests/common/`.
  - `useradd` binary and writable test-controlled `/etc/*` files.
  - `diff`, `touch`, shell utilities, and Perl compare helper.
  - Expected error fixture at `data/useradd.err`.
- **Integration role**: Negative-path regression test in Shadow’s user tools suite; ensures locking semantics prevent account writes and report correct diagnostics.
- **Risks**:
  - Test is tightly coupled to exact stderr text (`diff` against fixture), so message wording/localization changes can cause failures.
  - Uses real `/etc/passwd.lock` path; relies on harness isolation to avoid host contamination.
  - Exit code assumption (`1`) may be implementation-specific across versions.
- **Study notes**:
  - Good pattern for lock-handling tests: induce lock, assert failure code/message, then verify all account DB files unchanged.
  - Cleanup robustness is strong (trap removes lock and restores config), reducing flaky state leakage.

