# Research: sources/graphics/wlroots/backend/wayland/tablet_v2.c

Source group: `group-022276-9c3f0dd8d221`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/backend/wayland/backend.c`
- **Purpose:** Core Wayland backend lifecycle for wlroots: connect to a parent Wayland compositor, discover globals, initialize capabilities, dispatch remote events, and tear everything down safely.
- **Important symbols/config:**
  - `backend_impl` (`start`, `destroy`, `get_drm_fd`) and `wlr_backend_is_wl()`.
  - `wlr_wl_backend_create()` does registry discovery, required-global checks (`wl_compositor`, `xdg_wm_base`), buffer capability flags (`WLR_BUFFER_CAP_DMABUF`/`SHM`), and remote display fd integration into `wl_event_loop`.
  - DMABUF format discovery via both legacy `zwp_linux_dmabuf_v1_listener` and v4+ default feedback (`zwp_linux_dmabuf_feedback_v1` handlers).
  - DRM node resolution via `drmGetDeviceFromDevId` / `drmGetDevices2`; stores `drm_render_name`, opens `drm_fd`.
- **Dependencies:** Wayland client/server core APIs, DRM (`xf86drm`, `drm_fourcc`), many protocol extensions (`xdg-shell`, `presentation-time`, `linux-dmabuf`, `linux-drm-syncobj`, pointer/tablet/viewporter/activation/decoration).
- **Integration role:** Produces backend-wide shared state consumed by `output.c` (format sets, `drm_fd`, protocol objects), and orchestrates seat creation/removal used by `seat.c`/`pointer.c`/`tablet_v2.c`.
- **Risks:** Multiple protocol/version fallbacks increase state complexity; async event + destroy paths are delicate (`dispatch_events` can destroy backend on hangup/error); DMABUF feedback table handling relies on assertions for index bounds; some protocol features are TODO/no-op (e.g., tranche flags SCANOUT).
- **Study notes:** Trace startup in order: registry bind -> roundtrip -> dmabuf feedback roundtrip -> event source attach -> optional DRM open. Destruction order is intentionally defensive (outputs/buffers/timelines first, then globals/display).

### `sources/graphics/wlroots/backend/wayland/meson.build`
- **Purpose:** Build wiring for Wayland backend sources and generated protocol headers.
- **Important symbols/config:**
  - Adds dependency: `dependency('wayland-client', kwargs: wayland_kwargs)`.
  - Registers source files: `backend.c`, `output.c`, `seat.c`, `pointer.c`, `tablet_v2.c`.
  - `client_protos` list drives inclusion of generated `protocols_client_header[proto]`.
- **Dependencies:** Meson build globals `wlr_deps`, `wlr_files`, `protocols_client_header`, `wayland_kwargs`.
- **Integration role:** Ensures all protocol client headers used in C files are generated and compiled in lockstep.
- **Risks:** If a protocol is used in C but omitted from `client_protos`, build breaks or symbol availability drifts.
- **Study notes:** Keep protocol list aligned with `#include "*-client-protocol.h"` across backend files.

### `sources/graphics/wlroots/backend/wayland/output.c`
- **Purpose:** Implements Wayland-backed `wlr_output`: creation, mode/state validation, buffer import/commit, frame/presentation signaling, output layers, cursor surfaces, and syncobj timeline interop.
- **Important symbols/config:**
  - `SUPPORTED_OUTPUT_STATE` gate in `output_test()` defines accepted commit fields.
  - Buffer path: `test_buffer()` -> `import_dmabuf()`/`import_shm()` -> `wlr_wl_buffer` cache/reuse.
  - Commit path in `output_commit()` handles enable/disable, xdg configure handshake, primary surface attach/damage, optional layer commit, frame callback, presentation feedback.
  - Explicit sync integration: `WLR_OUTPUT_STATE_WAIT_TIMELINE`/`SIGNAL_TIMELINE`, `wp_linux_drm_syncobj_surface_v1`, fallback signal timeline per buffer.
  - Layering uses subcompositor + optional viewporter (`commit_layers`, `output_layer_commit`).
