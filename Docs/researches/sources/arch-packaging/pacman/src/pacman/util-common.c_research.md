# Research: sources/arch-packaging/pacman/src/pacman/util-common.c

## Purpose
Provides reusable low-level utility helpers shared by parser/config/check paths: path helpers, safe I/O wrappers, string trimming/duplication, quote-aware word splitting, and byte-to-hex conversion.

## Important Symbols
- Byte/string/path helpers: `hex_representation`, `mbasename`, `mdirname`.
- Stat/IO safety: `llstat`, `safe_fgets`.
- String utilities: `strtrim`, fallback `strndup` (`strnlen` fallback).
- Command-style splitter: `wordsplit`, `wordsplit_free` (supports quotes and escaped quotes).

## Dependencies
- Standard libc and POSIX filesystem/syscall behavior.

## Integration Role
- Used by `ini.c`, `conf.c`, `check.c`, and other modules that need safe foundational primitives.

## Risks
- `wordsplit` quoting rules are custom and intentionally narrow; behavioral changes can break `XferCommand` parsing.
- `llstat` mutates path buffer temporarily; callers must pass mutable buffers.

## Study Notes
- `wordsplit` strips quote delimiters and unescapes quoted quote characters.
