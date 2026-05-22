# Research: sources/base-system/bash/siglist.h

## Purpose
Compatibility wrapper for declaring/aliasing `sys_siglist` and `strsignal` when unavailable in system headers.

## Important symbols/config
- Conditional `sys_siglist` aliasing (`_sys_siglist`) for systems exposing underscored symbol.
- Declares `sys_siglist[]` if needed.
- Defines `strsignal(sig)` macro fallback to `sys_siglist[sig]`.
- Declares `strsignal(int)` when declaration is missing.

## Dependencies
- Controlled by feature macros: `SYS_SIGLIST_DECLARED`, `HAVE_STRSIGNAL`, `HAVE_UNDER_SYS_SIGLIST`, `HAVE_DECL_STRSIGNAL`.

## Integration role
- Ensures signal description APIs compile consistently across libc/platform variants.

## Risks
- Macro aliasing can conflict with unusual vendor headers if feature detection is inaccurate.

## Study notes
- Header is intentionally minimal and purely portability-focused.
