# Research: sources/graphics/wlroots/types/ext_image_capture_source_v1/foreign_toplevel.c

Source group: `group-022317-75f294c58a44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/types/ext_image_capture_source_v1/base.c`

- **Purpose:** Core lifecycle/utilities for `wlr_ext_image_capture_source_v1` objects and their Wayland resources. Also computes capture constraints (size, SHM format, DMA-BUF formats) from a swapchain.
- **Important symbols/config:**
  - `wlr_ext_image_capture_source_v1_init/finish`: initialize signals/resources and enforce listener cleanup with `assert`.
  - `wlr_ext_image_capture_source_v1_create_resource`: binds protocol resource (`ext_image_capture_source_v1_interface`) to a source or NULL placeholder.
  - `wlr_ext_image_capture_source_v1_set_constraints_from_swapchain`: sets `width/height`, `shm_formats`, `dmabuf_device`, `dmabuf_formats`, then emits `constraints_update`.
  - Fallback DMA-BUF formats are hardcoded: `DRM_FORMAT_ARGB8888`, `DRM_FORMAT_XRGB8888`.
  - Cursor helpers: `wlr_ext_image_capture_source_v1_cursor_init/finish`.
- **Dependencies:** Wayland resource/signal primitives, wlroots renderer/swapchain/buffer/texture APIs, DRM format helpers, `fstat` for DRM device id.
- **Integration role:** Shared base used by specialized sources (output, scene, foreign-toplevel manager acceptance path). Centralizes resource bookkeeping and format negotiation behavior.
- **Risks/edge cases:**
  - Strong reliance on `assert` for contract correctness (bad resource type/listener leaks crash in debug builds).
  - If SHM format probing fails, old `shm_formats` can remain unchanged.
  - DMA-BUF constraints update only when allocator caps and DRM fd are valid; stale/empty DMA-BUF set possible otherwise.
- **Study notes:** This file defines the protocol-facing invariants every source implementation depends on: resource lifetime, signal semantics, and “what buffer formats clients may request”.

## `sources/graphics/wlroots/types/ext_image_capture_source_v1/foreign_toplevel.c`

- **Purpose:** Implements manager global for creating image-capture sources from foreign toplevel handles via protocol `ext_foreign_toplevel_image_capture_source_manager_v1`.
- **Important symbols/config:**
  - Manager version cap: `FOREIGN_TOPLEVEL_IMAGE_SOURCE_MANAGER_V1_VERSION 1`.
  - `foreign_toplevel_manager_handle_create_source`: validates toplevel resource, emits `capture_request` event with `{toplevel_handle, client, new_id}`.
  - `wlr_ext_foreign_toplevel_image_capture_source_manager_v1_request_accept`: helper for compositor code to accept request by creating source resource.
  - Display teardown via `foreign_toplevel_manager_handle_display_destroy` emits `destroy` and frees manager/global.
- **Dependencies:** Wayland global/resource APIs, wlroots foreign toplevel handle API, base source resource creator.
- **Integration role:** Policy hook layer: compositor listens to `capture_request` and decides whether/which `wlr_ext_image_capture_source_v1` to grant.
- **Risks/edge cases:**
  - Invalid toplevel resource still returns a valid protocol object backed by `NULL` source (client-visible no-op/stopped behavior depends on downstream handling).
  - No built-in authorization checks; security policy must be implemented by listeners handling `capture_request`.
- **Study notes:** This file is intentionally thin; the real access-control and source selection logic is external via emitted events.

## `sources/graphics/wlroots/types/ext_image_capture_source_v1/output.c`

- **Purpose:** Output-backed capture source implementation (full output frames + pointer cursor sub-source), plus manager global for creating per-output sources.
- **Important symbols/config:**
  - Manager version cap: `OUTPUT_IMAGE_SOURCE_MANAGER_V1_VERSION 1`.
  - `wlr_ext_output_image_capture_source_v1` stores output linkage, addon lifetime, cursor source, and start/stop lock state.
  - `output_source_start/stop`: refcounted `num_started`; locks attach-render and optionally software cursors.
  - `source_handle_output_commit`: on output commits, updates constraints for mode/format/enabled changes and emits frame events on buffer commits with damage region.
  - Cursor path: `output_cursor_source_*` tracks visibility/position/hotspot, emits update/frame events, handles previous buffer release listener.
  - `wlr_output_try_from_ext_image_capture_source_v1`: downcast helper by impl pointer check.
- **Dependencies:** wlroots output internals, swapchain/configure helpers, copy-capture API, addon framework, pixman damage regions, Wayland signals/listeners.
- **Integration role:** Main compositor capture backend for physical/logical outputs; reuses one source per output through `wlr_addon_find`, then serves multiple client resources.
- **Risks/edge cases:**
  - Seat is ignored in cursor source (`TODO: handle seat`), so multi-seat pointer capture semantics are incomplete.
  - Cursor copy uses `cursor_front_buffer`; timing/availability races are handled minimally (fail as STOPPED if absent).
  - Start/stop lock behavior depends on balanced calls; mismatches would keep output locks active.
- **Study notes:** This file couples capture cadence to output commit flow; frame emission is event-driven by compositor output pipeline rather than polling.

## `sources/graphics/wlroots/types/ext_image_capture_source_v1/scene.c`

- **Purpose:** Creates a virtual output/backend to capture a `wlr_scene_node` subtree as an image-capture source, independent of a real display output.
- **Important symbols/config:**
  - `scene_node_source` embeds `wlr_backend`, `wlr_output`, `wlr_scene_output`, plus listeners for node/output lifecycle.
  - Extents logic: `_get_scene_node_extents` + `get_scene_node_extents` recursively compute bounding box for tree/rect/buffer nodes.
  - Rendering path: `source_render` repositions `scene_output`, sets custom mode to extents, builds/commits state.
  - Output impl:
    - `output_test` validates supported state bits, buffer size, and source box.
    - `output_commit` emits capture frame events (damage-aware) from committed buffer.
  - Factory: `wlr_ext_image_capture_source_v1_create_with_scene_node(...)` wires backend/output/render/scene_output and listeners.
- **Dependencies:** wlroots backend/output/scene internals, allocator/renderer, output state helpers, pixman damage, monotonic clock.
- **Integration role:** Enables capture of arbitrary scene graph content as if it were rendered to an offscreen output; feeds standard capture-source API.
- **Risks/edge cases:**
  - Extents initialization (`INT_MAX/INT_MIN`) can produce invalid dimensions if no renderable children are found.
  - `last_output_num` is static global counter, not synchronized for multi-threaded creation.
  - Render failures currently only log/return (`TODO: send failure`), so clients may see silent stalls.
- **Study notes:** This is an adapter from scene graph semantics to output semantics; understanding `wlr_scene_output_build_state` and output commit callbacks is key to tracing frame production.

