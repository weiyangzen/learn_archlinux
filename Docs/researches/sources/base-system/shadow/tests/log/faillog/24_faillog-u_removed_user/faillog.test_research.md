# Research: sources/base-system/shadow/tests/log/faillog/24_faillog-u_removed_user/faillog.test

Source group: `group-006385-3552e19dcb64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/faillog/24_faillog-u_removed_user/config.txt`

**Purpose**
- Declares precondition for the test scenario: user `foo` must exist with UID `1000`.

**Important symbols/configuration**
- `user foo exists, UID 1000`: fixture requirement consumed by the test harness/setup logic.

**Dependencies**
- External to this file: whatever test framework component parses `config.txt` and provisions/verifies accounts.

**Integration role**
- Provides baseline identity state before `faillog.test` manipulates login failures and account records.

**Risks**
- If fixture parsing/provisioning differs across environments, the test may fail before reaching the core `faillog` behavior.
- File only mentions `foo`; other users used by the test (`bar`, `baz`) are assumed to exist via broader test setup.

**Study notes**
- Treat this as declarative test metadata, not executable logic.
- Verify how `config.txt` is interpreted in `tests/common/*` when tracing failures.

---

## `sources/base-system/shadow/tests/log/faillog/24_faillog-u_removed_user/faillog.test`

**Purpose**
- Validates `faillog` behavior when querying logs for a UID whose user entry was removed from `/etc/passwd` and `/etc/shadow`.
- Confirms output listing remains correct after account deletion.

**Important symbols/configuration**
- `set -e`: fail fast on command errors.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
- Trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup/status on early exit.
- Reinitializes `/var/log/faillog` to empty.
- Triggers failed logins via `./login.exp foo|bar|baz`.
- Removes `bar` entries with:
  - `sed -e '/^bar:/d' -i /etc/passwd`
  - `sed -e '/^bar:/d' -i /etc/shadow`
- Core check: `faillog -a -u 1001 > tmp/faillog.out`
- Assertion: compares normalized output (`cut -c-28`) against golden file `data/faillog.list`.

**Dependencies**
- System tools: `faillog`, `sed`, `cut`, `diff`, shell utilities.
- Writable system files: `/var/log/faillog`, `/etc/passwd`, `/etc/shadow`.
- Expect script: `login.exp`.
- Expected-data artifact: `data/faillog.list`.
- Shared test infrastructure under `tests/common/`.

**Integration role**
- Regression test in shadow’s logging test suite, focused on robustness when user database entries are removed but faillog records remain.

**Risks**
- High environment sensitivity: directly edits real `/etc/passwd` and `/etc/shadow` unless isolated (container/chroot).
- Assumes root/privileged execution and `login` behavior availability.
- `cut -c-28` makes comparison format-fragile if output layout changes.
- `faillog -u 1001` semantics depend on UID mapping; test intent implies removed user had UID 1001.

**Study notes**
- When debugging failures, inspect `tmp/faillog.out` before cleanup.
- Confirm harness isolation guarantees before running manually.
- Golden-file comparison is intentionally coarse (first 28 chars), so some column changes may be ignored.

---

## `sources/base-system/shadow/tests/log/faillog/24_faillog-u_removed_user/login.exp`

**Purpose**
- Generates a controlled failed login attempt for a specified user to create/update faillog entries.

**Important symbols/configuration**
- Accepts optional username argument; defaults to `foo`.
- `expect_after default { ... exit 1 }`: global failure handler.
- Spawns `/bin/bash`, then runs `login <user>`.
- Waits for `Password:`, sends `badpass`, expects return to `login:` prompt.
- Emits trace line: `# password 'badpass' sent`.

**Dependencies**
- `expect` interpreter.
- Interactive `login` command available in shell context.
- Prompt assumptions: expects root shell prompt `# ` and login prompts matching exact strings.

**Integration role**
- Helper driver called by `faillog.test` to create three failed attempts (`foo`, `bar`, `baz`) before account deletion and verification.

**Risks**
- Prompt matching is brittle (`expect "# "`); nonstandard shell prompts can break it.
- Timeout values (`2` then `5`) may be tight on slow CI systems.
- Relies on deterministic `login` prompt text (`Password:`, `login:`).

**Study notes**
- If flaky, first suspects are prompt mismatch and timing.
- This script’s sole purpose is failure-path stimulation; it does not assert policy details itself.

