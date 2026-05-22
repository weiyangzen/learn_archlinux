# Research: sources/base-system/attr/tools/setfattr.c

## Purpose
Implements `setfattr`, a Linux extended-attribute mutation tool that sets/removes attributes on files and can restore batches from a dump-style stream/file.

## Important Symbols / Config
- CLI specs:
  - `CMD_LINE_OPTIONS "n:x:v:h"` plus long-only `--restore`, `--raw`, `--version`, `--help`.
  - Usage modes split by `CMD_LINE_SPEC1` (set) and `CMD_LINE_SPEC2` (remove).
- Option state:
  - `opt_name`, `opt_value`, `opt_set`, `opt_remove`, `opt_restore`.
  - `opt_deref` default `1`; `-h` switches to l* xattr calls.
  - `opt_raw` bypasses decoding.
- Core helpers:
  - `do_setxattr` / `do_removexattr` pick deref/non-deref syscall pair.
  - `do_set(...)` central execution path for set/remove/restore actions.
  - `restore(...)` parses `# file: ...` blocks and `name=value` lines via `next_line`, `unquote`, then applies `do_set`.
  - `decode(...)` interprets value prefixes and escaping:
    - `0x` hex input.
    - `0s` base64 input.
    - quoted/unquoted text with C-style escape handling.
  - `hex_digit` and `base64_digit` provide strict character-class decoding.

## Dependencies
- Linux EA syscalls via `<sys/xattr.h>` (`setxattr/lsetxattr`, `removexattr/lremovexattr`).
- Internal utilities from `misc.h`: quote/unquote, line iteration, high-water allocation, localization helpers.
- Standard libc for getopt-long parsing and text/binary decode logic.

## Integration Role
Mutation counterpart to `getfattr`. Shares encoding conventions (`0x`/`0s`/quoted text) and compatible dump format, enabling round-trip workflows (`getfattr -d ...` -> `setfattr --restore=...`). Built as a standalone utility by `tools/Makemodule.am`.

## Risks
- `--restore` is executed while argument parsing proceeds; mixed-option invocation can have surprising sequencing effects if combined with file operands.
- Decoder emits generic `bad input encoding` without line/path attribution, making large restore-file debugging harder.
- Uses static decode buffers; non-reentrant by design.
- `do_set` applies `unquote(opt_name)` for every file operand; malformed quoting in names can propagate repeated failures across bulk operations.

## Study Notes
- Restore mode accepts `-` for stdin, useful for pipelines.
- Error strategy is accumulate-and-continue (`had_errors`), aligned with batch tooling expectations.
- `--raw` is important when callers already provide binary-safe argv encoding and do not want interpretation of prefixes/escapes.
