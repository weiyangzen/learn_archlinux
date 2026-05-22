# umask.def research

## Purpose
Implements `umask` builtin for displaying or setting file-creation mask in octal or symbolic form.

## Important symbols and behavior
- `umask_builtin`: handles `-S` symbolic output and `-p` reusable-format output.
- Numeric input path uses `read_octal`; invalid ranges rejected via `sh_erange`.
- Symbolic input path uses `symbolic_umask` + `parse_symbolic_mode` parser.
- `print_symbolic_umask`: emits `u=...,g=...,o=...` based on cleared permission bits.
- Symbolic parser supports `+`, `-`, `=`, who clauses (`a/u/g/o`), copies (`u/g/o`), and permission classes (`rwxXst` with guards).

## Dependencies
- System `umask(2)` + mode constants from stat headers.
- Internal helpers from `common.h`, `bashgetopt`, and mode/character macros.

## Integration role
- Affects default permissions for files/dirs created by shell and spawned processes.
- Reusable output mode supports state serialization in scripts.

## Risks
- Symbolic mode parsing is dense and easy to regress.
- `X`/special-bit semantics differ from chmod in umask context and require careful compatibility handling.

## Study notes
- Add test vectors for chained symbolic clauses (`u=rwx,g-w,o=` etc.) and `-p/-S` combined output.
