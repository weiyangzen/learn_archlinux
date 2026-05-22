# Research: sources/base-system/bluez/mesh/mesh-mgmt.h

## Purpose
Header for mesh MGMT controller discovery and command/notification wrapper API.

## Important Symbols
- `mesh_mgmt_read_info_func_t`: callback signature for controller availability updates.
- `mesh_mgmt_list()`, `mesh_mgmt_send()`, `mesh_mgmt_register()`, `mesh_mgmt_unregister()`, `mesh_mgmt_clear()`, `mesh_mgmt_destroy()`.

## Dependencies
- MGMT callback typedefs (`mgmt_request_func_t`, `mgmt_notify_func_t`, etc.) from shared mgmt headers.

## Integration Role
- Consumed mainly by IO layer (`mesh-io.c`, `mesh-io-mgmt.c`) for controller orchestration.

## Risks / Observations
- Header lacks include guards; assumes controlled inclusion patterns in project build.

## Study Notes
- Provides a focused API surface so upper modules do not depend on full MGMT internals.
