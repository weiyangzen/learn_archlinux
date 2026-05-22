# Research: sources/arch-packaging/pacman/lib/libalpm/alpm.c

## Purpose
Top-level library lifecycle and capability reporting for libalpm handle initialization/release.

## Important Symbols / Config
- `alpm_initialize`: allocates handle, sets root/db paths, default hookdir, lockfile path, local DB registration, curl init, defaults.
- `alpm_release`: asserts transaction absence, unlocks handle, frees resources.
- `alpm_version`: returns `LIB_VERSION`.
- `alpm_capabilities`: bitmask assembly from compile-time feature toggles.

## Dependencies
- `handle.h` lifecycle internals (`_alpm_handle_new/free/unlock`).
- Local DB bootstrap: `_alpm_db_register_local`.
- Optional runtime deps behind compile flags: `libcurl`, NLS.

## Integration Role
- Entry/exit point for all consumers (pacman frontends and embedding tools).
- Establishes defaults such as `parallel_downloads = 1` and root-relative system hookdir.

## Risks
- Initialization ordering is critical; failures use `goto cleanup` patterns and must remain leak-safe.
- Capability bits can diverge from actual runtime behavior if compile-time assumptions drift.

## Study Notes
- Hookdir concatenation intentionally removes one slash (`&SYSHOOKDIR[1]`) to avoid duplicate separators.
