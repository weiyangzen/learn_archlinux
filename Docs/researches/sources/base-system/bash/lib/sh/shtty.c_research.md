# Research: sources/base-system/bash/lib/sh/shtty.c

## Purpose
TTY abstraction layer for terminal mode capture and mode switching (cbreak/noecho/etc.).

## Important symbols/config
- State management:
  - `ttsave`, `ttrestore`, `ttattr`.
  - static snapshots `ttin`, `ttout`, flag `ttsaved`.
- Primitive wrappers: `ttgetattr`, `ttsetattr` across `termios` / `termio` / legacy ioctl variants.
- Mode mutators:
  - one-char (`tt_setonechar`, `ttonechar`)
  - no-echo (`tt_setnoecho`, `ttnoecho`)
  - eight-bit (`tt_seteightbit`, `tteightbit`)
  - non-canonical (`tt_setnocanon`, `ttnocanon`)
  - cbreak (`tt_setcbreak`, `ttcbreak`)

## Dependencies
- `shtty.h` abstraction macros/types.

## Integration role
Used by interactive shell flows (line editing, prompt input modes, secure input scenarios).

## Risks
- Global static state means nested/overlapping mode operations are delicate.
- Behavior varies by terminal driver macro path.

## Study notes
Mode setters intentionally modify a provided `TTYSTRUCT`, then applied with corresponding `ttfd_*` wrapper.
