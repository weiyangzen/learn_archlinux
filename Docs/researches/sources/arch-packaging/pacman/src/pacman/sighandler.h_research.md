# Research: sources/arch-packaging/pacman/src/pacman/sighandler.h

## Purpose
Declares signal handler installation/removal APIs used by main executable.

## Important Symbols
- `install_segv_handler`
- `install_winch_handler`
- `install_soft_interrupt_handler`
- `remove_soft_interrupt_handler`

## Dependencies
- None at header level.

## Integration Role
- Used by `pacman.c` lifecycle to set up runtime safety and UX behavior.

## Risks
- Contract changes can affect startup/shutdown ordering in main.

## Study Notes
- Focused interface keeps signal internals encapsulated in `sighandler.c`.
