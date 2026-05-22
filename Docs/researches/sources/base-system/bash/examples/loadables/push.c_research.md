# Research: sources/base-system/bash/examples/loadables/push.c

## Purpose
`push` builtin forks a child shell session that runs interactively until exit, then returns child status.

## Important Symbols/Config
- Uses `make_child`, adjusts shell vars (`SHLVL`, `$$`, `PPID`, `$!`), reinitializes job control/signals, enters `reader_loop`.
- Parent waits with `wait_for` after `stop_pipeline`.

## Dependencies
- Deep Bash internals: job control, shell lifecycle, reader loop, exit handling.

## Integration Role
Provides nested shell experience akin to historical TOPS-20 “push” semantics.

## Risks
- Strong coupling to job-control internals; fragile under refactors.
- Interactive assumptions may be surprising in non-interactive scripts.

## Study Notes
One of the strongest examples here of builtin code that manipulates full shell runtime state.
