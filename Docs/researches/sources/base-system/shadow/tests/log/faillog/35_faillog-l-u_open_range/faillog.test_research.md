# Research: sources/base-system/shadow/tests/log/faillog/35_faillog-l-u_open_range/faillog.test

Source group: `group-006429-be3417a83ba6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — `sources/base-system/shadow/tests/log/faillog/35_faillog-l-u_open_range/config.txt`

**Purpose**
- Declares a prerequisite test fixture: user `foo` must exist with UID `1000`.

**Important symbols / configuration**
- `user foo exists, UID 1000`: minimal environment contract consumed by the test harness.

**Dependencies**
- Depends on whatever common test setup parser reads `config.txt` and ensures/validates local accounts.

**Integration role**
- Anchors deterministic expectations in `faillog.test` (especially checks that `foo` appears with a lock state).

**Risks**
- If UID/user mapping differs on target system, assertions in `faillog.test` can fail for environmental reasons rather than regressions.

**Study notes**
- Treat this as required precondition metadata, not executable logic.

---

## `faillog.test` — `sources/base-system/shadow/tests/log/faillog/35_faillog-l-u_open_range/faillog.test`

**Purpose**
- End-to-end shell test for `faillog` behavior with `-l` + `-u` using an open UID range form (`-u -1001`), then validates resulting output/lock timing.

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- Sources shared harness:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap '...FAILURE...restore_config' 0`
- Log reset:
  - `> /var/log/faillog` (explicitly creates empty file; comment says it will not be restored).
- Login failure generation:
  - `./login.exp foo`, `./login.exp bar`, `./login.exp baz`
- Core command under test:
  - `faillog -l 10 -u -1001`
- Assertions:
  - Structural user list compare via `cut -c-28` + `diff` against `data/faillog.list`
  - `bar` must show `[2|3|4|5]s left`
  - `foo` must show `[10s lock]`

**Dependencies**
- Runtime tools: `faillog`, `cut`, `diff`, `grep`, `sleep`, shell utilities.
- Expect script sidecar: `login.exp`.
- Writable `/var/log/faillog` and permissions to invoke `login`.
- Existing expected-output fixture: `data/faillog.list`.

**Integration role**
- Regression coverage for faillog lock/report semantics after multiple failed logins and a range-scoped reset/lock action.

**Risks**
- Timing-sensitive assertion (`[2345]s left`) is brittle under load/slow CI.
- Relies on real system auth/log paths (`/var/log/faillog`), so host policy/container differences can break test isolation.
- Comment says faillog file “will not be restored”; potential cross-test contamination if harness isolation is weak.
- String-format assertions are locale/output-format sensitive.

**Study notes**
- The test validates both content ordering/presence and dynamic lock countdown text, so failures may be semantic or purely formatting/timing.

---

## `login.exp` — `sources/base-system/shadow/tests/log/faillog/35_faillog-l-u_open_range/login.exp`

**Purpose**
- Generates a single failed login attempt for a specified user via interactive `login`, to create faillog entries.

**Important symbols / configuration**
- User selection:
  - `if {$argc == 1} ... else "foo"`
- Timeouts and failure handling:
  - `set timeout 2` then `set timeout 5` (second overrides first)
  - `expect_after default { ... FAIL ... exit 1 }`
- Interaction flow:
  - `spawn /bin/bash`
  - `send "login $user\r"`
  - wait `Password:`, send `badpass`
  - expect return to `login:`
  - `send "exit\r"` then `exit 0`

**Dependencies**
- `expect` runtime (`#!/usr/bin/expect`), `/bin/bash`, system `login` command/prompt behavior.

**Integration role**
- Reusable failure injector called by `faillog.test` for `foo`, `bar`, `baz` to populate `/var/log/faillog`.

**Risks**
- Prompt matching is fragile (`# ` shell prompt, exact `Password: ` and `login: ` text).
- Locale/PAM/login banner differences can cause false negatives.
- Duplicate timeout setup suggests minor maintenance drift/confusion.

**Study notes**
- This script is intentionally narrow: one bad password per invocation, optimized for deterministic faillog entry creation rather than full auth-path coverage.

