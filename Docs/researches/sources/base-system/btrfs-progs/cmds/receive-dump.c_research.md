# receive-dump.c Research

## Purpose
Defines printer callbacks for send-stream decoding (`--dump` mode in `btrfs receive`). Converts stream operations into a readable one-line-per-op textual trace.

## Important Symbols / Config
- Path-safe print core: `__print_dump` + `PATH_CAT_OR_RET`.
- Mode variants: `PRINT_DUMP_NORMAL`, `PRINT_DUMP_SUBVOLUME`, `PRINT_DUMP_NONEWLINE`.
- Per-op callbacks (`print_subvol`, `print_snapshot`, `print_write`, `print_encoded_write`, `print_enable_verity`, etc.).
- Time formatting helper: `sprintf_timespec` used by `print_utimes`.
- Exported ops table: `struct btrfs_send_ops btrfs_print_send_ops`.

## Dependencies
- `common/send-stream.h` callback contract.
- path and string escaping utilities (`path_cat_out`, `string_print_escape_special*`).
- `uuid` and time conversion libc helpers.

## Integration Role
- Diagnostic/inspection surface for send streams without applying filesystem mutations.
- Invoked by `receive.c` when `--dump` is selected.

## Risks
- Output correctness depends on path concatenation and escaping; malformed stream paths trigger early errors.
- `localtime_r` conversion makes timestamp rendering locale/timezone dependent.

## Study Notes
- Follow formatting through `PRINT_DUMP*` macros first; all handlers route there.
- Compare with `receive.c` handlers to map printed metadata to actual mutation behavior.
