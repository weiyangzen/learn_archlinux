# Research: sources/graphics/wlroots/include/wlr/backend/interface.h

Source group: `group-022291-05d32ab800e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/include/wlr/backend/drm.h`

- **Purpose**: Public (but explicitly unstable) DRM backend API for KMS outputs, leasing, connector metadata, and backend FD access.
- **Important symbols/configuration**:
  - Compile gate: `WLR_USE_UNSTABLE` required.
  - Types/functions: `wlr_drm_backend_create`, `wlr_backend_is_drm`, `wlr_output_is_drm`, `wlr_drm_backend_get_parent`.
  - Connector/mode helpers: `wlr_drm_connector_get_id`, `wlr_drm_connector_add_mode`, `wlr_drm_mode_get_info`, `wlr_drm_connector_get_panel_orientation`.
  - Leasing: `struct wlr_drm_lease`, `wlr_drm_create_lease`, `wlr_drm_lease_terminate`.
  - FD access: `wlr_drm_backend_get_non_master_fd` (explicitly non-master).
- **Dependencies**: Wayland server core (`wl_signal`), wlroots backend/session/output headers, DRM mode type `drmModeModeInfo`.
- **Integration role**: Core path for real GPU scanout and advanced features (output leasing for VR/clients, parent-child DRM backend chaining).
- **Risks**:
  - Unstable ABI/API.
  - Parent passed to create must be DRM or process abort risk (`SIGABRT` per comment).
  - Misuse of non-master FD (must not call `drmSetMaster()`).
  - Lease lifecycle mistakes can orphan resources.
- **Study notes**: Cross-read with backend core (`wlr/backend.h`, `interface.h`) and session device lifecycle (`session.h`) to understand ownership and event ordering.

---

### `sources/graphics/wlroots/include/wlr/backend/headless.h`

- **Purpose**: Unstable API to run wlroots without physical display/input and create virtual outputs.
- **Important symbols/configuration**:
  - Compile gate: `WLR_USE_UNSTABLE`.
  - `wlr_headless_backend_create(loop)`.
  - `wlr_headless_add_output(backend, width, height)`.
  - Type checks: `wlr_backend_is_headless`, `wlr_output_is_headless`.
- **Dependencies**: `wlr/backend.h`, `wlr/types/wlr_output.h`, Wayland event loop type usage.
- **Integration role**: Testing/offscreen rendering/screenshot pipelines where display is not user-visible.
- **Risks**:
  - No real hardware/input by default; code assuming physical devices may fail.
  - Unstable interface.
- **Study notes**: Compare output behavior against Wayland/X11 backends for feature parity assumptions (mode handling, frame timing expectations).

---

### `sources/graphics/wlroots/include/wlr/backend/interface.h`

- **Purpose**: Internal-ish unstable backend vtable contract and common backend init/finish helpers.
- **Important symbols/configuration**:
  - Compile gate: `WLR_USE_UNSTABLE`.
  - `struct wlr_backend_impl` callbacks: `start`, `destroy`, `get_drm_fd`, `test`, `commit`.
  - Lifecycle helpers: `wlr_backend_init`, `wlr_backend_finish`.
- **Dependencies**: `wlr/backend.h`, backend output state type (`struct wlr_backend_output_state`).
- **Integration role**: Defines how concrete backends plug into shared `wlr_backend` behavior.
- **Risks**:
  - Callback contract mismatch can break backend lifecycle/atomic commit flow.
  - ABI churn likely due to unstable designation.
- **Study notes**: Read implementation and `wlr/backend.h` event/signaling semantics to understand when `test/commit` are invoked and required guarantees.

---

### `sources/graphics/wlroots/include/wlr/backend/libinput.h`

- **Purpose**: Unstable libinput backend creation and escape hatches to underlying libinput handles.
- **Important symbols/configuration**:
  - Compile gate: `WLR_USE_UNSTABLE`.
  - `wlr_libinput_backend_create(session)`.
  - Raw handle getters: `wlr_libinput_get_device_handle`, `wlr_libinput_get_tablet_tool_handle`, `wlr_backend_get_libinput`.
  - Type checks: `wlr_backend_is_libinput`, `wlr_input_device_is_libinput`.
- **Dependencies**: `libinput.h`, Wayland server core, wlroots backend/session.
- **Integration role**: Primary input stack on bare metal, tied to privileged session/device management.
- **Risks**:
  - Exposing raw libinput pointers allows external code to violate wlroots assumptions.
  - Session inactivity rules (from `session.h`) can invalidate device use paths.
