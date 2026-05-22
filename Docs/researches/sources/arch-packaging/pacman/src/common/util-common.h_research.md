# Research: sources/arch-packaging/pacman/src/common/util-common.h

## Purpose
Declares shared utility APIs and macros used by pacman common code.

## Important Symbols and Config
- String/byte/path helpers:
  - `char *hex_representation(const unsigned char *bytes, size_t size);`
  - `const char *mbasename(const char *path);`
  - `char *mdirname(const char *path);`
- Filesystem/stat and I/O wrappers:
  - `int llstat(char *path, struct stat *buf);`
  - `char *safe_fgets(char *s, int size, FILE *stream);`
- Tokenization and cleanup:
  - `char **wordsplit(const char *str);`
  - `void wordsplit_free(char **ws);`
- Whitespace utility:
  - `size_t strtrim(char *str);`
- Optional fallback declaration:
  - `strndup` prototype under `#ifndef HAVE_STRNDUP`.
- Macro:
  - `ARRAYSIZE(a)` for compile-time element count.

## Dependencies
- Includes `<stdio.h>` and `<sys/stat.h>`.
- Header guard: `PM_UTIL_COMMON_H`.

## Integration Role
Defines a small utility surface consumed by multiple C files including `ini.c`; this header is effectively the contract for common low-level helpers used across parser/build targets.

## Risks and Usage Notes
- Functions mix owned-return (`hex_representation`, `mdirname`, `wordsplit`) and borrowed-return (`mbasename`) semantics; misuse can cause leaks or invalid frees.
- `llstat` signature takes mutable `char *`; passing immutable literals is unsafe.

## Study Notes
- Header is intentionally lean and implementation-agnostic, with portability macro hooks reflecting cross-platform build support.
