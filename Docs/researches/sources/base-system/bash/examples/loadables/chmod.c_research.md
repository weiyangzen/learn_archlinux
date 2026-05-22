# Research: sources/base-system/bash/examples/loadables/chmod.c

## Purpose
Implements `chmod` builtin supporting octal and symbolic mode changes over file arguments.

## Important Symbols/Config
- Accepts option scan but intentionally falls back (`EX_DISKFALLBACK`) for unsupported flag set.
- Uses `read_octal` or `parse_symbolic_mode`; symbolic mode is applied relative to current file mode bits.
- Iterates files with `stat` then `chmod` and accumulates failure status.

## Dependencies
- `parse_symbolic_mode` from Bash codebase, `stat/chmod` syscalls, Bash error helpers.

## Integration Role
Internal chmod-like primitive for scripts where process startup cost matters.

## Risks
- Option behavior is intentionally incomplete relative to GNU `chmod` (`-R`, symlink handling, etc.).
- Docs/usage can imply features that are forwarded to disk fallback rather than handled directly.

## Study Notes
Shows hybrid strategy: builtin handles simple path, delegates advanced semantics to external command via fallback code.
