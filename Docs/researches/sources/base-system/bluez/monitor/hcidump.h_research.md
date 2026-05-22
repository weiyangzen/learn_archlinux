# Research: sources/base-system/bluez/monitor/hcidump.h

## Purpose
Declares fallback tracing initializer for legacy hcidump-style capture.

## Important Symbols / Config
- `int hcidump_tracing(void);`

## Dependencies
- None beyond standard C includes in implementation.

## Integration Role
- Called by control-plane tracing logic as compatibility backend.

## Risks
- Single entrypoint hides significant internal complexity; caller only receives success/failure.

## Study Notes
- Tight header indicates module is internal fallback, not general API surface.
