# Research: sources/base-system/bash/lib/readline/examples/rl-callbacktest.c

## Purpose
Minimal callback-interface test harness using `select()`-driven event loop and SIGWINCH handling.

## Important Symbols/Config
- `rl_callback_handler_install(prompt, cb_linehandler)` installs line callback.
- `cb_linehandler()` handles EOF/`exit`, records history, echoes input.
- Event loop waits on `fileno(rl_instream)` and calls `rl_callback_read_char()`.
- Window-resize path:
  - Signal handler sets `sigwinch_received` flag.
  - Main loop calls `rl_resize_terminal()` when flagged.
- Cleanup on exit: `rl_callback_handler_remove()`.

## Dependencies
- POSIX `select`, signals, `errno` behavior (`EINTR` handling).
- Readline + history headers.

## Integration Role
Reference for integrating Readline into applications that already own the main loop and need non-blocking behavior.

## Risks
- Simple signal handling uses globals; would need stronger synchronization in complex apps.
- Assumes single input source and straightforward terminal ownership model.

## Study Notes
- Shows correct pattern of deferring heavy resize logic out of signal handler into main loop.
