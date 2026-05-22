# Research: sources/base-system/bluez/src/textfile.c

## Purpose
Implements low-level key/value text file storage primitives with file locking, mmap-based parsing, and in-place key update/delete behavior.

## Important symbols/config
- Path helpers: `create_filename`, `create_name`, `create_file` with `STATE_DIRECTORY` override and `STORAGEDIR` fallback.
- Core operations: `textfile_put`, `textfile_get`, `textfile_del`, `textfile_foreach`.
- Internal routines: `find_key`, `write_key`, `read_key`, `create_dirs`.
- File discipline: shared/exclusive `flock`, `fdatasync`, `mmap` parsing/writes.

## Dependencies
- POSIX file APIs (`open`, `ftruncate`, `mmap`, `flock`, etc.).

## Integration role
Foundational persistence utility used by legacy BlueZ config/storage code.

## Risks
- Custom line format parser assumes `key value` with newline delimiters; malformed files produce `EILSEQ` style failures.
- Mixed use of mmap/private copies and truncate+rewrite is subtle; corruption risk rises if callers bypass helper conventions.

## Study notes
- Keys are matched at line starts and can support case-insensitive search internally (not exposed by public wrappers).
- `textfile_foreach` invokes callback per parsed line and allocates temporary key/value buffers each iteration.
