# input.c Research

## Purpose
Provides Readline character intake pipeline: buffered/pushed input, file-descriptor polling, event hooks, timeout handling, and multibyte-aware key reading.

## Important Symbols / Config
- Hook function pointers:
  - `rl_event_hook`, `rl_signal_event_hook`, `rl_timeout_event_hook`, `rl_input_available_hook`
  - `rl_getc_function` (defaults to `rl_getc`).
- Input ring buffer state: `ibuffer[]`, `push_index`, `pop_index`, `ibuffer_len`.
- Timeout state:
  - `_keyboard_input_timeout`
  - `timeout_point`, `timeout_duration`
  - APIs: `rl_set_timeout`, `rl_timeout_remaining`, `_rl_timeout_init`, `_rl_timeout_select`, `_rl_timeout_handle_sigalrm`.
- Read APIs:
  - `rl_read_key`, `rl_getc`, `_rl_input_available`, `_rl_input_queued`
  - multibyte helpers `_rl_read_mbchar`, `_rl_read_mbstring`.

## Dependencies
- Signal/time/select infrastructure (`posixselect.h`, `posixtime.h`).
- Readline state machine flags/macros from `rlprivate.h`.
- Optional platform branches for Win32, MinGW, `FIONREAD`, nonblocking I/O.

## Integration Role
- Central low-level I/O layer used by command dispatch, search, macros, and paste handling.
- Enforces timeout abort semantics that can terminate current edit loop.

## Risks
- Many platform-specific branches; behavior drift across targets is likely.
- Signal interruption handling is subtle and tightly coupled with readline state flags.
- Mixing pushed input, macro input, and callback mode requires strict ordering.

## Study Notes
- `rl_read_key()` prioritizes pending input, then macro input, then hook-driven/event-driven reads.
- Timeouts can be implemented via `pselect/select` or `SIGALRM` fallback.
