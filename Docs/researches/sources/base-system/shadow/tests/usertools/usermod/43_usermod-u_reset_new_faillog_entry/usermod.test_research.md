# Research: sources/base-system/shadow/tests/usertools/usermod/43_usermod-u_reset_new_faillog_entry/usermod.test

Source group: `group-008183-f2e5039816e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — `43_usermod-u_reset_new_faillog_entry`
**Purpose**
- Defines the precondition for the test scenario: user `foo` must exist with UID `1000`.

**Important symbols/configuration**
- `foo` / UID `1000` is the key identity reused later by `usermod -u 1000 bar`.

**Dependencies**
- Depends on test harness/setup logic that reads this config and provisions accounts accordingly.

**Integration role**
- Anchors the UID-collision/faillog-reset case used by `usermod.test`.

**Risks**
- If fixture setup drifts (e.g., `foo` missing or wrong UID), the test behavior becomes invalid or misleading.

**Study notes**
- This single-line fixture is critical: the whole regression target is tied to UID reuse semantics.

---

## `login.exp` — `43_usermod-u_reset_new_faillog_entry`
**Purpose**
- Automates one failed login attempt for `foo` to create a faillog entry before UID reuse.

**Important symbols/configuration**
- `set timeout 5`
- `expect_after default { ... FAIL ... }` makes unexpected interaction fail fast.
- Sequence: `login foo` → prompt `Password:` → send `badpass` → expect return to `login:`.

**Dependencies**
- Requires `expect`, `/bin/bash`, and a working `login` command/prompt behavior.
- Assumes interactive shell prompt `# ` appears after spawning bash (root-like environment).

**Integration role**
- Produces the state (`/var/log/faillog` entry for UID 1000) that `usermod.test` later verifies is cleared/handled.

**Risks**
- Prompt/string matching is brittle across distro/login prompt variations.
- Tight timeout (`5s`) can cause flaky failures on slow CI.

**Study notes**
- This script does not assert faillog contents directly; it only triggers the failure path.

---

## `usermod.test` — `43_usermod-u_reset_new_faillog_entry`
**Purpose**
- Regression test for behavior described by log title: ensure `usermod` UID reassignment does not leave stale faillog data and does not create unexpected faillog artifacts.

**Important symbols/configuration**
- Harness hooks: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
- Trap on exit: failure status + config restore.
- Creates `/var/log/faillog`, runs `./login.exp`, captures `faillog` output.
- Manually removes `foo` from `/etc/{passwd,shadow,group,gshadow}` via `sed`.
- Executes `usermod -u 1000 bar`.
- Verifies account DB files with `compare_file.pl`.
- Final assertion: `faillog` output file byte count must be `0`.

**Dependencies**
- Shadow test common scripts under `../../../common/`.
- System tools: `touch`, `sed`, `usermod`, `faillog`, `wc`, Perl comparator.
- Requires permission to edit system account files and run user management commands.

**Integration role**
- End-to-end test combining authentication failure logging + user DB mutation + UID reuse validation.
- Validates both account file integrity and faillog cleanup outcome after UID reassignment.

**Risks**
- Highly invasive: directly edits `/etc/*` account databases.
- Comment notes `/var/log/faillog` “will not be restored”; potential host contamination outside harness protections.
- Assumes specific `faillog` command behavior/output format (empty output == pass).
- Could be environment-sensitive if PAM/login/faillog integration differs.

**Study notes**
- The key invariant is UID-based faillog association: after deleting `foo` and reassigning UID 1000 to `bar`, stale faillog state must not persist.

