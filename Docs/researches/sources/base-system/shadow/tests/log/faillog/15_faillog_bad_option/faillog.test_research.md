# Research: sources/base-system/shadow/tests/log/faillog/15_faillog_bad_option/faillog.test

Source group: `group-006352-d49e585dcbf0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/15_faillog_bad_option/config.txt`

**Purpose**
- Documents the synthetic account/group state expected by this test fixture set.
- Provides human-readable setup assumptions for shadow/group-related files during test runs.

**Important symbols / configuration**
- Commented password hints:
  - `root` password: `rootF00barbaz`
  - `myuser` password: `myuserF00barbaz`
- User/group topology notes for `foo`, including intentionally split membership/admin data across:
  - `/etc/group` only
  - `/etc/gshadow` only
  - both files

**Dependencies**
- Not executable itself; consumed indirectly by shared test harness/config tooling (`common/config.sh` and related setup/restore helpers in the test suite).
- Relies on shadow test environment conventions for generating `/etc/group` and `/etc/gshadow` states.

**Integration role**
- Acts as fixture metadata for reproducible account/group state while testing `faillog` behavior.
- Supports broader log/faillog test consistency, even though this specific test focuses on CLI option handling.

**Risks**
- Divergence risk if actual generated config no longer matches this documentation.
- Fixture complexity (group entries split across files) can obscure whether failures are option-parsing vs environment/setup issues.

**Study notes**
- This file is best read as scenario documentation, not assertions.
- The unusual split-group cases are likely shared across neighboring tests and may be intended to stress NSS/shadow parsing in other cases.

---

### FILE: `sources/base-system/shadow/tests/log/faillog/15_faillog_bad_option/faillog.test`

**Purpose**
- Validates that `faillog` with an invalid option (`-Z`) fails correctly, returns exit status `2`, and emits the expected usage text.

**Important symbols / configuration**
- `set -e`: abort on unhandled command failures.
- `log_start`, `log_status`: standardized test logging.
- `save_config` / `change_config` / `restore_config`: environment snapshot and rollback.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: fail-safe cleanup/status on exit.
- Captures stderr to `tmp/usage.out` from `faillog -Z`.
- Compares output with golden file via `diff -au data/usage.out tmp/usage.out`.

**Dependencies**
- Shell runtime (`/bin/sh`) and core utils: `dirname`, `cat`, `diff`, `rm`, `test`.
- Shadow test harness scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- `faillog` binary under test.
- Expected output artifact: `data/usage.out`.

**Integration role**
- Negative CLI-parsing regression test within shadow’s faillog test matrix.
- Guards contract for invalid-argument handling: status code + stderr format/content.

**Risks**
- Output brittleness: strict diff on usage text may fail on harmless wording/format changes (localization, version-specific help formatting).
- Exit-status contract assumption (`2`) is explicit; any intentional upstream change breaks test.
- Uses relative paths and temp file conventions; sensitive to harness directory/layout integrity.

**Study notes**
- The construct `faillog -Z ... && exit 1 || { status=$?; }` intentionally captures non-zero status while forcing failure if command unexpectedly succeeds.
- Test isolates stderr (`2>tmp/usage.out`), implying usage is expected on stderr, not stdout.
- Cleanup is explicit and robust: both trap-based and normal-path restore/trap reset are present.

