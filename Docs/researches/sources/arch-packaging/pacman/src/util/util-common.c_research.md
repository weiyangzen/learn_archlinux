# Research: sources/arch-packaging/pacman/src/util/util-common.c

## Purpose
Provides shared low-level utility functions used across pacman/libalpm userland code: path helpers, safe I/O wrappers, string trimming/duplication, and shell-like word splitting.

## Important Symbols / Config
- `hex_representation(const unsigned char *bytes, size_t size)`: converts byte buffer to lowercase hex string.
- `mbasename(const char *path)`: returns final path component pointer.
- `mdirname(const char *path)`: heap-allocates dirname-like string (`.` fallback, `/` handling).
- `llstat(char *path, struct stat *buf)`: `lstat` wrapper stripping trailing slashes to avoid unwanted symlink dereference behavior.
- `safe_fgets(char *s, int size, FILE *stream)`: retries `fgets` on `EINTR`, preserving prior stream-error state logic.
- `strtrim(char *str)`: in-place trim of leading/trailing whitespace; returns resulting length.
- Optional compatibility implementations under feature guards:
  - `strnlen` when `HAVE_STRNLEN` absent.
  - `strndup` when `HAVE_STRNDUP` absent.
- `wordsplit(const char *str)` / `wordsplit_free(char **ws)`: tokenizes space-separated words with quote and quote-escape handling.

## Dependencies
- Standard headers: `ctype.h`, `errno.h`, `stdlib.h`, `string.h`.
- Local declaration header: `util-common.h`.
- POSIX filesystem calls/types (`lstat`, `struct stat`) through included headers.

## Integration Role
Acts as a common portability and correctness layer: consolidates repeated routines and normalizes behavior differences across platforms/libc feature sets.

## Risks
- `llstat` mutates input buffer temporarily; callers must pass writable memory (not string literals).
- `wordsplit` handles only a narrow escape model (quotes and escaped quotes), not full shell grammar; misuse may cause parsing mismatches.
- Manual allocation paths in `wordsplit`/`strndup` require disciplined caller cleanup to avoid leaks.
- `strtrim` assumes mutable buffer and may shift memory with `memmove`.

## Study Notes
- `wordsplit` deliberately supports quoted segments and `\'`/`\"` escapes inside and outside quote runs.
- Error path in `wordsplit` leaves `errno` as set (notably `EINVAL` for unbalanced quotes) and frees partially built arrays safely.
- Compatibility guards show active support for environments lacking some libc helpers.
