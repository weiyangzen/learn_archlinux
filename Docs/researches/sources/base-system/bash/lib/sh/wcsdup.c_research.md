# File Research: sources/base-system/bash/lib/sh/wcsdup.c

## Purpose
Fallback wide-string duplication routine.

## Important Symbols/Config
- `wcsdup(const wchar_t *ws)`
- Built when `!HAVE_WCSDUP && HANDLE_MULTIBYTE`

## Dependencies
- `wcslen`, `wcscpy`, `xmalloc`

## Integration Role
Supplies missing libc API for multibyte-enabled builds.

## Risks
- Standard allocation ownership expectations apply.

## Study Notes
Minimal shim; no special shell-specific semantics beyond allocator choice.
