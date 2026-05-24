# Folder Research: sources/arch-packaging/aurweb/aurweb/git

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 6
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/aurweb/git/__init__.py`

- Status: `OK`
- This package marker file is intentionally empty. It makes `aurweb.git` importable as a Python package and carries no runtime logic.
- - No symbols, constants, or configuration reads.

### `sources/arch-packaging/aurweb/aurweb/git/auth.py`

- Status: `OK`
- `auth.py` validates an SSH public key against AUR database state and emits a forced-command `authorized_keys` line that constrains the session to the Git service command.
- - `format_command(env_vars, command, ssh_opts, ssh_key)`: builds `command="...",<ssh options> <key>` output.

### `sources/arch-packaging/aurweb/aurweb/git/serve.py`

- Status: `OK`
- SSH command dispatcher for AUR Git interactions. It validates remote context, authorizes actions, updates package metadata state (adopt/disown/flag/vote/etc.), and delegates Git transport operations to `git-shell` plu...
- - Core config:

### `sources/arch-packaging/aurweb/aurweb/git/update.py`

- Status: `OK`
- Primary Git update hook implementation using modern `alpm` `.SRCINFO` parsing. It validates incoming commits, enforces packaging/repository policy, writes package metadata to DB, updates helper refs, and triggers upda...
- - Module config:

### `sources/arch-packaging/aurweb/aurweb/git/update_common.py`

- Status: `OK`
- Shared utility layer for both Git update hook implementations (`update.py` and `update_legacy.py`), centralizing package base creation, notifications, error/warning formatting, and blob size enforcement.
- - Module config:

### `sources/arch-packaging/aurweb/aurweb/git/update_legacy.py`

- Status: `OK`
- Legacy Git update hook using `srcinfo` parser utilities instead of `alpm`. It provides equivalent policy enforcement and DB metadata refresh behavior for deployments that have not switched to the newer parser path.
- - Module config:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
