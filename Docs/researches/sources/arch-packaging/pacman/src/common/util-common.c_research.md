# Research: sources/arch-packaging/pacman/src/common/util-common.c

## Purpose
Provides reusable C utility helpers used across pacman common/lib code: path manipulation, resilient I/O line reading, whitespace trimming, optional libc compatibility shims, and shell-like word splitting.

## Important Symbols and Behavior
- `hex_representation(const unsigned char *bytes, size_t size)`:
  - Allocates and returns lowercase hex string (`2*size+1`).
- `mbasename(const char *path)`:
  - Returns pointer to basename within original string (no allocation).
- `mdirname(const char *path)`:
  - Returns newly allocated dirname-like string; handles `NULL`, empty, no-slash, and root.
- `llstat(char *path, struct stat *buf)`:
  - `lstat` wrapper that strips trailing slashes temporarily to avoid undesired dereference behavior.
- `safe_fgets(char *s, int size, FILE *stream)`:
  - Retries interrupted reads (`EINTR`) and restores/clears error state appropriately.
- `strtrim(char *str)`:
  - In-place trim of leading/trailing whitespace; returns resulting length.
- Compatibility shims guarded by feature macros:
  - `strnlen` (static) when `HAVE_STRNLEN` absent.
  - `strndup` when `HAVE_STRNDUP` absent.
- Word splitting:
  - `char **wordsplit(const char *str)` parses whitespace-delimited tokens with support for single/double quotes and escaped quotes.
  - `void wordsplit_free(char **ws)` releases split vectors.

## Dependencies
- Internal header: `util-common.h`.
- C/POSIX: `ctype.h`, `errno.h`, `stdlib.h`, `string.h`, `fgets`, `lstat`, `realloc`, `memmove`, `isspace`.

## Integration Role
This module underpins both config parsing (`safe_fgets`, `strtrim`) and broader package manager behavior needing robust string/path handling. It centralizes common logic to reduce duplicated low-level code in pacman/alpm components.

## Risks and Edge Cases
- `wordsplit` complexity is highest-risk area:
  - Handles escaped quotes but not general shell escaping/substitution; semantics are intentionally limited.
  - Returns `EINVAL` for unbalanced quotes; callers must propagate/handle.
- `llstat` mutates input buffer temporarily; requires mutable path string and is unsafe with string literals.
- Allocation-heavy helpers (`hex_representation`, `mdirname`, `wordsplit`) require strict caller free discipline.
- `strtrim` operates in place and may memmove content; callers should avoid const/shared buffers.

## Study Notes
- `safe_fgets` is specifically defensive around signal interruption and stream error flags.
- Feature macro guards show portability intent across libc environments.
- `wordsplit` returns NULL-terminated vector and uses manual cleanup path before terminator append.
