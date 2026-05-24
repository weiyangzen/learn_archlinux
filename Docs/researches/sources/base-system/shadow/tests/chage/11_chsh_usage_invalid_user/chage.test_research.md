# Research: sources/base-system/shadow/tests/chage/11_chsh_usage_invalid_user/chage.test

Source group: `group-004578-f4115e3bc773`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/11_chsh_usage_invalid_user/chage.test`

**Purpose**
- Regression/behavior test for `chage` when invoked with an invalid username (`foo`), verifying:
  - non-zero exit behavior (expected `1`)
  - exact stderr usage/error output against golden file
  - no mutation of account databases (`/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`)

**Important symbols / configuration**
- `set -e`: fail fast on unexpected command failures.
- `. ../../common/config.sh`, `. ../../common/log.sh`: imports test harness helpers.
- `save_config`, `change_config`, `restore_config`: sandbox/fixture lifecycle for account files.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup on exit unless cleared.
- Status capture pattern:
  - `chage -I 12 foo 2>tmp/usage.out && exit 1 || { status=$?; }`
  - Enforces failure expectation and captures actual exit code.
- Output oracle:
  - `diff -au data/usage.out tmp/usage.out`

**Dependencies**
- Shell + `chage`, `diff`, `cat`, `test`, `rm`.
- Project test utilities:
  - `../../common/config.sh`
  - `../../common/log.sh`
  - `../../common/compare_file.pl`
- Expected artifact: `data/usage.out`.
- Writable temp path: `tmp/usage.out`.

**Integration role**
- Part of the Shadow test suite for `chage` CLI error handling.
- Confirms both UX contract (usage text) and safety contract (no side effects on auth DB files).

**Risks / fragility**
- Exact `diff` on usage text is brittle across localization/version/message formatting changes.
- Test directory name includes `chsh` while script tests `chage` (likely naming inconsistency/copy-paste artifact).
- Assumes deterministic stderr and fixture-controlled `/etc/*` behavior via harness.

**Study notes**
- This test emphasizes “failed command must be non-destructive” verification, not just return code.
- The `set -e` + `&& exit 1 || status=$?` idiom is key to asserting expected failure cleanly.

---

### FILE: `sources/base-system/shadow/tests/chage/11_chsh_usage_invalid_user/config.txt`

**Purpose**
- Per-test configuration override file; currently empty.

**Important symbols / configuration**
- No entries; implies default behavior from shared harness config.

**Dependencies**
- Consumed indirectly by common test framework if it supports per-test config files.

**Integration role**
- Placeholder hook for future test-specific config without changing harness scripts.

**Risks / fragility**
- None in current empty state.

**Study notes**
- Empty `config.txt` suggests this case relies entirely on standard fixture setup from `../../common/config.sh`.

