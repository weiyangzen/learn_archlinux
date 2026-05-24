# Research: sources/graphics/wlroots/include/backend/headless.h

Source group: `group-022282-3c5a16ea975f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/include/backend/headless.h`

- **Purpose**: Internal definitions for wlroots headless backend state and headless outputs; supports output simulation without a real display server/device.
- **Important symbols/config**:
  - `HEADLESS_DEFAULT_REFRESH (60 * 1000)`: default refresh interval in mHz (60 Hz).
  - `struct wlr_headless_backend`: embeds `wlr_backend`, owns `event_loop`, `outputs`, lifecycle listener `event_loop_destroy`, and `started` flag.
  - `struct wlr_headless_output`: embeds `wlr_output`, back-pointer to backend, output list link, frame timer source, and `frame_delay` in ms.
  - `headless_backend_from_backend(...)`: downcast helper from generic backend.
- **Dependencies**: Wayland server event primitives (`wl_event_loop`, `wl_event_source`, `wl_listener`, `wl_list`) and wlroots backend/output abstractions.
- **Integration role**: Fits into the generic backend interface while providing timer-driven frame scheduling for synthetic outputs.
- **Risks/attention points**: Timer lifecycle and event-loop destruction ordering are critical; stale timer sources or list links would cause use-after-free/list corruption.
- **Study notes**: Confirm where `frame_delay` is computed from refresh mode and how `started` gates output frame callbacks.

## `sources/graphics/wlroots/include/backend/libinput.h`

- **Purpose**: Internal API and state for translating libinput events into wlroots input device events.
- **Important symbols/config**:
  - `struct wlr_libinput_backend`: generic backend + session binding + `libinput_context` + event source + device list.
  - `struct wlr_libinput_input_device`: one libinput device handle with embedded wlroots device structs (`keyboard`, `pointer`, `switch`, `touch`, `tablet`, `tablet_pad`) and tool list.
  - Conversion/helper APIs: `usec_to_msec`, `button_state_from_libinput`, device-name helper, destroy helper.
  - Large handler surface: per-device init/finish and per-event handlers (pointer gestures, touch frame lifecycle, tablet tool/pad events).
  - `extern ..._impl` symbols: per-device wlroots interface implementations exposed to other backend code.
- **Dependencies**: `libinput`, Wayland server core/listeners/lists, wlroots input type interfaces (`wlr_keyboard`, `wlr_pointer`, `wlr_touch`, tablets, switch).
- **Integration role**: Central adapter layer between kernel/session-driven libinput and wlroots’ unified input abstractions used by compositors.
- **Risks/attention points**:  
  - Device capability mismatches can leave partially initialized embedded device structs.
  - Timestamp/unit conversion bugs (`usec_to_msec`) can skew event ordering.
  - Gesture/tablet paths are broad; missing handler coverage can create feature regressions.
- **Study notes**: Trace `handle_libinput_event` dispatch table and validate destroy paths for every initialized device subtype/tool list.

## `sources/graphics/wlroots/include/backend/multi.h`

- **Purpose**: Internal state for a “multi backend” that aggregates multiple child backends.
- **Important symbols/config**:
  - `struct wlr_multi_backend`: embeds `wlr_backend`, owns `backends` list, event-loop destroy listener, and signals `backend_add`/`backend_remove`.
- **Dependencies**: Wayland util/list/signal types and wlroots backend interface.
- **Integration role**: Coordination layer for running several backend implementations under one compositor-facing backend.
- **Risks/attention points**: Child backend add/remove signal ordering and event-loop teardown sequencing can cause dangling listeners if unmanaged.
- **Study notes**: Inspect child-backend attach/detach logic and how start/stop propagation behaves across all members.

## `sources/graphics/wlroots/include/backend/wayland.h`

- **Purpose**: Internal structures/APIs for wlroots Wayland backend (running against a remote/host Wayland compositor).
- **Important symbols/config**:
  - `struct wlr_wl_backend`: combines local runtime state (event loop, outputs, buffers, activation token) and remote protocol objects (`wl_display`, registry globals, dmabuf, presentation, pointer gestures, relative pointer, tablet manager, syncobj manager, etc.).
  - Output pipeline types: `wlr_wl_output`, `wlr_wl_output_layer`, `wlr_wl_presentation_feedback`.
  - Buffer/sync types: `wlr_wl_buffer` with release tracking and syncobj waiter fallback; `wlr_wl_drm_syncobj_timeline` addon wrapper.
  - Seat/input types: `wlr_wl_seat`, `wlr_wl_pointer`, touch ID map (`ids[64]`), tablet-related protocol/object bindings.
  - Public internal helpers for seat init/finish, pointer creation, seat create/destroy, buffer/timeline destroy, and backend/output lookup.
- **Dependencies**: Wayland client + server core headers, multiple unstable Wayland protocol extensions, wlroots renderer/buffer/addon/input abstractions, DRM format/syncobj helpers.
- **Integration role**: Implements wlroots backend semantics over host Wayland protocols, including output surfaces, presentation timing, cursor/input routing, and explicit sync integration.
- **Risks/attention points**:
  - Heavy protocol feature variance (optional globals) requires robust capability gating.
  - Complex object lifetimes across local and remote state (surfaces, callbacks, seat devices, sync timelines) are error-prone.
  - Configure/unmap serial handling is subtle; wrong state transitions can desync output mapping.
- **Study notes**: Follow startup registry binding path, then output commit/frame/presentation flow; separately map seat event handlers and syncobj fallback behavior.

## `sources/graphics/wlroots/include/backend/x11.h`

- **Purpose**: Internal definitions for wlroots X11 backend and per-window output/input/buffer handling.
- **Important symbols/config**:
  - `struct wlr_x11_backend`: XCB connection/screen/visual state, extension capability flags (`have_shm`, `have_dri3`), output list, shared keyboard object, DRM format sets, event source, atoms, extension opcodes, and lifecycle listener.
  - `struct wlr_x11_output`: one X11 window-backed `wlr_output` with present event id, window size, embedded pointer/touch, touchpoint list, buffer list, expose region, MSC tracking, cursor swapchain/picture.
  - Buffer and format helpers: `wlr_x11_buffer`, `wlr_x11_format`.
  - Internal APIs: backend/output lookup, input/present/configure handlers, pointer position updater, and device impl externs.
  - Macro: `XCB_EVENT_RESPONSE_TYPE_MASK`.
- **Dependencies**: XCB core/present (+ optional xcb-errors), pixman, Wayland server loop primitives, wlroots output/keyboard/pointer/touch interfaces and DRM format set.
- **Integration role**: Bridges wlroots backend/output/input model to X11 windows/events and present pipeline, including shm/dri3 buffer paths.
- **Risks/attention points**:
  - Extension availability differences (SHM/DRI3/XInput/Present) can affect rendering/input paths.
  - Buffer busy-count and destroy handling (`n_busy`, listeners) are potential leak/UAF hot spots.
  - Timestamp/event sequencing (`time`, present MSC) affects frame pacing and pointer update correctness.
- **Study notes**: Verify extension probing and format selection flow first, then examine present-event handling and input event translation (`handle_x11_xinput_event`).

