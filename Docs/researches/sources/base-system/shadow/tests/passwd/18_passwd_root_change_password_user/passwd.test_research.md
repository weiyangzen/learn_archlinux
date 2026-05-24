# Research: sources/base-system/shadow/tests/passwd/18_passwd_root_change_password_user/passwd.test

Source group: `group-006887-afe1848174e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/passwd/18_passwd_root_change_password_user/passwd.exp`

### Purpose
Automates an interactive `passwd foo` run via `expect` to verify that root can set another user’s password non-interactively in the test harness.

### Important symbols / behavior
- `set timeout 2`: very short wait budget for each `expect`.
- `expect_after default { ... FAIL ... }`: any unmatched/timeout path fails hard.
- Spawns `/bin/sh`, sets `PS1` dynamically, then explicitly `expect "# "`: enforces root shell context.
- Interaction flow:
  - `passwd foo`
  - expects password prompts
  - sends `foopassword` twice
  - expects success string: `passwd: password updated successfully`
  - checks exit code with `echo $?` expecting `0`
- Prints `OK` then exits `0` on success.

### Dependencies
- `expect` runtime.
- System binaries: `/bin/sh`, `id`, `passwd`.
- Exact prompt and output strings from `passwd` implementation.

### Integration role
Called by the companion `.test` shell wrapper after test config setup; this file validates only the interactive command path and immediate exit status.

### Risks
- Brittle to localization/output changes (`Enter new UNIX password`, success text).
- Brittle prompt matching (`# `).
- `timeout 2` can cause flaky failures on slow CI/VMs.

### Study notes
This script verifies command-level behavior; state-level verification is delegated to file comparison in `passwd.test`.

---

## FILE: `sources/base-system/shadow/tests/passwd/18_passwd_root_change_password_user/passwd.test`

### Purpose
Orchestrates the full test case: prepares fixture config, runs `passwd.exp`, then verifies resulting account database files match expected outputs.

### Important symbols / configuration
- `set -e`: abort on first failing command.
- Sources shared helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle:
  - `save_config`
  - `trap '... restore_config' 0` for cleanup + failure log on exit
  - `change_config`
  - run `./passwd.exp`
- Post-checks with `../../common/compare_file.pl`:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `data/shadow` vs `/etc/shadow` (expected changed file)
  - `config/etc/gshadow` vs `/etc/gshadow`
- On success: `log_status ... "SUCCESS"`, `restore_config`, `trap '' 0`.

### Dependencies
- POSIX shell.
- Shared test framework functions (`save_config`, `change_config`, `restore_config`, logging).
- `compare_file.pl`.
- Test fixture files under `config/` and `data/`.
- Root-capable environment (indirectly required by `passwd.exp`).

### Integration role
Acts as the scenario driver for test `18_passwd_root_change_password_user`, combining command execution and filesystem state assertions.

### Risks
- Trap on `EXIT` (`0`) logs `"FAILURE"` unless explicitly overridden; current script does override at end, but ordering is important.
- Message text `"root can change her password"` appears inconsistent with actual action (`passwd foo` as root changing another user); likely just wording.
- Direct comparisons against live `/etc/*` require correctly isolated test environment.

### Study notes
This test’s core assertion is two-layered:
1. `passwd` interaction succeeds (`passwd.exp`).
2. Only intended account DB changes are present (compare checks), especially `shadow`.

