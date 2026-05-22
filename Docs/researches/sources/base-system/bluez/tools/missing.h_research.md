# Research: `sources/base-system/bluez/tools/missing.h`

## Purpose
Small portability shim: provides `basename(const char *path)` when the platform headers do not declare it.

## Important symbols and configuration
- Guarded by `#if !HAVE_DECL_BASENAME`.
- Inline implementation:
  - searches last `'/'` via `strrchr`
  - returns substring after slash or original `path` if no slash.
- Includes `config.h` (if enabled) and `string.h` for `strrchr`.

## Dependencies
- Autoconf-style feature macro `HAVE_DECL_BASENAME`.
- Compile-time inclusion into BlueZ tools that expect `basename` availability.

## Integration role
Prevents build failures on environments lacking a declared `basename` prototype without requiring per-callsite conditionals.

## Risks and notable issues
- Behavior intentionally minimal and may not mirror all libc/platform `basename` edge cases.
- No null-pointer guard; callers must provide valid string pointers.

## Study notes
- This file is support glue, not runtime feature logic.
- It is safe to treat as a targeted compatibility fallback.
