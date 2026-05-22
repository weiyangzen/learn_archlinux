# Research: `sources/arch-packaging/aurweb/aurweb/util.py`

## Purpose
General utility toolbox spanning validation, random generation, query hashing, shell/process helpers, SSH key parsing, and request error wrapping.

## Important Symbols / Config
- Security/random:
- `make_random_string(length)`
- `make_nonce(length=8)`
- Validation:
- `valid_username`, `valid_email`, `valid_homepage`, `valid_password`, `valid_pgp_fingerprint`.
- General helpers:
- `jsonify`, `apply_all`, `sanitize_params`, `strtobool`, `file_hash`, `git_search`, `hash_query`, `get_client_ip`.
- Async wrapper:
- `error_or_result(next, *args, **kwargs)` catches `RuntimeError` and returns JSON 500.
- SSH parsing:
- `parse_ssh_key` validates key type and invokes `ssh-keygen -l -f -`.
- `parse_ssh_keys` parses multi-line key lists.
- Process execution:
- `shell_exec(cmdline, cwd)` via `subprocess.Popen` + `shlex.split`.
- Config coupling:
- username/password bounds from `[options]`
- SSH key type whitelist from `[auth] valid-keytypes`
- fingerprints section via `get_ssh_fingerprints()`.

## Dependencies
- stdlib (`secrets`, `subprocess`, `urlparse`, hashing, regex, etc.).
- external: `email_validator`, `pygit2`, `fastapi`.
- internal: config, defaults, logging.

## Integration Role
Shared helper layer imported by many modules (`asgi`, `db`, authentication/account flows, search utilities). It reduces duplication for common validation and system operations.

## Risks
- `shell_exec` and SSH parsing spawn subprocesses; command/source handling must remain trusted.
- `error_or_result` only catches `RuntimeError`, so other exceptions propagate to higher-level handlers.
- `valid_username` returns regex match object/truthy value, not strict bool (works in conditionals but may surprise callers).

## Study Notes
Audit call-sites for subprocess helpers and ensure all user-originating input is sanitized before reaching shell boundaries.
