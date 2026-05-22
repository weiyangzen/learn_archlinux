# sandbox_fs.c Research

## Purpose
Applies filesystem write restrictions (Linux Landlock) for sandboxed operations, allowing read-only root and scoped writable download directory.

## Important Symbols / Config
- `_alpm_sandbox_fs_restrict_writes_to(handle, path)` is the only exported internal API.
- Uses Landlock ABI probing (`LANDLOCK_CREATE_RULESET_VERSION`) and conditionally removes unsupported access bits (`REFER`, `TRUNCATE`).
- Builds ruleset:
1. Read-only `/`
2. Read-write specific `path`
- Applies rules with `landlock_restrict_self`.

## Dependencies
- Linux-specific headers/syscalls (`linux/landlock.h`, `syscall`, `prctl`) gated by `HAVE_LINUX_LANDLOCK_H`.
- ALPM logging and error propagation.

## Integration Role
Called during sandbox child setup before dropping privileges.

## Risks
- Multiple early-return paths can leave FDs open in some failure branches (operational leak risk in rare error paths).
- Behavior is compile/runtime conditional; non-Landlock builds effectively no-op (returns true).

## Study Notes
Good example of progressive compatibility: ABI feature negotiation keeps newer access bits from breaking older kernels.
