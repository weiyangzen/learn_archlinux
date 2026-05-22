# Research: sources/base-system/bluez/mesh/mesh-io.c

## Purpose
Core mesh IO facade that owns the single active IO instance, chooses backend API (`mgmt`, `generic`, `unit`), and provides common callback registration/send/cancel wrappers.

## Important Symbols
- `table[]`: maps `enum mesh_io_type` to backend API objects.
- `default_io`: singleton active IO instance.
- `mesh_io_new()`: creation path with either explicit backend or auto-controller detection (`mesh_mgmt_list`).
- `ctl_alert()`: dynamic controller up/down callback that chooses MGMT vs generic backend.
- `mesh_io_register_recv_cb()` / `mesh_io_deregister_recv_cb()`: manages filter list and forwards to backend reg/dereg hooks.
- `mesh_io_send()` / `mesh_io_send_cancel()`: outgoing wrapper + local unprovisioned beacon loopback.
- `loop_unprv_beacon()`: synthetic local delivery of unprovisioned beacon packets every 500 ms.

## Dependencies
- Backend APIs: `mesh_io_mgmt`, `mesh_io_generic`, `mesh_io_unit`.
- Mesh controller discovery via `mesh_mgmt_list()`.
- Libell queues/timeouts.

## Integration Role
- Shared entry point used by higher mesh stack (`mesh.c`, `net.c`) for all radio transport actions.
- Maintains backend-agnostic RX filter semantics.

## Risks / Observations
- `mesh_io_destroy()` is empty; lifecycle cleanup depends on other paths and may leak if caller expects direct teardown.
- In `ctl_alert()`, condition `if (!up | pwr)` uses bitwise OR; behavior works for booleans but is unusual and easy to misread.
- Singleton design prevents multiple concurrent IO instances.

## Study Notes
- Auto mode prefers MGMT when controller advertises mesh support; otherwise falls back to generic if controller not powered.
- Loopback of unprovisioned beacon helps local client discovery without OTA dependency.
