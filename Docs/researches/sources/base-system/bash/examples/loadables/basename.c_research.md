# Research: sources/base-system/bash/examples/loadables/basename.c

## Purpose
`basename` builtin implementing POSIX basename path reduction semantics.

## Important Symbols/Config
- `basename_builtin` strips trailing slashes, extracts final path component, optionally removes suffix.
- Uses `no_options`/`loptend` with strict arg count enforcement.

## Dependencies
- Bash builtin framework plus C string utilities.

## Integration Role
Process-free replacement for external `basename` command in scripts.

## Risks
- Modifies input word buffer in place (`string[slen]='\0'`), relying on mutable argument storage.

## Study Notes
Clear compact example of POSIX text-algorithm implementation in a loadable builtin.
