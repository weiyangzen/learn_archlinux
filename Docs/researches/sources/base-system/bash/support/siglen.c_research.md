# Research: `sources/base-system/bash/support/siglen.c`

## Purpose
Computes the maximum length of `strsignal(i)` strings across `0..NSIG-1`, optionally printing each length/message pair.

## Important Symbols / Config
- Verbose switch: `-l` prints per-signal line `length<TAB>message`.
- Final output: one integer (`longest`).
- Iteration bound: `NSIG`.

## Dependencies
- C library: `<signal.h>` (`strsignal`, `NSIG`), plus stdio/string/stdlib.

## Integration Role
A tiny measurement utility likely used for formatting/alignment decisions in signal-related generated artifacts or diagnostics.

## Risks
- Output depends on libc locale/message catalog.
- `NSIG` semantics vary by platform.

## Study Notes
- Minimal tool with deterministic control flow; exits `0` after printing result.
