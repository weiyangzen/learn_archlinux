# util.h Research

## Purpose
Declares core utility macros, constants, and helper prototypes used across libalpm.

## Important Symbols / Config
- Memory/assert/error macros: `MALLOC`, `CALLOC`, `REALLOC`, `STRDUP`, `FREE`, `ASSERT`, `RET_ERR`, `GOTO_ERR`.
- Handle-validation macro: `CHECK_HANDLE`.
- I/O constants/macros: `ALPM_BUFFER_SIZE`, `OPEN`, `O_BINARY` compatibility.
- Internationalization macro `_()` via `dgettext` when `ENABLE_NLS`.
- Export attribute macro `SYMEXPORT`, plus `UNUSED`.
- `archive_read_buffer` struct for `_alpm_archive_fgets` state.
- Declares broad utility API surface used in file/path/archive/chroot/cache/hash/parse patterns.

## Dependencies
- Core ALPM headers (`alpm.h`, `handle.h`, `package.h`, `alpm_list.h`), libarchive, libc headers.

## Integration Role
Shared contract and macro toolkit that standardizes error handling, allocation behavior, and utility entry points.

## Risks
- Macro-heavy design can obscure control flow and side effects if misused.
- Error macros mutate `handle->pm_errno`; caller assumptions must align.

## Study Notes
Understanding these macros is prerequisite for reading most `.c` files; many functions rely on macro-driven early exits.
