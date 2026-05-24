# Research: sources/graphics/wlroots/include/wlr/interfaces/wlr_ext_image_capture_source_v1.h

Source group: `group-022292-b34bd8afe99a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/include/wlr/interfaces/wlr_buffer.h`
- **Purpose:** Declares the backend/producer-side interface for `wlr_buffer` lifecycle and data access, plus registration hooks to map Wayland resources to wlroots buffers.
- **Important symbols/configuration:** `struct wlr_buffer_impl` (`destroy`, `get_dmabuf`, `get_shm`, `begin_data_ptr_access`, `end_data_ptr_access`), `struct wlr_buffer_resource_interface`, `wlr_buffer_init`, `wlr_buffer_finish`, `wlr_buffer_register_resource_interface`. Requires `WLR_USE_UNSTABLE`.
- **Dependencies:** `wlr/types/wlr_buffer.h`; Wayland resource types appear via function signatures.
- **Integration role:** Core abstraction bridge between concrete buffer producers (SHM, DMA-BUF, custom resources) and consumers that need uniform access and refcounted lifecycle.
- **Risks:** Mismatched begin/end data access calls, incomplete impl callbacks, or incorrect resource interface matching can cause leaks, invalid memory access, or wrong buffer type resolution.
- **Study notes:** Track how `wlr_buffer_drop/lock` are used in source implementations; verify which backends implement DMA-BUF vs SHM paths and how fallback is chosen.

## `sources/graphics/wlroots/include/wlr/interfaces/wlr_ext_image_capture_source_v1.h`
- **Purpose:** Defines implementation hooks for `ext-image-capture-source-v1` sources and source cursors, including frame request/copy flow.
- **Important symbols/configuration:** `struct wlr_ext_image_capture_source_v1_interface` (`start`, `stop`, `request_frame`, `copy_frame`, `get_pointer_cursor`), init/finish/resource helpers, swapchain constraint helper, cursor init/finish. `with_cursors` is marked TODO to drop. Requires `WLR_USE_UNSTABLE`.
- **Dependencies:** `wayland-server-core.h`, `wlr/types/wlr_ext_image_capture_source_v1.h`, forward decls for swapchain/renderer/seat/frame types.
- **Integration role:** Protocol-facing capture entrypoint: creates client resources, negotiates constraints, and delegates frame production/copying to compositor/backend-specific code.
- **Risks:** Protocol/resource lifetime races, inconsistent constraint setup vs renderer/swapchain capabilities, and cursor capture behavior changes due to pending `with_cursors` API evolution.
- **Study notes:** Inspect implementation for frame scheduling semantics (`schedule_frame`) and how cursor capture objects are bound to seat/pointer state.

## `sources/graphics/wlroots/include/wlr/interfaces/wlr_keyboard.h`
- **Purpose:** Backend/device interface for wlroots keyboard objects and key/modifier event notification helpers.
- **Important symbols/configuration:** `struct wlr_keyboard_impl` (`name`, `led_update`), `wlr_keyboard_init/finish`, `wlr_keyboard_notify_key`, `wlr_keyboard_notify_modifiers`. Requires `WLR_USE_UNSTABLE`.
- **Dependencies:** `<stdint.h>`, `wlr/types/wlr_keyboard.h`.
- **Integration role:** Standardizes keyboard device initialization and exposes canonical event injection points into wlroots input pipeline.
- **Risks:** Incorrect modifier state tuples or LED handling can desync compositor state from hardware; lifecycle misuse can leak keymaps/state.
- **Study notes:** Follow callers of `notify_*` to understand ordering guarantees between key and modifier events.

## `sources/graphics/wlroots/include/wlr/interfaces/wlr_output.h`
- **Purpose:** Main backend interface contract for outputs (display heads), including state testing/commit, cursor planes, format negotiation, and event emission helpers.
- **Important symbols/configuration:** `WLR_OUTPUT_STATE_BACKEND_OPTIONAL` bitmask; `struct wlr_output_impl` with mandatory `commit` and optional callbacks (`set_cursor`, `move_cursor`, `destroy`, `test`, `get_gamma_size`, `get_cursor_formats/sizes`, `get_primary_formats`); output init/finish/send helpers (`send_frame`, `send_present`, `send_request_state`, etc.). Requires `WLR_USE_UNSTABLE`.
- **Dependencies:** `<wlr/backend.h>`, `<wlr/types/wlr_output.h>`, Wayland event loop type, DRM format set types via output headers.
- **Integration role:** Central backend-to-compositor boundary for atomic-like output state application and frame/present signaling.
- **Risks:** `test`/`commit` contract violations, unsupported state bits mishandling, incorrect cursor hotspot semantics, and format negotiation errors can cause failed commits, rendering artifacts, or timing bugs.
- **Study notes:** Compare backend implementations (DRM, Wayland, X11, headless) for which optional callbacks are actually provided and how they treat backend-optional state flags.

