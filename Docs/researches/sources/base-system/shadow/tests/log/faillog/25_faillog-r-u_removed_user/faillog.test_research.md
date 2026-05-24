# Research: sources/base-system/shadow/tests/log/faillog/25_faillog-r-u_removed_user/faillog.test

Source group: `group-006389-a77985552df7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/25_faillog-r-u_removed_user/config.txt`

**Purpose**
- Declares test precondition: user `foo` must exist with UID `1000`.

**Important symbols / configuration**
- `foo` and `UID 1000` are hard requirements for the test path (`faillog -u 1000`).

**Dependencies**
- Depends on system account state matching this file.

**Integration role**
- Serves as environment contract for the corresponding test scripts.

**Risks**
- If `foo` is missing or has different UID, test intent breaks or gives false failures.

**Study notes**
- This file is minimal but critical: it ties semantic user identity (`foo`) to numeric target (`1000`).

---

## FILE: `sources/base-system/shadow/tests/log/faillog/25_faillog-r-u_removed_user/faillog.test`

**Purpose**
- Validates `faillog -r -u 1000` behavior when the user entry is removed from `/etc/passwd` and `/etc/shadow`, then restored.

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- Shared helpers: `../../../common/config.sh`, `../../../common/log.sh`.
- Lifecycle controls: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`, `trap`.
- Key commands:
  - `> /var/log/faillog` to reset log file.
  - `./login.exp foo` to generate a failed login event.
  - `sed '/^foo:/d'` on passwd/shadow to simulate removed user.
  - `faillog -r -u 1000` target operation.
  - `faillog -a > tmp/faillog.out` and `diff` against `data/faillog.list`.

**Dependencies**
- Requires root-level file/system mutation (`/etc/passwd`, `/etc/shadow`, `/var/log/faillog`).
- Requires `faillog`, `sed`, `diff`, shell tools, and `expect` script (`login.exp`).
- Assumes baseline fixture `data/faillog.list` exists and matches expected output format (`cut -c-28`).

**Integration role**
- Regression test in shadow logging suite for account-removal edge case around UID-targeted faillog reset.

**Risks**
- High system impact if run outside isolated test environment (edits auth DB and faillog file).
- Fragile output parsing: fixed-width truncation (`cut -c-28`) can fail with format/localization changes.
- `trap` restores config, but `/var/log/faillog` is explicitly not restored.
- Brief account deletion window could interfere with concurrent auth/account operations.

**Study notes**
- Test asserts behavior by end-state listing, not direct binary record inspection.
- Sequence is intentional: create failure record first, remove account metadata second, run UID-based reset third.

---

## FILE: `sources/base-system/shadow/tests/log/faillog/25_faillog-r-u_removed_user/login.exp`

**Purpose**
- Generates a failed login attempt for a target user to create faillog data.

**Important symbols / configuration**
- Argument handling: optional username, default `foo`.
- `expect_after default { ... exit 1 }`: global timeout/error fail path.
- Interaction flow:
  - Spawn `/bin/bash`.
  - Run `login $user`.
  - Send password `badpass`.
  - Expect return to `login:` prompt, then exit.

**Dependencies**
- Requires `expect` interpreter and `login` command behavior matching expected prompts (`Password:`, `login:`).
- Depends on shell prompt expectation `"# "` after spawning bash.

**Integration role**
- Fixture generator for `faillog.test`; provides deterministic failed-auth event before record cleanup checks.

**Risks**
- Prompt-string brittleness across distros/configurations (`# `, login prompt text).
- Tight timeouts (`2` then `5`) can cause flaky failures on slow systems.

**Study notes**
- Script intentionally uses a bad password and only needs one failed attempt, not successful authentication.
- Emits explicit diagnostic line (`# password 'badpass' sent`) for troubleshooting test runs.

