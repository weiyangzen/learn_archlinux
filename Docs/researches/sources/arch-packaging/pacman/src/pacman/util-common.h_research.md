# Research: sources/arch-packaging/pacman/src/pacman/util-common.h

## Purpose
Header for shared low-level utility functions used across pacman sources.

## Important Symbols
- Conversion/path helpers: `hex_representation`, `mbasename`, `mdirname`.
- Filesystem/IO wrappers: `llstat`, `safe_fgets`.
- Tokenization/cleanup: `wordsplit`, `wordsplit_free`.
- String helpers: `strtrim`, conditional `strndup`.
- Macro: `ARRAYSIZE(a)`.

## Dependencies
- `FILE`, `struct stat`, size/path related libc types.

## Integration Role
- Common dependency for parser/config/check and other portability-sensitive code.

## Risks
- Header-level utility semantics are assumed widely; changes have broad blast radius.

## Study Notes
- Contains portability fallback declaration for `strndup` when absent.
