# Research: sources/graphics/wlroots/types/output/swapchain.c

Source group: `group-022318-cce4a22954ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/wlroots/types/output/cursor.c](/home/sansha/Github/learn_archlinux/sources/graphics/wlroots/types/output/cursor.c)
- **Purpose:** Manages output cursors end-to-end, including hardware cursor attempts, software fallback rendering, movement, visibility/damage tracking, and cursor color transform handling.
- **Important symbols/config:**
  - `output_set_hardware_cursor`, `output_move_hardware_cursor`, `output_disable_hardware_cursor`
  - `wlr_output_lock_software_cursors` with `software_cursor_locks` and env-driven forcing from output init path
  - `render_cursor_buffer` builds cursor buffers via `cursor_swapchain`, applies transform/hotspot and optional syncobj wait (`wait_timeline`, `wait_point`)
  - `output_cursor_set_texture`, `wlr_output_cursor_set_buffer`, `wlr_output_cursor_move`, create/destroy lifecycle
  - `output_cursor_refresh_color_transform` derives sRGB->output transform pipeline from image description metadata
- **Dependencies:** `wlr_output` backend impl hooks (`set_cursor`, `move_cursor`, `get_cursor_formats`, `get_cursor_sizes`), renderer/allocator/swapchain APIs, pixman regions, wl_signals, DRM syncobj timeline, color transform utilities.
- **Integration role:** Bridges compositor cursor state with backend cursor planes; when hardware path fails or is locked, composes cursor as a software texture in regular render passes (`wlr_output_add_software_cursors_to_render_pass`).
- **Risks:** Coordinate scaling/rounding and transform composition can misplace hotspots; frequent hardware/software fallback may cause churn; strict lifetime/refcount handling is critical (`buffer` locks, texture ownership, renderer destroy listener).
- **Study notes:** Read with `output.c` state/image-description commit logic and `render.c` format/swapchain helpers to understand when cursor planes are viable.

### [sources/graphics/wlroots/types/output/output.c](/home/sansha/Github/learn_archlinux/sources/graphics/wlroots/types/output/output.c)
- **Purpose:** Core output object lifecycle and state commit pipeline: Wayland `wl_output` global/resource handling, validation, apply/commit events, frame/present scheduling, and output capability gating.
- **Important symbols/config:**
  - `OUTPUT_VERSION 4`, `output_bind`, `wlr_output_create_global`, `wlr_output_destroy_global`
  - Commit flow: `output_compare_state` -> `output_basic_test` -> `output_prepare_commit` -> backend `impl->commit` -> `output_apply_commit` -> `output_send_commit_event`
  - Scheduling: `wlr_output_schedule_done`, `wlr_output_schedule_frame`, deferred present (`output_defer_present`)
  - Geometry/mode/scale/resource broadcasts: `send_geometry`, `send_current_mode`, `send_scale`, `send_done`
  - State application side effects in `output_apply_state` (swapchain destruction on disable, layer reordering, cursor color transform refresh on image description changes)
- **Dependencies:** Wayland server primitives (`wl_resource`, `wl_global`, idle events), backend features (`timeline` support), render path helpers (`output_ensure_buffer`, format picking), cursor module for per-cursor transform refresh.
- **Integration role:** Central coordinator between compositor-facing API, backend output impl callbacks (`commit`, `test`, `destroy`, format queries), and rendering/cursor subsystems.
- **Risks:** Complex mutable state transitions; shallow-copy state handling means ownership discipline is important; ordering of precommit/commit/present events can affect consumers; disabled-output field restrictions must stay consistent with backend behavior.
- **Study notes:** This is the control-plane file; map every `WLR_OUTPUT_STATE_*` bit to validation + apply behavior and compare against `state.c` setters.

### [sources/graphics/wlroots/types/output/render.c](/home/sansha/Github/learn_archlinux/sources/graphics/wlroots/types/output/render.c)
- **Purpose:** Output rendering glue: initialize allocator/renderer, choose compatible DRM format/modifiers, ensure a buffer exists for modesets, and start render passes on output swapchain buffers.
- **Important symbols/config:**
  - `wlr_output_init_render` validates buffer capability intersections and resets swapchains
  - `output_ensure_buffer` auto-attaches an empty buffer for enable/mode/render-format transitions (and first reconfiguration)
  - `output_pick_format` intersects renderer and display format/modifier sets
  - `wlr_output_begin_render_pass` configures primary swapchain and binds acquired buffer to `wlr_output_state`
- **Dependencies:** allocator/renderer interfaces, swapchain API, DRM format set helpers, `wlr_output_configure_primary_swapchain` from `swapchain.c`.
- **Integration role:** Data-plane bridge used by commit/test paths in `output.c`; ensures backend gets a valid buffer when compositor omits one during reconfiguration commits.
- **Risks:** Recursion warning around empty-buffer acquisition/test path; if render/allocator/backend capabilities diverge, init fails hard; missed buffer unlocks would leak refs.
- **Study notes:** Follow logs and conditions in `output_ensure_buffer` to understand why “empty buffer for modeset” appears during startup or mode changes.

### [sources/graphics/wlroots/types/output/state.c](/home/sansha/Github/learn_archlinux/sources/graphics/wlroots/types/output/state.c)
- **Purpose:** Defines `wlr_output_state` lifecycle and mutation API (setters, copy, cleanup), including ownership/refcount semantics for attached resources.
- **Important symbols/config:**
  - Lifecycle: `wlr_output_state_init`, `wlr_output_state_finish`
  - Setters mark `committed` bitfield and write payloads: enabled/mode/scale/transform/buffer/damage/layers/timelines/color/image description
  - `allow_reconfiguration` toggled by mode/enable setters
  - `wlr_output_state_copy` deep-copies managed resources (buffer ref, pixman damage, syncobj refs, color transform ref, heap image description copy)
- **Dependencies:** pixman regions, `wlr_buffer` refcounting, DRM syncobj timeline refs, color transform refs.
- **Integration role:** The canonical transport object for `output.c` test/commit flows and `render.c` buffer injection.
- **Risks:** Caller must always finish states to avoid leaks; copying does selective deep-copy and resets transient fields first, so misuse of raw struct assignment is dangerous.
- **Study notes:** Treat `committed` bits as authoritative contract; setters are not just convenience, they encode ownership transitions.

### [sources/graphics/wlroots/types/output/swapchain.c](/home/sansha/Github/learn_archlinux/sources/graphics/wlroots/types/output/swapchain.c)
- **Purpose:** Builds and validates primary output swapchains against output/renderer format constraints, including retry logic without explicit modifiers.
- **Important symbols/config:**
  - `create_swapchain` picks display+render compatible format via `output_pick_format`; can force implicit modifier path (`DRM_FORMAT_MOD_INVALID`) when modifiers disallowed
  - `test_swapchain` acquires a buffer and runs `wlr_output_test_state` with it
  - `wlr_output_configure_primary_swapchain` reuses existing swapchain when size/format match; otherwise create+test, then fallback to modifier-less create+test
- **Dependencies:** allocator/swapchain, DRM format utilities, output state/test APIs.
- **Integration role:** Shared utility for both render begin path and auto-buffer attachment path; ensures chosen swapchain is actually committable on this output/backend.
- **Risks:** Swapchain recreation churn on mode/format changes; fallback behavior depends on backend support for implicit modifiers; test failures can block rendering setup.
- **Study notes:** This file is the practical format-negotiation core; pair with `render.c::output_pick_format` and `output.c::output_basic_test` for full acceptance criteria.

