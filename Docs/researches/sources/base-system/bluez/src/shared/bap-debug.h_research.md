# Research: `sources/base-system/bluez/src/shared/bap-debug.h`

## Purpose
Declares public BAP debug decode helpers for LTV-formatted capability/config/metadata payloads.

## Important Symbols / Configuration
- `bt_bap_debug_caps(void *data, size_t len, util_debug_func_t func, void *user_data)`
- `bt_bap_debug_config(...)`
- `bt_bap_debug_metadata(...)`

## Dependencies
- Uses shared utility debug callback type (`util_debug_func_t`) from util headers included by consumers.

## Integration Role
- Lightweight shared interface consumed by BAP core, profile layers, monitor tooling, and client commands.

## Risks / Observations
- Header is minimal and assumes caller passes valid buffer/length and callback.

## Study Notes
- All three functions return `bool` indicating parse success/failure from table-driven LTV decoder.
