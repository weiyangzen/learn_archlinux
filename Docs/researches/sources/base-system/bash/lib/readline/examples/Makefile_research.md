# Research: sources/base-system/bash/lib/readline/examples/Makefile

## Purpose
Build script for selected Readline example executables in the `examples` directory.

## Important Symbols/Config
- `EXECUTABLES = fileman rltest rl` (default `all` target builds only these).
- `CFLAGS = -g -I../.. -I.. -DREADLINE_LIBRARY` builds against in-tree headers.
- `LDFLAGS = -g -L..` links against in-tree library directory.
- Explicit link targets add `-lreadline -ltermcap`.
- Includes a `rlcat` target but it is not in `EXECUTABLES`.

## Dependencies
- Requires C compiler (`$(CC)`), Readline library artifacts, and termcap.
- Assumes source tree layout where includes/libraries exist in parent dirs.

## Integration Role
Demonstrates canonical in-tree build wiring for Readline sample programs and how to compile with `READLINE_LIBRARY` defined.

## Risks
- `-ltermcap` may be unavailable on some systems (often replaced by ncurses/terminfo libs).
- Not all example programs are part of `all`, so users may assume missing binaries were built.

## Study Notes
- Helpful as a migration reference when porting examples to modern build systems (CMake/Meson).