- **Dependencies:** Backend globals/protocol objects from `backend.c`; wlroots output/buffer/syncobj APIs; xdg-shell, presentation-time, dmabuf, drm-syncobj, viewporter.
- **Integration role:** Main rendering bridge from wlroots compositor output state to parent Wayland surface commits; feeds present/frame events back into wlroots core.
- **Risks:** Busy-loop queue waits (`wl_display_dispatch_queue`) can stall if protocol flow misbehaves; several feature limits are strict (no primary-buffer scaling/crop; refresh unsupported); syncobj paths are stateful and failure-prone if timelines/fds fail.
- **Study notes:** For debugging failed commits, inspect `output_test()` rejection logs first, then DMABUF import result, then xdg configure completion and syncobj setup branches.

### `sources/graphics/wlroots/backend/wayland/pointer.c`
- **Purpose:** Translates parent-compositor pointer, wheel, gesture, and relative-motion events into wlroots pointer events, with per-seat/per-output pointer objects.
- **Important symbols/config:**
  - `create_pointer()` creates one `wlr_wl_pointer` per `(seat, output)` and emits `new_input`.
  - `pointer_handle_enter/leave` manage active pointer routing and cursor ownership (`output->cursor.pointer`, `enter_serial`).
  - Axis handling tracks discrete/source/relative-direction state across events; emits frame boundary events.
  - Optional extensions: pointer gestures v1 (swipe/pinch/hold) and relative pointer v1.
- **Dependencies:** `seat.c` seat objects/capabilities, `output.c` surface->output mapping and cursor updates, Wayland pointer/gesture/relative protocols.
- **Integration role:** Input side counterpart to output surfaces; ensures pointer events are normalized into wlroots device model.
- **Risks:** Cursor arbitration across seats can ignore one seat in favor of another by design; absolute normalization divides by output width/height (assumes valid dimensions); transient state coupling (`active_pointer`) is sensitive to enter/leave ordering.
- **Study notes:** Track `seat->active_pointer` and `output->cursor.pointer` together when diagnosing missing motion/cursor updates.

### `sources/graphics/wlroots/backend/wayland/seat.c`
- **Purpose:** Manages Wayland seat discovery/capability changes and initializes/destroys keyboard, pointer, touch (and tablet hook points) wlroots input devices.
- **Important symbols/config:**
  - `create_wl_seat()` / `destroy_wl_seat()` own `wlr_wl_seat` lifecycle.
  - `seat_handle_capabilities()` dynamically adds/removes wl_pointer/wl_keyboard/wl_touch and corresponding wlroots wrappers.
  - Keyboard listener forwards key/modifier events; keymap payload is discarded.
  - Touch path tracks touch IDs and converts coordinates to normalized absolute space via first output only.
  - `wlr_input_device_is_wl()` identifies backend-owned input implementations.
- **Dependencies:** Wayland seat/keyboard/touch protocols; `pointer.c` and `tablet_v2.c` init/finish helpers; wlroots input interfaces.
- **Integration role:** Central input device broker for backend; reacts to parent compositor seat capability churn.
- **Risks:** Multi-output touch unsupported (explicit TODO and first-output shortcut); keyboard/touch init differs pre/post backend start; capability flapping can stress init/finish ordering.
- **Study notes:** Capability transitions are the key control flow; verify release/destroy symmetry per device type when auditing leaks/use-after-free.

### `sources/graphics/wlroots/backend/wayland/tablet_v2.c`
- **Purpose:** Implements tablet-v2 protocol translation (tablet, tool, pad, pad groups/rings/strips) into wlroots tablet events.
- **Important symbols/config:**
  - `init_seat_tablet()` binds `zwp_tablet_seat_v2`; listeners create one tablet, one tool, one pad per seat (current simplification).
  - `tablet_tool` accumulates per-frame state (axes, proximity, tip, button) and flushes in `handle_tablet_tool_frame()`.
  - Pad group handling builds `wlr_tablet_pad_group` metadata and emits ring/strip/button events.
  - Type/capability mapping functions convert protocol enums/fields to wlroots tool fields.
- **Dependencies:** `seat.c` lifecycle hooks, `output.c` surface-to-output mapping for proximity/motion normalization, tablet-v2 protocol headers, wlroots tablet interfaces.
- **Integration role:** Optional advanced input path enabled when compositor exposes `zwp_tablet_manager_v2`; integrates into same `new_input` event stream as other devices.
- **Risks:** Explicit TODO limits (no multi-tablet support); memory handling in dynamic arrays (`realloc` without robust failure recovery); comment notes wheel handling may be wrong; assumes one active tool/pad/tablet instance per seat.
- **Study notes:** Event batching is frame-driven; read `clear_tablet_tool_values()` + frame handler together to understand which axis/tip/proximity events are emitted and when.

