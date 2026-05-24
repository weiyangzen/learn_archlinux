# Research: sources/base-system/shadow/tests/grouptools/gpasswd/24_gpasswd_change_passwd-myuser-denied-no_gshadow_file/gpasswd.test

Source group: `group-005832-16cab5737764`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — `.../24_gpasswd_change_passwd-myuser-denied-no_gshadow_file/config.txt`
**Purpose**
- Declares the scenario precondition: `myuser` exists and is an admin of `users`.

**Important symbols/configuration**
- Human-readable single-line fixture note, not executable logic.
- Encodes expected identity/authorization setup used by the test harness.

**Dependencies**
- Depends on external fixture provisioning (user/group state) done by the broader shadow test framework.

**Integration role**
- Serves as test metadata for this case directory, documenting the intended account/group setup before `gpasswd.test` runs.

**Risks**
- Statement appears potentially inconsistent with the expected runtime outcome (`Permission denied` in `gpasswd.exp`), so fixture interpretation must be checked in surrounding suite logic.

**Study notes**
- Treat this as declarative intent only; verify actual `/etc/group` and admin membership in `config/etc/*` fixtures when tracing failures.

---

## `gpasswd.exp` — `.../24_gpasswd_change_passwd-myuser-denied-no_gshadow_file/gpasswd.exp`
**Purpose**
- Automates an interactive `su` + `gpasswd` flow and asserts that `myuser` gets `gpasswd: Permission denied.` when changing group password.

**Important symbols/configuration**
- `set timeout 2`: very short global timeout.
- `expect_after default { ... FAIL ... }`: any unmatched/default path fails hard.
- Positional args: `run_user`, `group`, `g_password`, `user_prompt`.
- Key assertions:
  - `whoami` output matches `run_user`.
  - `gpasswd $group` emits `gpasswd: Permission denied.`
  - Shell prompt returns, then exits with `PASS`.

**Dependencies**
- `expect`, `/bin/su`, `whoami`, `gpasswd`.
- Prompt contract passed from caller (`'$ '` in test).

**Integration role**
- Core behavioral oracle for this test case: validates denial behavior through interactive CLI semantics, not just exit codes/files.

**Risks**
- Prompt matching is brittle (`'$ '` hardcoded by caller).
- `timeout 2` can cause flakiness on slow CI or loaded machines.
- `g_password` argument is accepted but unused in denied path (can confuse readers).

**Study notes**
- This script checks terminal dialogue patterns; when debugging, first verify prompt format and TTY behavior before suspecting `gpasswd` logic.

---

## `gpasswd.test` — `.../24_gpasswd_change_passwd-myuser-denied-no_gshadow_file/gpasswd.test`
**Purpose**
- Orchestrates the full regression case: remove `/etc/gshadow`, run expect scenario as `myuser`, then assert no account database files changed (and `/etc/gshadow` remains absent).

**Important symbols/configuration**
- `set -e`: immediate exit on command failure.
- Framework hooks:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
  - `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
- Cleanup guard:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` (EXIT trap).
- State assertions:
  - `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`.
  - `test ! -f /etc/gshadow`.

**Dependencies**
- Shadow tests common framework scripts and Perl comparator.
- Root-capable environment manipulating real `/etc/*` test copies/chroots as provided by harness.
- `expect` runner script `./gpasswd.exp`.

**Integration role**
- High-level scenario wrapper connecting fixture mutation (`rm /etc/gshadow`), interactive denial check, and postconditions on system auth DB integrity.

**Risks**
- `log_start` message says root can change passwd, which mismatches this denial scenario (possible copy/paste drift).
- Assumes exact prompt string and `su` behavior indirectly via `gpasswd.exp`.
- Direct file removal requires controlled sandbox/chroot; unsafe outside harness.

**Study notes**
- This case is primarily a non-regression guard: “no-gshadow + non-root attempt” must deny and must not mutate passwd/group/shadow state.

