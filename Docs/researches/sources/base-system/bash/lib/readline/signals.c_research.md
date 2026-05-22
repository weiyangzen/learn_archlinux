# Research: sources/base-system/bash/lib/readline/signals.c

## Purpose
Implements Readline signal integration: installing handlers, deferring safe handling, tty cleanup/reset, and signal-character echo.

## Important Symbols / Config
- Public control APIs: `rl_set_signals`, `rl_clear_signals`, `rl_cleanup_after_signal`, `rl_reset_after_signal`, `rl_free_line_state`, `rl_check_signals`, `rl_pending_signal`, `rl_echo_signal_char`.
- Internal handlers: `rl_signal_handler` (cheap catcher), `_rl_signal_handler`/`_rl_handle_signal` (safe-path processing), `rl_sigwinch_handler`.
- State globals: `_rl_caught_signal`, `_rl_handling_signal`, `_rl_sigcleanup`, `_rl_sigcleanarg`, `_rl_echoctl`, `rl_catch_signals`, `rl_catch_sigwinch`.
- Blocking helpers: `_rl_block_sigint/_release_sigint`, `_rl_block_sigwinch/_release_sigwinch`.

## Dependencies
- `readline.h`, `history.h`, `rlprivate.h`, platform signal APIs (`sigaction`/legacy).

## Integration Role
Central coordinator for keeping readline/editor/tty state consistent across async events and job-control transitions.

## Risks
- Signal semantics vary by platform branch; subtle mask/handler interactions are easy to regress.
- Resending signals to self after cleanup must preserve application handler expectations.
- Non-`sig_atomic_t` comment notes potential type purity tradeoff (`int volatile` used for portability simplicity).

## Study Notes
- Design splits capture vs handling to avoid unsafe work directly in async signal context.
- `SIGWINCH` is special-cased to resize and optionally notify hooks.
