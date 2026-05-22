# Research: sources/arch-packaging/aurweb/aurweb/git/auth.py

## Purpose
`auth.py` validates an SSH public key against AUR database state and emits a forced-command `authorized_keys` line that constrains the session to the Git service command.

## Important symbols/config
- `format_command(env_vars, command, ssh_opts, ssh_key)`: builds `command="...",<ssh options> <key>` output.
- `main()`: reads CLI `keytype`/`keytext`, validates key type and user, sets environment flags.
- Config keys:
- `auth.valid-keytypes`
- `auth.username-regex`
- `auth.git-serve-cmd`
- `auth.ssh-options`
- Environment generated:
- `AUR_USER`
- `AUR_PRIVILEGED` (`1` when `AccountTypeID > 1`)

## Dependencies
- `aurweb.config` for policy and command templates.
- `aurweb.db` for user/key lookup.
- Standard libs: `re`, `shlex`, `sys`.

## Integration role
- Front door for SSH key-based auth flow.
- Bridges SSH key identity to runtime authorization context consumed by `aurweb.git.serve`.
- Enforces uniqueness: exits if no row or more than one row match key.

## Risks
- Reliance on configuration correctness; malformed regex or bad command template can deny valid users.
- Account privilege inference is coarse (`AccountTypeID > 1`), so role semantics must remain aligned with DB model.
- Forced command escaping handles double quotes, but config command composition remains security-sensitive.

## Study notes
- Hard-fails via `exit(1)` for invalid key type, invalid user regex match, suspended/no-password users, and non-unique key matches.
- SQL joins `Users` and `SSHPubKeys`, requiring non-suspended users and non-empty password fields.
