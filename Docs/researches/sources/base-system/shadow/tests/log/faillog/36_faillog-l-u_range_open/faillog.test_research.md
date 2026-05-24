# Research: sources/base-system/shadow/tests/log/faillog/36_faillog-l-u_range_open/faillog.test

Source group: `group-006433-addd3b938bb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/36_faillog-l-u_range_open/config.txt`
**Purpose**
- Declares test precondition data for this case: user `foo` must exist with UID `1000`.

**Important symbols/configuration**
- `user foo exists, UID 1000` is the only explicit fixture requirement.

**Dependencies**
- Depends on whatever test harness parses `config.txt` and provisions/validates users before running `faillog.test`.

**Integration role**
- Provides environment contract for the test directory `36_faillog-l-u_range_open`, ensuring UID-based range behavior can be exercised.

**Risks**
- If user `foo` is missing or has a different UID, the test semantics around `-u` UID ranges become invalid.

**Study notes**
- Minimal file, but critical: this test is UID-sensitive, not only username-sensitive.

---

### FILE: `sources/base-system/shadow/tests/log/faillog/36_faillog-l-u_range_open/faillog.test`
**Purpose**
- End-to-end shell test validating `faillog` behavior after failed logins, specifically open-ended UID range handling (`-u 1001-`) in reset/list flow.

**Important symbols/configuration**
- `set -e`: fail-fast behavior.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap '... restore_config' 0` for cleanup on exit/failure.
- Test actions:
  - Truncates `/var/log/faillog`.
  - Triggers failed logins for `foo`, `bar`, `baz` via `./login.exp`.
  - Runs `faillog -l 10 -u 1001-` (open-ended UID range).
  - Captures `faillog` output and validates:
    - user list prefix via `cut` + `diff` against `data/faillog.list`
    - lock countdown lines for `baz` (`[67]s left`) and `bar` (`[34]s left`).

**Dependencies**
- Runtime tools: `faillog`, `cut`, `diff`, `grep`, `sleep`, shell.
- Local script dependency: `login.exp`.
- Fixture dependency: `data/faillog.list` (not shown here).
- Requires permissions to write `/var/log/faillog` and invoke `login` flow.

**Integration role**
- Part of shadow’s `tests/log/faillog` suite; validates log/reset/report behavior under realistic failed authentication events and timing-sensitive lockout state.

**Risks**
- Timing fragility:
  - Uses sleeps and regex windows (`[67]s`, `[34]s`), which can flake under load/slow CI.
- Environment fragility:
  - Directly truncates `/var/log/faillog`; comment says it “will not be restored”.
- Message/command drift:
  - Echo says `faillog -l 10 -u 1000-1001`, actual command is `-u 1001-`; could confuse debugging and indicates stale text.
- Potential locale/output-format sensitivity in `faillog` parsing (`cut -c-28`, regex on exact line shape).

**Study notes**
- Test intent appears to be specifically “open range” semantics for `-u`, matching directory name `*_range_open`.
- Validation combines structural user-list comparison and dynamic countdown checks.

---

### FILE: `sources/base-system/shadow/tests/log/faillog/36_faillog-l-u_range_open/login.exp`
**Purpose**
- Helper `expect` script to create one failed login attempt for a target user.

**Important symbols/configuration**
- Argument handling:
  - 1 arg => target user from CLI
  - otherwise defaults to `foo`
- Timeout/error policy:
  - `set timeout` and `expect_after default { ... FAIL ... exit 1 }`
- Interaction flow:
  - `spawn /bin/bash`
  - send `login $user`
  - expect `Password:`
  - send wrong password `badpass`
  - expect return to `login:` prompt
  - exit cleanly.

**Dependencies**
- Requires `/usr/bin/expect`, `/bin/bash`, system `login` program, and prompt patterns matching expected strings.

**Integration role**
- Reused by `faillog.test` to reliably generate failed auth events per username without manual interaction.

**Risks**
- Prompt-matching brittleness:
  - Assumes shell prompt `# ` and `login`/`Password:` output text; may fail under different PAM/login banners or localized systems.
- Duplicate timeout setup (`timeout` and `expect_after` set twice) may be redundant and slightly unclear.
- Short timeouts can fail on slow/loaded environments.

**Study notes**
- Script is intentionally minimal and deterministic: one bad password attempt per invocation, optimized for test automation rather than broad compatibility.

