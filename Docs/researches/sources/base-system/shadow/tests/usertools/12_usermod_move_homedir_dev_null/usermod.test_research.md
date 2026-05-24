# Research: sources/base-system/shadow/tests/usertools/12_usermod_move_homedir_dev_null/usermod.test

Source group: `group-007354-387e4ab95428`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/12_usermod_move_homedir_dev_null/config.txt`

**Purpose**
- Defines the test fixture condition: user `foo` has home directory `/dev/null` (a character device, not a directory).

**Important Symbols / Configuration**
- `foo`
- Home path: `/dev/null`

**Dependencies**
- Consumed by the test harness/config setup logic (via shared test framework files) to prepare `/etc/passwd` state before running `usermod`.

**Integration Role**
- Provides the core precondition for the regression/behavior test: moving a “home directory” that is actually a device node should fail safely.

**Risks**
- Requires an environment where `/dev/null` exists and is a character device.
- If fixture application is incorrect, test semantics collapse (it may no longer test non-directory handling).

**Study Notes**
- This single-line config is the key trigger for the negative path in `usermod -m -d ...`.
- It is intentionally minimal; behavior validation is in `usermod.test`.

---

### FILE: `sources/base-system/shadow/tests/usertools/12_usermod_move_homedir_dev_null/usermod.test`

**Purpose**
- Verifies `usermod` does **not** move/remove a non-directory home (`/dev/null`) when called with `-m -d`, and returns the expected failure behavior.

**Important Symbols / Configuration**
- Command under test: `usermod -m -d /home/foo2 foo`
- Expected exit status: `12`
- Expected stderr fixture: `data/usermod.err`
- Test framework hooks:
  - `. ../../common/config.sh`
  - `. ../../common/log.sh`
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Safety/assertion checks:
  - `/etc/{passwd,group,shadow,gshadow}` unchanged (via `compare_file.pl`)
  - `/dev/null` still exists and is char device (`test -c /dev/null`)
  - target `/home/foo2` does not exist (`test ! -e /home/foo2`)

**Dependencies**
- Shell test runtime (`/bin/sh`, `set -e`)
- Shadow test common scripts and comparison utility
- Fixture files in `data/` and `config/etc/`
- Writable temp path `tmp/usermod.err`

**Integration Role**
- Negative-path regression test for `usermod` home-move logic in shadow’s usertools test suite.
- Confirms failure is clean: no account database mutation, no device deletion, no unintended target creation.

**Risks**
- Hard-coded numeric status (`12`) may be brittle if error-code mapping changes.
- Assumes deterministic stderr text (diff against fixture can fail on wording/localization changes).
- Relies on privileged/system-like test environment touching `/etc/*` and checking `/dev/null`.

**Study Notes**
- The `trap ... restore_config` pattern ensures config rollback even on failure.
- `&& exit 1 || { status=$?; }` explicitly enforces that success is a test failure and captures the real failing status.
- Test intent is conservative safety: reject operation rather than attempting to “fix” non-directory home entries.

