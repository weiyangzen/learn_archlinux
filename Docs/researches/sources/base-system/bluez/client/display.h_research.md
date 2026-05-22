# display.h research

## Purpose
Declares console color macros and prompt/print utilities used by bt-shell components.

## Important symbols and config
- ANSI color macros: `COLOR_OFF`, `COLOR_RED`, `COLOR_GREEN`, etc.
- Print helpers:
  - `rl_printf(const char *fmt, ...)`
  - `rl_hexdump(const unsigned char *buf, size_t len)`
- Prompt callback type and APIs:
  - `typedef void (*rl_prompt_input_func)(const char *input, void *user_data);`
  - `rl_prompt_input(...)`
  - `rl_release_prompt(...)`

## Dependencies
- Requires `size_t` and variadic formatting context from including translation units.

## Integration role
Shared UX contract for interactive command modules requiring non-disruptive terminal output.

## Risks and caveats
- ANSI color macros assume a terminal that supports escapes.

## Study notes
- Function attributes include printf-style format checking for `rl_printf`.