- **Study notes**: Pair with `session.h` for file/device lifecycle and with wlroots input device abstractions to avoid bypassing higher-level state.

---

### `sources/graphics/wlroots/include/wlr/backend/multi.h`

- **Purpose**: Unstable aggregator backend combining multiple backend instances and their signals.
- **Important symbols/configuration**:
  - Compile gate: `WLR_USE_UNSTABLE`.
  - `wlr_multi_backend_create(loop)`, `wlr_multi_backend_add`, `wlr_multi_backend_remove`.
  - Helpers: `wlr_backend_is_multi`, `wlr_multi_is_empty`, `wlr_multi_for_each_backend`.
- **Dependencies**: `wlr/backend.h`.
- **Integration role**: Composition layer to run mixed environments (e.g., multiple backend types) behind one backend interface.
- **Risks**:
  - Add/remove ordering mistakes (doc says add before backend start).
  - Signal fan-in can hide per-backend origin unless caller tracks it.
- **Study notes**: Check how output/input events are forwarded and whether backend start/stop sequencing is centralized or delegated.

---

### `sources/graphics/wlroots/include/wlr/backend/session.h`

- **Purpose**: Session/device access abstraction for privileged bare-metal operation (VT control, hotplug, DRM/evdev opens).
- **Important symbols/configuration**:
  - Core structs: `wlr_session`, `wlr_device`.
  - Events: session `active`, `add_drm_card`, `destroy`; device `change`, `remove`.
  - Device change types: `WLR_DEVICE_HOTPLUG`, `WLR_DEVICE_LEASE`.
  - API: `wlr_session_create/destroy`, `wlr_session_open_file/close_file`, `wlr_session_change_vt`, `wlr_session_find_gpus`.
- **Dependencies**: Wayland event loop/signals, `udev`, `libseat`, POSIX `dev_t`.
- **Integration role**: Security and lifecycle boundary for DRM/libinput backends; central source of physical device discovery and VT state.
- **Risks**:
  - Mismanaging open files across active/inactive transitions can break input/DRM behavior.
  - `find_gpus` may block up to timeout; startup path must tolerate that.
  - Requires exclusive terminal control assumptions.
- **Study notes**: This header is key for understanding runtime state transitions; follow event ordering and cleanup obligations first.

---

### `sources/graphics/wlroots/include/wlr/backend/wayland.h`

- **Purpose**: Nested Wayland backend API (run wlroots as a client of another Wayland compositor), with dynamic outputs.
- **Important symbols/configuration**:
  - `wlr_wl_backend_create(loop, remote_display)` (`NULL` means create connection).
  - `wlr_wl_backend_get_remote_display`.
  - Output creation: `wlr_wl_output_create`, `wlr_wl_output_create_from_surface`.
  - Type checks: `wlr_backend_is_wl`, `wlr_input_device_is_wl`, `wlr_output_is_wl`.
  - Output metadata/surface: `wlr_wl_output_set_title`, `wlr_wl_output_set_app_id`, `wlr_wl_output_get_surface`.
- **Dependencies**: Wayland client protocol + server core, wlroots backend/output headers.
- **Integration role**: Development/testing and nested compositor scenarios without direct DRM.
- **Risks**:
  - Creating outputs before backend init can return `NULL` and defer via `new_output` signal; callers must handle async path.
  - Dual client/server Wayland types in one API increase misuse risk.
- **Study notes**: Map initialization timing and output ownership expectations carefully; compare behavior with X11 backend for parity.

---

### `sources/graphics/wlroots/include/wlr/backend/x11.h`

- **Purpose**: X11 backend API to run wlroots inside X via X windows as outputs.
- **Important symbols/configuration**:
  - `wlr_x11_backend_create(loop, x11_display)` (`NULL` => default `XOpenDisplay()` behavior).
  - `wlr_x11_output_create`.
  - Type checks: `wlr_backend_is_x11`, `wlr_input_device_is_x11`, `wlr_output_is_x11`.
  - `wlr_x11_output_set_title`.
- **Dependencies**: Wayland server core + wlroots backend/output; X11 connection string semantics exposed via `x11_display`.
- **Integration role**: Non-DRM backend for development, CI, and environments where X is host compositor/display server.
- **Risks**:
  - Same deferred-output caveat as Wayland backend when called before initialization.
  - Behavior/performance differs from real KMS path; test conclusions may not generalize.
- **Study notes**: Useful contrast point against Wayland/headless backends for portability of output/input handling logic.

