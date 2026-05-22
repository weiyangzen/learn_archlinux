# Research: sources/base-system/bash/lib/sh/anonfile.c

## Purpose
Provides temporary anonymous-file creation logic used by Bash, preferring memory-backed descriptors when available.

## Important symbols/config
- `anonopen(const char *name, int flags, char **fn)`:
  - tries `memfd_create("anonopen", MFD_NOEXEC_SEAL)` first.
  - falls back to shared-memory temp (`shm_mkstemp`) if configured.
  - final fallback: `sh_mktmpfd(..., MT_USERANDOM|MT_READWRITE|MT_UNLINK, ...)`.
- `anonclose(int fd, const char *name)`: closes descriptor.
- Internal `anonshmopen(...)` when `HAVE_SHM_MKSTEMP`.

## Dependencies
- Build features: `HAVE_MEMFD_CREATE`, `HAVE_SHM_MKSTEMP`.
- Shell helpers/macros: `savestring`, `sh_mktmpfd`, `MT_*` flags.
- System calls: `memfd_create`, `shm_mkstemp`, `close`, `unlink`.

## Integration role
Used where Bash needs ephemeral file-like storage for internals (e.g., temp streams) while minimizing pathname exposure and cleanup complexity.

## Risks
- `flags` argument currently unused by main path; caller expectations could drift.
- `memfd_create` failure silently cascades to disk-backed temp file fallback.
- Shared-memory temp naming (`/shm-XXXXXXXXXX`) depends on platform semantics.

## Study notes
The implementation is layered for graceful degradation: in-memory anonymous FD -> unlinked shm temp -> unlinked filesystem temp.
