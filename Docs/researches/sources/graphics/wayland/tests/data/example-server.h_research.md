# Research: sources/graphics/wayland/tests/data/example-server.h

Source group: `group-022265-89a280c46838`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wayland/tests/data/example-server.h`

**Purpose**
- Generated-style Wayland server protocol header used as scanner test data (`/* SCANNER TEST */`), not hand-authored application logic.
- Defines server-side ABI surface for core `wl_*` protocol objects: interface descriptors, request vtables, event opcodes, version gates, enums, and inline event send helpers.
- Embeds protocol documentation/comments, making it both a compile-time contract and a doc fixture.

**Important symbols / configuration**
- Include guards and C++ boundary: `WAYLAND_SERVER_PROTOCOL_H`, `extern "C"`.
- Global interface descriptors: `extern const struct wl_interface wl_*_interface;`.
- Request handler structs per object (`struct wl_display_interface`, `wl_surface_interface`, etc.) with function-pointer signatures `(wl_client*, wl_resource*, ...)`.
- Event opcode macros per interface (`WL_*` constants) and feature/version gates (`*_SINCE_VERSION`).
- Protocol error/flag/value enums plus validators:
  - `enum wl_*` and `static inline bool wl_*_is_valid(uint32_t value, uint32_t version)`.
- Server->client emit helpers: `wl_*_send_*()` wrappers over `wl_resource_post_event(...)`.

**Dependencies**
- Direct includes: `<stdint.h>`, `<stddef.h>`, `"wayland-server.h"`.
- Relies on Wayland server core types/APIs from `wayland-server.h`: `wl_client`, `wl_resource`, `wl_interface`, `wl_fixed_t`, `wl_array`, `wl_resource_post_event`.
- Uses `bool` in validators; availability is implicitly expected via included Wayland headers/toolchain setup.

**Integration role**
- Serves as a canonical expected output/input artifact in scanner/protocol-generation tests under `tests/data`.
- Encodes how generated server headers should look: naming conventions, ABI signatures, enum validation helpers, and versioned protocol evolution.
- Useful reference fixture for validating compatibility-sensitive changes in code generators.

**Risks**
- High drift risk if Wayland XML/protocol versions evolve but fixture is not refreshed; tests may fail or validate outdated behavior.
- Manual edits are brittle: this file is large, repetitive, and generator-shaped; small opcode/version mistakes can silently break protocol expectations.
- Version-gated semantics are subtle (`*_SINCE_VERSION`, `*_is_valid`); incorrect gating causes runtime protocol errors.
- Role/state rules (e.g., surface roles, drag-and-drop state, sub-surface sync/desync) are strict and easy to violate in server implementations.

**Study notes**
- Read by pattern, not linearly:
  - Interface descriptor declaration -> request vtable -> event IDs -> `SINCE_VERSION` macros -> `send_*` wrappers.
- Track lifecycle-heavy interfaces first: `wl_display`, `wl_registry`, `wl_surface`, `wl_data_*`, `wl_subsurface`.
- Pay special attention to:
  - `wl_surface` double-buffered state semantics.
  - DnD action negotiation (`wl_data_offer`/`wl_data_source`/`wl_data_device_manager` bitmasks and versioning).
  - Input/output capability enums and versioned event additions (`wl_pointer`, `wl_keyboard`, `wl_touch`, `wl_output`).

