# Research: sources/base-system/bash/lib/readline/callback.c

## Purpose
Implements callback/event-loop mode for Readline so applications can drive line editing incrementally (e.g., from `select`/poll loops) instead of blocking `readline()`.

## Important Symbols / Config
- Global callback plumbing:
  - `_rl_callback_func`, `_rl_callback_data`
  - `rl_vcpfunc_t *rl_linefunc`
  - `int rl_persistent_signal_handlers`
- Lifecycle APIs:
  - `rl_callback_handler_install(prompt, linefunc)`
  - `rl_callback_read_char()`
  - `rl_callback_handler_remove()`
  - cleanup helper `rl_callback_sigcleanup()`
- Internal state handling:
  - static `in_handler` tracks terminal/signal prep status.
  - Uses setjmp/sigsetjmp with `_rl_top_level` for nonlocal error/timeout recovery.

## Dependencies
- Guarded by `READLINE_CALLBACKS` compile option.
- Depends on core internal state machines in `rlprivate.h` (`RL_STATE_*`, incremental search, vi motion, numeric arg, multikey, macro input).
- Signal behavior depends on `HANDLE_SIGNALS` and caller’s callback cadence.

## Integration Role
Provides non-blocking integration surface for GUI/TUI/network apps that multiplex input sources but still want full Readline editing semantics.

## Risks
- If `rl_persistent_signal_handlers` is enabled, signals may be effectively deferred until next callback, potentially conflicting with host app expectations.
- Reentrancy/recursive calls can occur when pending input and state transitions chain.
- Cleanup ordering is sensitive: terminal deprep, undo teardown, and state flags must remain synchronized.

## Study Notes
- Function explicitly handles many transient states (`ISEARCH`, `NSEARCH`, `VIMOTION`, `NUMERICARG`, `MULTIKEY`, `CHARSEARCH`).
- After line completion, it invokes user callback then primes next prompt unless handler removed.
- Good reference when embedding Readline in event-driven programs.
