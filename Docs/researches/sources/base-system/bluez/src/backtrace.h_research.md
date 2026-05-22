# Research: sources/base-system/bluez/src/backtrace.h

## Purpose
Public declarations and assertion macro for BlueZ backtrace/assert diagnostics.

## Important symbols/config
- APIs: `btd_backtrace_init`, `btd_backtrace`, `btd_assertion_message_expr`.
- Macro: `btd_assert(expr)` expands to expression check plus assertion reporter.

## Dependencies
- Requires `<stdint.h>` for index type.

## Integration role
- Shared lightweight assert/debug entry point usable across daemon components.

## Risks
- Macro captures `__FILE__/__LINE__/__func__`; overuse in hot paths could affect performance in debug-heavy builds.

## Study notes
- Confirm current coding conventions for using `btd_assert` vs runtime error handling.
