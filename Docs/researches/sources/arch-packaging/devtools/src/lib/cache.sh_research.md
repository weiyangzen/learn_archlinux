# Research: sources/arch-packaging/devtools/src/lib/cache.sh

## Purpose
Centralizes XDG cache location and safe cache-file initialization.

## Important symbols/config
- Include guard: `DEVTOOLS_INCLUDE_CACHE_SH`.
- `XDG_DEVTOOLS_CACHE_DIR="${XDG_CACHE_HOME:-$HOME/.cache}/devtools"`.
- `get_cache_file filename`: creates parent dir and file if missing; prints absolute cache path.

## Dependencies
- External tools: `mkdir`, `dirname`, `touch`.

## Integration role
Small shared primitive used by modules that need persistent cache artifacts.

## Risks
- No explicit permission hardening for cache files.
- Filename is caller-controlled; misuse could create unexpected nested paths.

## Study notes
Idempotent by design; safe to call repeatedly for the same filename.
