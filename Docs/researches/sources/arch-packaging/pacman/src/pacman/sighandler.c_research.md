# Research: sources/arch-packaging/pacman/src/pacman/sighandler.c

## Purpose
Provides signal handling for interruption, segmentation faults, and terminal resize behavior.

## Important Symbols
- Install/remove APIs: `install_soft_interrupt_handler`, `remove_soft_interrupt_handler`, `install_segv_handler`, `install_winch_handler`.
- Handlers:
  - `soft_interrupt_handler` for `SIGINT/SIGHUP` (interrupt transaction or unlock/exit).
  - `segv_handler` for controlled messaging then re-raise to preserve core dump behavior.
  - `winch_handler` to reset cached terminal width.
- Utility: `xwrite` (EINTR-safe writes), `_reset_handler`.

## Dependencies
- libalpm transaction interrupt/unlock APIs.
- console helpers for cursor placement/showing and column cache reset.

## Integration Role
- Installed early in `pacman.c` to protect DB lock consistency and terminal state during abnormal termination.

## Risks
- Signal-handler context is constrained; only async-signal-safe behavior is safe, so future edits require caution.

## Study Notes
- Soft interrupt attempts graceful transaction interruption before hard exit.
