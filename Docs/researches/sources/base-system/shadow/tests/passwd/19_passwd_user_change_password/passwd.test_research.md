# Research: sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/passwd.test

Source group: `group-006891-a4a0de8cd82a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `passwd.exp` (`tests/passwd/19_passwd_user_change_password/passwd.exp`)

### Purpose
Automates an interactive `passwd` session with `expect` to verify that user `foo` can change their own password successfully.

### Important symbols / configuration
- `set timeout 2`: very short per-expect timeout; makes test fast but timing-sensitive.
- `expect_after default { ... FAIL ... exit 1 }`: global failure handler for any unmatched/timeout case.
- Shell prompt bootstrap:
  - sets PS1 to `# ` for root, `$ ` for non-root.
  - expects `# `, then `su -l foo`, then expects `$ `.
- Core password flow:
  - `passwd`
  - expects old password prompt, sends `foopassword`
  - sends new password twice: `password-foo`
  - expects success string: `passwd: password updated successfully`
  - checks exit status via `echo $?` expecting `0`.

### Dependencies
- Runtime tools: `/usr/bin/expect`, `/bin/sh`, `su`, `id`, `passwd`.
- Test fixture assumptions:
  - user `foo` exists with `uid=1000 gid=1000`.
  - current password is `foopassword`.
  - root can `su -l foo` without extra prompts/policy blockers.

### Integration role
Acts as the interactive executor inside the higher-level `.test` wrapper. It validates behavior through CLI dialogue and process exit status; filesystem state validation is delegated to the shell wrapper.

### Risks / fragility
- Prompt/string coupling is strict (`# `, `$ `, exact passwd messages), so locale, distro patching, PAM banners, or shell profile noise can break it.
- `timeout 2` can fail on slow CI or loaded environments.
- Hardcoded UID/GID (`1000`) and exact account state reduce portability.

### Study notes
- Good example of deterministic prompt control in `expect`.
- If extending, consider locale forcing (`LC_ALL=C`) and slightly longer timeout for CI stability.

---

## `passwd.test` (`tests/passwd/19_passwd_user_change_password/passwd.test`)

### Purpose
Test harness that prepares system config fixtures, runs `passwd.exp`, and verifies only intended account database files changed.

### Important symbols / configuration
- `set -e`: abort on first failing command.
- Sources shared helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle:
  - `save_config`
  - `trap '... restore_config' 0` for cleanup/failure logging
  - `change_config`
  - run `./passwd.exp`
- Post-checks via `../../common/compare_file.pl`:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `config/etc/group`
  - `/etc/shadow` vs `data/shadow`
  - `/etc/gshadow` vs `config/etc/gshadow`
- On success: logs success, restores config, clears trap.

### Dependencies
- Shared test framework scripts in `tests/common/`.
- Perl comparator `compare_file.pl`.
- Write/read access to `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` in test environment.

### Integration role
Provides fixture management + invariant checking around the interactive `expect` script. Ensures behavioral success is matched by expected persistent state.

### Risks / fragility
- Requires privileged/system-level test environment; unsafe outside isolated test containers/chroots.
- Description mismatch: log says `"root can change her password"` while scenario is user `foo` changing own password.
- Hard dependency on specific fixture files and account layout.

### Study notes
- Pattern illustrates separation of concerns:
  - `.exp` for TTY interaction.
  - `.test` for setup/teardown and file-level assertions.
- Worth checking neighboring tests for naming consistency and shared fixture conventions.