## `sources/graphics/wlroots/include/wlr/interfaces/wlr_pointer.h`
- **Purpose:** Minimal pointer device interface and button event notification entrypoint.
- **Important symbols/configuration:** `struct wlr_pointer_impl` (`name`), `wlr_pointer_init/finish`, `wlr_pointer_notify_button`. Requires `WLR_USE_UNSTABLE`.
- **Dependencies:** `wlr/types/wlr_pointer.h`.
- **Integration role:** Uniform initialization/lifecycle wrapper for pointer devices; button events are fed into wlroots input dispatch from backends.
- **Risks:** Sparse interface means correctness depends heavily on external event paths; wrong init naming/identity can affect device classification/debugging.
- **Study notes:** Locate where motion/axis events are handled (likely in type-level APIs, not this interface header) to complete pointer pipeline understanding.

## `sources/graphics/wlroots/include/wlr/interfaces/wlr_switch.h`
- **Purpose:** Interface for switch input devices (e.g., lid/tablet-mode switches) lifecycle.
- **Important symbols/configuration:** `struct wlr_switch_impl` (`name`), `wlr_switch_init`, `wlr_switch_finish`. Requires `WLR_USE_UNSTABLE`.
- **Dependencies:** `wlr/types/wlr_switch.h`.
- **Integration role:** Common constructor/destructor path for backend switch devices before emitting switch events through wlroots types layer.
- **Risks:** Minimal contract provides little guardrail; event/state semantics must be validated in corresponding type implementations.
- **Study notes:** Check `wlr/types/wlr_switch.*` for event structs/signals and expected state transitions.

## `sources/graphics/wlroots/include/wlr/interfaces/wlr_tablet_pad.h`
- **Purpose:** Interface for tablet pad device lifecycle management.
- **Important symbols/configuration:** `struct wlr_tablet_pad_impl` (`name`), `wlr_tablet_pad_init`, `wlr_tablet_pad_finish`; explicit note that `wlr_tablet_pad_group` memory is caller-managed. Requires `WLR_USE_UNSTABLE`.
- **Dependencies:** `wlr/types/wlr_tablet_pad.h`.
- **Integration role:** Establishes shared setup/teardown for pad devices while leaving group allocation ownership to backend/compositor code.
- **Risks:** Clear ownership split increases leak/double-free risk if pad groups are not tracked and freed by caller.
- **Study notes:** Audit pad group allocation/free sites to confirm ownership discipline around `finish`.

## `sources/graphics/wlroots/include/wlr/interfaces/wlr_tablet_tool.h`
- **Purpose:** Interface for tablet tool/device lifecycle (pen/eraser tool category via `wlr_tablet` type).
- **Important symbols/configuration:** `struct wlr_tablet_impl` (`name`), `wlr_tablet_init`, `wlr_tablet_finish`. Requires `WLR_USE_UNSTABLE`.
- **Dependencies:** `wlr/types/wlr_tablet_tool.h`.
- **Integration role:** Common init/cleanup path for tablet tool devices feeding into wlroots tablet event machinery.
- **Risks:** Header name (`*_tablet_tool`) vs type (`wlr_tablet`) can be a source of confusion during navigation/refactoring.
- **Study notes:** Map this interface to actual tool event structs in type headers to distinguish tool vs pad responsibilities.

## `sources/graphics/wlroots/include/wlr/interfaces/wlr_touch.h`
- **Purpose:** Interface for touch device lifecycle in wlroots backends.
- **Important symbols/configuration:** `struct wlr_touch_impl` (`name`), `wlr_touch_init`, `wlr_touch_finish`. Requires `WLR_USE_UNSTABLE`.
- **Dependencies:** `wlr/types/wlr_touch.h`.
- **Integration role:** Standard registration/teardown path for touch hardware objects before touch events propagate through wlroots.
- **Risks:** As with other minimal interfaces, behavior correctness depends on external event APIs; lifecycle misuse can orphan device state/signals.
- **Study notes:** Review type-level touch event emission/slot tracking to understand multi-touch semantics not visible in this interface header.



