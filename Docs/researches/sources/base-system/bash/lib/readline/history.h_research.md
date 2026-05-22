# history.h Research

## Purpose
Public GNU History API and type definitions for embedding/managing command history and history expansion.

## Important Symbols / Config
- Primary types:
  - `HIST_ENTRY { line, timestamp, data }`
  - `HISTORY_STATE { entries, offset, length, size, flags }`
- Feature/version constants: `HS_HISTORY_VERSION`, `HS_STIFLED`, `HISTENT_BYTES`.
- Public API families:
  - Session/state: `using_history`, `history_get_history_state`, `history_set_history_state`
  - List mutation/navigation/search
  - File I/O (`read_history`, `write_history`, `append_history`, truncate)
  - Expansion/token APIs (`history_expand`, `history_arg_extract`, `history_tokenize`, ...)
- Exposed globals controlling behavior (expansion chars, delimiters, timestamp options, counters).

## Dependencies
- `rlstdc.h`/`rltypedefs.h` for exported callback function pointer types.
- `<time.h>` for `time_t` API.

## Integration Role
- Stable interface consumed by Readline internals and external applications (shells, REPLs).
- Declares configuration globals that tune runtime behavior without recompilation.

## Risks
- Global-variable-based configuration can lead to surprising cross-component interactions.
- Caller must observe memory ownership for returned/removed history entries.

## Study Notes
- Header includes both mainstream APIs and some legacy/back-compat fields (`max_input_history`).
