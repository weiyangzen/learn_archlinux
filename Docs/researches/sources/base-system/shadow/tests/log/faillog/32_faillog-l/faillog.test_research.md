# Research: sources/base-system/shadow/tests/log/faillog/32_faillog-l/faillog.test

Source group: `group-006417-08e527961ecd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/32_faillog-l/config.txt`

**Purpose**
- Declares a test precondition: user `foo` must exist with UID `1000`.

**Important symbols/configuration**
- Literal requirement string: `user foo exists, UID 1000`.

**Dependencies**
- Depends on test environment/user database state already containing `foo` with expected UID.

**Integration role**
- Acts as external setup contract for this test case; other scripts assume `foo` is valid for login/failure-lock checks.

**Risks**
- If UID/user differs across environments, test behavior or expected output ordering may break.
- No machine-enforced validation is shown in this file itself.

**Study notes**
- Treat this as environment metadata, not executable logic.
- Check harness code for how `config.txt` is parsed/enforced.

---

### `sources/base-system/shadow/tests/log/faillog/32_faillog-l/faillog.test`

**Purpose**
- End-to-end shell test validating `faillog -l` lock display/reporting behavior from `/var/log/faillog`.

**Important symbols/configuration**
- `set -e`: fail-fast on command errors.
- Sources shared helpers: `../../../common/config.sh`, `../../../common/log.sh`.
- Lifecycle controls: `save_config`, `change_config`, `restore_config`, `trap ...`.
- Reinitializes log file: `> /var/log/faillog`.
- Triggers failed logins via `./login.exp foo|bar|baz`.
- Executes `faillog -l 10` (comment says “reset baz”, command applies lock duration setting/report logic under test).
- Assertions:
  - `diff -au data/faillog.list tmp/faillog.list` on first 28 chars.
  - `grep "^baz .* \[[678]s left\]$"` timing-sensitive remaining lock.
  - `grep "^foo .* \[10s lock\]$"` exact lock display expectation.

**Dependencies**
- System tools: `faillog`, `cut`, `diff`, `grep`, shell utilities.
- Writable `/var/log/faillog` and privileges to manipulate/inspect it.
- Expect script `login.exp`.
- Golden file `data/faillog.list`.
- Shared test framework scripts in `tests/common/`.

**Integration role**
- Validates CLI output formatting + lock countdown semantics after synthetic failed logins.
- Fits into Shadow’s log/faillog regression suite as a behavior/output guard.

**Risks**
- Time-based flakiness (`sleep 2`, expecting `[678]s left`).
- Locale/output-format sensitivity (regex and fixed-width `cut -c-28`).
- Environment coupling: real `login` prompt text and privilege requirements.
- Destructive side effect warning: `/var/log/faillog` “will not be restored” by script comment.

**Study notes**
- For failures, inspect `tmp/faillog.out` before cleanup.
- Verify whether `faillog -l 10` semantics are global/reporting vs specific-user reset in this suite context.
- If porting to CI containers, ensure PAM/login stack behaves like expected prompts.

---

### `sources/base-system/shadow/tests/log/faillog/32_faillog-l/login.exp`

**Purpose**
- Automates one failed `login` attempt for a target user to generate faillog entries.

**Important symbols/configuration**
- Argument handling: uses first argv as `user`, defaults to `"foo"`.
- Timeout/error handling via `expect_after default { ... FAIL ... exit 1 }`.
- Interaction flow:
  - `spawn /bin/bash`
  - run `login $user`
  - wait for `Password: `
  - send `badpass`
  - expect return to `login: `
  - exit shell/session

**Dependencies**
- `expect` runtime (`#!/usr/bin/expect`).
- Interactive `/bin/bash` and `login` command with expected prompt strings.
- PAM/login behavior that allows scripted failed-attempt logging.

**Integration role**
- Reusable helper invoked by `faillog.test` for multiple users (`foo`, `bar`, `baz`) to seed failure data quickly.

**Risks**
- Prompt-string brittleness (`"# "`, `"Password: "`, `"login: "` may vary by distro/config).
- Duplicate timeout setup may be accidental/no-op redundancy.
- Very short timeout can fail on slower systems.

**Study notes**
- If test becomes flaky, first adjust prompt patterns/timeouts here.
- Consider anchoring on more robust prompt regexes if cross-environment portability is required.

