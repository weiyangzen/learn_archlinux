# Research: sources/base-system/shadow/tests/newusers/31_create_user_error_invalid_GID/newusers.test

Source group: `group-006711-bd3b8f7ac8ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/31_create_user_error_invalid_GID/config.txt`

### Purpose
Empty per-test config fixture. It likely signals that this case uses default test harness configuration, with no extra setup overrides for `newusers`.

### Important symbols / configuration
- No key/value content.
- Acts as a placeholder artifact under the test case directory.

### Dependencies
- Indirectly depends on harness behavior in `../../common/config.sh` (how `change_config`/`save_config` consume `config.txt`).

### Integration role
- Keeps this test structurally consistent with other cases that may define config content.
- May be required by generic harness logic that expects a `config.txt` in each test directory.

### Risks
- If harness assumes non-empty config semantics, blank content could be interpreted differently across versions.
- Empty file intent is implicit; easy to misread as accidental.

### Study notes
- Confirm in `config.sh` whether empty `config.txt` is explicitly supported and how it is parsed.

---

## `sources/base-system/shadow/tests/newusers/31_create_user_error_invalid_GID/newusers.test`

### Purpose
Negative test verifying `newusers` fails when input contains an invalid GID, and that no account database files are modified.

### Important symbols / configuration
- Shell strict mode: `set -e`.
- Harness imports:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle/harness calls:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core assertions:
  - `newusers data/newusers.list` must fail.
  - Exit status must be `1`.
  - Stderr must exactly match `data/newusers.err` (`diff -au`).
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match baseline `config/etc/*` via `../../common/compare_file.pl`.

### Dependencies
- Runtime tool: `newusers`.
- Fixture files: `data/newusers.list`, `data/newusers.err`, `config/etc/{passwd,group,shadow,gshadow}`.
- Utility script: `../../common/compare_file.pl`.
- Writable temp path: `tmp/newusers.err`.

### Integration role
- Guards transactional safety: invalid input should abort user creation and preserve all auth/account files.
- Validates both behavior contract (exit code/message) and side-effect contract (no persistent state changes).

### Risks
- Exact stderr diff is brittle to upstream message wording, localization, or formatting changes.
- Hard-coded expected status `1` may fail if implementation changes error code policy.
- Test relies on cleanup/trap correctness; partial failures could leave environment altered if harness functions regress.

### Study notes
- Check neighboring `newusers` negative tests for standardized status/message patterns.
- Verify whether stderr matching is intended to be strict text equality across locales/build options.

