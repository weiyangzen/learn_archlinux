# Research: sources/base-system/shadow/tests/usertools/usermod/40_usermod-u_reset_new_lastlog_entry/usermod.test

Source group: `group-008170-ac3034aac3c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/usermod/40_usermod-u_reset_new_lastlog_entry/config.txt`

**Purpose**
- Declares test precondition: user `foo` must exist with UID `1000`.

**Important symbols/configuration**
- `user foo exists, UID 1000`: drives later UID reuse scenario (`usermod -u 1000 bar`).

**Dependencies**
- Consumed by the test harness/setup logic (not shown here) that materializes users before test execution.

**Integration role**
- Anchors the whole test case’s state model: create lastlog entry for `foo`, then delete `foo`, then reassign same UID to `bar`.

**Risks**
- If harness does not enforce this exactly, assertions about lastlog behavior become invalid or flaky.

**Study notes**
- This file is purely declarative test fixture input; behavior is determined by surrounding common test framework.

---

## `sources/base-system/shadow/tests/usertools/usermod/40_usermod-u_reset_new_lastlog_entry/login.exp`

**Purpose**
- Performs a scripted login as `foo` to create/populate a lastlog entry before UID reassignment checks.

**Important symbols/configuration**
- `set timeout 2`: short expect timeout.
- `expect_after default { ... FAIL ... }`: any unexpected interaction fails fast.
- `spawn /bin/bash` then `login -f foo`: force-login flow.
- Expects prompt transitions `# ` -> `$ `, then exits.

**Dependencies**
- `/usr/bin/expect`, `/bin/bash`, `login` binary.
- Requires `foo` account to exist and be login-capable.

**Integration role**
- Supplies the side effect needed by `usermod.test`: a prior login record for UID 1000 in `/var/log/lastlog`.

**Risks**
- Prompt matching is brittle (`# ` and `$ ` assumptions).
- `timeout 2` may fail under slow CI/VM load.
- `login -f` behavior can vary by PAM/policy/environment.

**Study notes**
- The script validates flow minimally; it is primarily a side-effect generator, not a deep login test.

---

## `sources/base-system/shadow/tests/usertools/usermod/40_usermod-u_reset_new_lastlog_entry/usermod.test`

**Purpose**
- Regression/integration test to ensure `usermod -u` does not create/retain incorrect `/var/log/lastlog` state when reusing a UID from a deleted user.

**Important symbols/configuration**
- `set -e`: abort on command failure.
- Sources common framework: `../../../common/config.sh`, `../../../common/log.sh`.
- `save_config` / `restore_config` + `trap ... restore_config`: environment rollback strategy.
- Creates `/var/log/lastlog` explicitly (`touch`) and snapshots `lastlog` output before/after.
- Manual deletion of `foo` entries via `sed` from `/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/gshadow`.
- Executes target operation: `usermod -u 1000 bar`.
- Validates account DB files with `compare_file.pl` against expected fixtures.
- Final check removes `foo` line from baseline (`sed '/^foo /d'`) and diffs outputs to assert no new/changed lastlog content beyond `foo`.

**Dependencies**
- System tools: `usermod`, `lastlog`, `sed`, `diff`, `touch`, `cat`, shell.
- Test helpers: `common/config.sh`, `common/log.sh`, `common/compare_file.pl`.
- Writable `/etc/*` and `/var/log/lastlog` in test environment/container.

**Integration role**
- End-to-end test in Shadow’s usermod suite, combining identity DB mutation and log-state verification to catch UID-reuse regressions.

**Risks**
- Direct in-place edits of `/etc/*` are high-impact; relies heavily on harness isolation and restore correctness.
- Comment says `/var/log/lastlog` “will not be restored”, so environment contamination is possible outside isolated runs.
- Line-based deletion patterns (`/^foo:/`, `/^foo /`) assume canonical formatting.
- `lastlog` output format differences across distros/locales may affect diff stability.

**Study notes**
- The key assertion is semantic: after deleting `foo` and reassigning UID 1000 to `bar`, `bar` must not inherit/create an unintended lastlog entry from `foo`.
- This test mixes functional validation (DB files) with side-effect validation (lastlog), making it a strong regression guard for UID reuse paths.

