# Research: sources/base-system/bluez/tools/mesh/cfgcli.h

## Purpose
Declares initialization and lifecycle API for the mesh configuration client module and shared callback types for key send/remove-node integration.

## Important Symbols
- `struct mesh_group` (address + 128-bit label).
- Callback typedefs:
- `key_send_func_t` for sending NetKey/AppKey operations.
- `delete_remote_func_t` for external node manager cleanup.
- API:
- `cfgcli_init(...)`
- `cfgcli_get_comp(...)`
- `cfgcli_cleanup()`

## Dependencies
- Depends on `model.h` (`struct model_info`) for returned model descriptor.

## Integration Role
Entry point used by higher-level mesh tool to register config-client model behavior, wire transport callbacks, and request composition reads.

## Risks
- Thin API offers limited observability (no explicit status callbacks for internal errors/timeouts besides shell output).

## Study Notes
- `cfgcli_init` returns `model_info`, aligning config client with generic model framework.
