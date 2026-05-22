# reflink.c Research

## Purpose
Scaffold for `btrfs reflink clone` command and range-spec parsing; intended to perform extent clone operations across source/target files.

## Important Symbols / Config
- `struct reflink_range` (from/length/to, `same_file`, list linkage).
- `parse_reflink_range("SRCOFF:LENGTH:DESTOFF")` with size-suffix parsing.
- `cmd_reflink_clone` parses `-s`/`-r` range options and iterates ranges.
- `reflink_apply_range(...)` currently hardcoded to `-EOPNOTSUPP` (not implemented).

## Dependencies
- list helpers (`kernel-lib/list.h`)
- numeric parsing (`arg_strtou64_with_suffix`)
- command/help framework.

## Integration Role
- Exposes CLI surface but currently does not execute reflink clone ioctls; behaves as a placeholder.

## Risks
- Functional gap: target fd is never opened (apparent bug) and apply function is stubbed, so command is effectively non-operational.
- Parse routine uses fixed temporary buffer and exits process on malformed spec.

## Study Notes
- If implementing, start with `reflink_apply_range` and target open path.
- Verify range semantic consistency between `-s` and `-r` modes before wiring kernel clone ioctls.
