# Research: sources/base-system/shadow/tests/grouptools/gpasswd/22_gpasswd_change_passwd-myuser/gpasswd.test

Source group: `group-005827-9c47b701c3a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/22_gpasswd_change_passwd-myuser/config.txt`
- **Purpose**: Declares precondition for this test case: `myuser` exists and is an admin of group `users`.
- **Important configuration**: Single scenario constraint; test validity depends on this being true in the test fixture.
- **Dependencies**: Consumed implicitly by the test harness/setup logic (not in this file), plus system account/group state.
- **Integration role**: Defines identity/authorization context that allows `gpasswd` password change without running as root.
- **Risks**: If fixture provisioning drifts (missing `myuser`, wrong group admin), test failure may look like tool regression instead of environment issue.
- **Study notes**: This file is purely declarative and should be read together with `change_config` behavior from shared test utilities.

### `sources/base-system/shadow/tests/grouptools/gpasswd/22_gpasswd_change_passwd-myuser/gpasswd.exp`
- **Purpose**: Automates interactive `gpasswd` flow via Expect: switch to `run_user`, verify identity, set group password, confirm re-entry, and report `PASS`/`FAIL`.
- **Important symbols / behavior**:
  - `set timeout 2` and `expect_after default { ... FAIL ... }` enforce strict timing/global fail behavior.
  - Positional args: `<run_user> <group> <g_password> <user_prompt>`.
  - `spawn /bin/su $run_user` then `expect "$user_prompt"` gates shell prompt synchronization.
  - `whoami` check ensures effective user is correct before mutation.
  - `gpasswd $group` expects exact prompts: `"New Password: "` and `"Re-enter new password: "`.
  - `sleep 0.1` added before sending passwords to avoid race with prompt readiness.
- **Dependencies**: `/usr/bin/expect`, `/bin/su`, `whoami`, `gpasswd`; locale/prompt strings must match expected literals.
- **Integration role**: Core interaction driver invoked by `gpasswd.test` to perform state change under non-root admin account.
- **Risks**:
  - Very short timeout (`2s`) may cause flaky failures on slow CI.
  - Exact prompt matching (`$user_prompt`, password prompt text) is brittle across shell configs/localization.
  - Final `expect "$ "` after `exit` assumes root/default shell prompt format.
- **Study notes**: Good example of controlling TTY race conditions in auth tools; prompt/l10n assumptions are the main maintenance hotspot.

### `sources/base-system/shadow/tests/grouptools/gpasswd/22_gpasswd_change_passwd-myuser/gpasswd.test`
- **Purpose**: End-to-end shell test wrapper that prepares config, runs Expect script, validates resulting account databases, and restores state.
- **Important symbols / flow**:
  - `set -e` hard-fails on command errors.
  - Sources shared helpers: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle: `save_config` → `change_config` → run `./gpasswd.exp myuser users usersPAS '$ '` → compare files → `restore_config`.
  - Cleanup safety: trap on exit logs failure and restores config unless explicitly cleared.
  - Post-checks verify:
    - `/etc/passwd` vs `config/etc/passwd`
    - `/etc/group` vs `config/etc/group`
    - `/etc/shadow` vs `config/etc/shadow`
    - `/etc/gshadow` vs `data/gshadow`
- **Dependencies**: shared test framework scripts, Perl comparator `compare_file.pl`, writable test environment affecting `/etc/*`.
- **Integration role**: Orchestrates this test case within shadow’s grouptools suite and asserts only intended file deltas occurred.
- **Risks**:
  - `log_start` message says “used by root” while execution uses `myuser`; can mislead triage/readers.
  - Prompt argument fixed to `'$ '` can break if shell prompt differs.
  - Test mutates sensitive system files; relies heavily on reliable `save_config/restore_config`.
- **Study notes**: Strong regression style (full file comparison), but environment-coupled; best interpreted alongside common harness scripts for isolation guarantees.

