# Research: sources/graphics/wlroots/include/interfaces/wlr_input_device.h

Source group: `group-022285-b703eddce1eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/include/interfaces/wlr_input_device.h`

### Purpose
Internal interface header for lifecycle management of `wlr_input_device` objects in wlroots. It exposes helper functions to initialize and finalize device state consistently across backend/input implementations.

### Important symbols / configuration
- `wlr_input_device_init(struct wlr_input_device *wlr_device, enum wlr_input_device_type type, const char *name)`
  - Contract (from comments): `wlr_device` must be non-null.
  - Sets core identity fields (`type`, `name`) and defaults `vendor`/`product` IDs to `0`.
  - Allocates memory for `name` (implies ownership transfer into the struct).
- `wlr_input_device_finish(struct wlr_input_device *wlr_device)`
  - Frees memory owned by the device and emits the destroy signal/event.

### Dependencies
- Includes `<wlr/types/wlr_input_device.h>` for:
  - `struct wlr_input_device`
  - `enum wlr_input_device_type`
  - Likely event/signal members used during destruction

### Integration role
Acts as a low-level lifecycle boundary between input backends/device creators and the rest of wlroots consumers. Backends should call `init` when constructing devices and `finish` during teardown so higher layers receive destroy notifications and memory ownership is handled uniformly.

### Risks
- Calling `init` with `NULL` device pointer violates stated precondition.
- Skipping `finish` risks leaks (allocated name and other owned fields) and missed destroy signaling.
- Double-finishing or use-after-finish can cause invalid memory/event behavior.
- Since vendor/product default to `0`, code that relies on real hardware IDs must set them later.

### Study notes
- This is an interface declaration only; implementation details (exact allocations, signaling order, idempotency) must be verified in the corresponding source file.
- When tracing bugs, confirm all backend-created `wlr_input_device` instances follow strict `init` → runtime use → `finish` lifecycle.

