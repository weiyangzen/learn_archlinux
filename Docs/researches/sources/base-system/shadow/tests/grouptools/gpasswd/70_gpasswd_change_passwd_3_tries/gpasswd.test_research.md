# Research: sources/base-system/shadow/tests/grouptools/gpasswd/70_gpasswd_change_passwd_3_tries/gpasswd.test

Source group: `group-006003-6f2dcada6b9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/grouptools/gpasswd/70_gpasswd_change_passwd_3_tries/config.txt](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/gpasswd/70_gpasswd_change_passwd_3_tries/config.txt)
- **Purpose**: Declares the scenario precondition: `myuser` exists and is an admin of group `users`.
- **Important config**: This is effectively fixture metadata for the test case; it signals required account/group state before execution.
- **Dependencies**: Depends on suite setup machinery that reads/applies this config (not shown here).
- **Integration role**: Anchors test case `70_gpasswd_change_passwd_3_tries` so `gpasswd` permission checks pass when run as `myuser`.
- **Risks**: If fixture provisioning diverges from this assumption, the test fails for setup reasons, not `gpasswd` retry logic.
- **Study notes**: Verify where this file is consumed in the broader harness to confirm enforcement vs. documentation-only behavior.

### FILE: [sources/base-system/shadow/tests/grouptools/gpasswd/70_gpasswd_change_passwd_3_tries/gpasswd.exp](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/gpasswd/70_gpasswd_change_passwd_3_tries/gpasswd.exp)
- **Purpose**: Automates an interactive `gpasswd` password-change session and validates the “three tries” path.
- **Important symbols/configuration**:
  - `set timeout 2` and `expect_after default { ... FAIL ... }` enforce fast failure.
  - CLI args: `run_user`, `group`, `g_password`, `user_prompt`.
  - Uses `/bin/su $run_user`, checks identity via `whoami`.
  - Drives `gpasswd $group` prompts: `New Password:` and `Re-enter new password:`.
  - First two cycles intentionally mismatch (`wrong ...` then correct) and expect `They don't match; try again`.
  - Third cycle sends matching password twice, expects shell prompt return, then exits and prints `PASS`.
- **Dependencies**: `expect`, `/bin/su`, `whoami`, `gpasswd`, exact shell prompt string, English `gpasswd` prompt/error text.
- **Integration role**: Core behavioral validator for interactive retry handling; called by the shell harness.
- **Risks**:
  - Very brittle timing/UI coupling (`timeout 2`, `sleep 0.1` race workaround).
  - Locale/output sensitivity (hardcoded prompt text).
  - Prompt matching assumes stable `'$ '` style shell prompt.
- **Study notes**: Good candidate to harden with longer timeout and locale control (`LC_ALL=C`) in harness.

### FILE: [sources/base-system/shadow/tests/grouptools/gpasswd/70_gpasswd_change_passwd_3_tries/gpasswd.test](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/gpasswd/70_gpasswd_change_passwd_3_tries/gpasswd.test)
- **Purpose**: End-to-end test wrapper that prepares config, runs `gpasswd.exp`, and verifies resulting system account files.
- **Important symbols/configuration**:
  - `set -e` fail-fast shell behavior.
  - Sources shared helpers: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle: `save_config` → trap restore on exit → `change_config` → run expect script.
  - Invocation: `./gpasswd.exp myuser users usersPAS '$ '`.
  - Post-checks with `compare_file.pl`:
    - `config/etc/passwd` vs `/etc/passwd`
    - `config/etc/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
    - `data/gshadow` vs `/etc/gshadow`
  - Success path logs status, restores config, clears trap.
- **Dependencies**: POSIX shell, shared suite scripts, `compare_file.pl`, writable test environment touching `/etc/*` files.
- **Integration role**: Orchestrates fixture management and final state assertions around the interactive expect driver.
- **Risks**:
  - High environment coupling (modifies real `/etc/*` in test context).
  - Comment says “root” behavior, but execution uses `myuser`; intent could be stale wording.
  - Prompt argument `'$ '` must match spawned shell.
- **Study notes**: Validate whether `change_config` creates an isolated rootfs/chroot; if not, this is a high-impact system-level test.

