# Research: sources/base-system/bluez/mesh/model.h

## Purpose
Declares model-layer constants, callback interfaces, publication struct, and model management APIs.

## Important Symbols
- Limits: `MAX_MODEL_BINDINGS`, `MAX_MODEL_SUBS`.
- ID helpers: `IS_VENDOR`, `SET_ID`, `MODEL_ID`, `VENDOR_ID`.
- `struct mesh_model_pub`: publication destination/appkey/retransmit/TTL config.
- `struct mesh_model_ops`: internal model callback vtable (`recv/bind/pub/sub`).
- APIs for add/register/send/publish/bind/subscription/opcode/composition generation.

## Dependencies
- Relies on mesh node/net/app config types declared in other headers.

## Integration Role
- Contract used by config server logic, internal model implementations, and node lifecycle code.

## Risks / Observations
- Many APIs return mesh status codes but some return bool; callers must handle both conventions carefully.

## Study Notes
- Header captures nearly all operational knobs of model state management and is key for extending internal models.
