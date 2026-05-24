# Research: sources/base-system/shadow/tests/log/faillog/34_faillog-l-u_range/faillog.test

Source group: `group-006425-bd7a87e0482c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/34_faillog-l-u_range/config.txt`
**Purpose**
- Declares a test precondition: user `foo` must exist with UID `1000`.

**Important symbols/config**
- `UID 1000` is critical because the test later runs `faillog -u 1000-1001`.

**Dependencies**
- Consumed by the surrounding shadow test harness (exact parser not shown here).

**Integration role**
- Provides fixture metadata so the range-based `faillog` behavior can be validated deterministically.

**Risks**
- If local UID assignments differ, the `-u 1000-1001` assertions can become invalid/flaky.

**Study notes**
- This file is intentionally minimal: it anchors identity assumptions for the test case.

---

### `sources/base-system/shadow/tests/log/faillog/34_faillog-l-u_range/faillog.test`
**Purpose**
- End-to-end shell test validating `faillog` reporting plus range-limited lock/reset behavior via `faillog -l 10 -u 1000-1001`.

**Important symbols/config**
- Harness hooks: `. ../../../common/config.sh`, `. ../../../common/log.sh`, `save_config`, `change_config`, `restore_config`, `log_start/log_status`.
- Failure trap: `trap '...FAILURE...restore_config' 0`.
- State setup: truncates `/var/log/faillog` (`> /var/log/faillog`).
- Stimulus: runs `./login.exp` for `foo`, `bar`, `baz`.
- Action under test: `faillog -l 10 -u 1000-1001`.
- Assertions:
  - `faillog` output user list via `cut -c-28` + `diff` against `data/faillog.list`.
  - `bar` line matches `\[ [345]s left \]`.
  - `foo` line matches `\[10s lock\]`.

**Dependencies**
- POSIX shell utilities (`cut`, `diff`, `grep`, `sleep`, `cat`).
- `faillog` binary and writable `/var/log/faillog`.
- `login.exp` helper and fixture file `data/faillog.list`.

**Integration role**
- Regression coverage for CLI flags `-l` and `-u` together, including output formatting and user-selection semantics.

**Risks**
- Timing sensitivity: `[345]s left` depends on execution speed and `sleep 2`.
- Output-format coupling: fixed-column `cut -c-28` and exact English regexes are brittle to format/localization changes.
- Environment coupling: truncating `/var/log/faillog` can be risky outside isolated test environments.

**Study notes**
- The script distinguishes “who is affected by range lock” (`foo`) from “who still shows countdown” (`bar`), which helps validate selective UID-range application.

---

### `sources/base-system/shadow/tests/log/faillog/34_faillog-l-u_range/login.exp`
**Purpose**
- Generates a controlled failed login attempt for a chosen user to create/update faillog entries.

**Important symbols/config**
- User argument handling: defaults to `foo` if no arg.
- Robust-fail behavior: `expect_after default { ... FAIL ... exit 1 }`.
- Interaction flow:
  - `spawn /bin/bash`
  - wait for `# ` prompt
  - `login <user>`
  - send bad password `badpass`
  - expect return to `login: `
  - exit cleanly.

**Dependencies**
- `expect` runtime.
- Interactive `login` command behavior and specific prompts (`Password:`, `login: `).

**Integration role**
- Test helper invoked multiple times by `faillog.test` to seed lock/failure state for different users.

**Risks**
- Highly prompt/locale dependent (`# `, `Password:`, `login: `).
- Timeout-sensitive (`set timeout 2` then `5`) and can fail on slow systems.
- Assumes shell prompt/root context suitable for invoking `login` in this way.

**Study notes**
- This helper intentionally does only one bad attempt per invocation, letting the shell test compose multi-user scenarios explicitly.

