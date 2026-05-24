# Research: sources/graphics/wlroots/backend/session/meson.build

Source group: `group-022275-9e8cab874818`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wlroots/backend/session/meson.build`

- **Purpose**: Gates compilation of wlroots session support behind `libudev` + `libseat` availability, and wires session backend sources/deps into the build graph.
- **Important configuration**
  - `session_required` controls whether missing deps are fatal.
  - `libseat` requires `>=0.2.0` and has Meson fallback to `seatd` with server/man/examples disabled.
  - If either dep is missing, `subdir_done()` exits this subdir early (no session backend objects added).
- **Integration role**
  - Adds `session.c` to `wlr_files`.
  - Appends `udev` and `libseat` to `wlr_deps`.
  - Publishes feature flag `features += { 'session': true }` when enabled.
- **Risks / notes**
  - Session feature silently disappears when optional (`session_required=false`) and deps absent; downstream behavior depends on callers checking feature availability.
  - Fallback options intentionally avoid building `seatd` extras, reducing surface but assuming runtime seat management is external.

---

### FILE: `sources/graphics/wlroots/backend/session/session.c`

- **Purpose**: Implements wlroots session/device lifecycle on top of `libseat` and `udev`: seat activation, DRM device open/close, GPU discovery, and hotplug/change/remove signaling.
- **Key symbols and behavior**
  - Session init/teardown: `wlr_session_create`, `wlr_session_destroy`, `libseat_session_init`, `libseat_session_finish`.
  - Device lifecycle: `wlr_session_open_file`, `wlr_session_close_file`, `session_open_if_kms`.
  - GPU discovery: `wlr_session_find_gpus`, `explicit_find_gpus`, `enumerate_drm_cards`.
  - Event plumbing:
    - libseat fd via `wl_event_loop_add_fd(..., libseat_event, ...)`.
    - udev monitor fd via `wl_event_loop_add_fd(..., handle_udev_event, ...)`.
    - Emits wl_signals: `session->events.active`, `add_drm_card`, `destroy`; per-device `change`, `remove`.
  - Seat callbacks: `handle_enable_seat` sets `session->active=true`; `handle_disable_seat` sets false and calls `libseat_disable_seat`.
  - VT switching: `wlr_session_change_vt` delegates to `libseat_switch_session`.
- **Important configuration / env**
  - Forces `XDG_SESSION_TYPE=wayland` during session init.
  - `WLR_DRM_DEVICES` (colon-separated paths) overrides udev scanning.
  - `WAIT_GPU_TIMEOUT` is `10000` ms for waiting on late GPU appearance.
  - Seat filtering uses `ID_SEAT`, defaulting to `seat0`.
- **Dependencies**
  - External: `libseat`, `libudev`, `libdrm` (`drmIsKMS`, DRM naming macros), Wayland server event loop/signals.
  - Internal: `backend/session/session.h`, wlroots logging/config/session APIs, `util/time.h`.
- **Integration role**
  - Bridges low-level device/session facilities into wlroots’ backend via stable signals that higher layers consume for activation and DRM card hotplug/change/remove handling.
  - Maintains canonical in-session device list (`session->devices`) keyed by `st_rdev`.
- **Risks**
  - `wlr_session_destroy` uses `assert` on listener lists; debug builds can abort if consumers leak listeners.
  - In `wlr_session_find_gpus`, if `wl_event_loop_dispatch` fails while waiting, function returns early without removing temporary `add_drm_card` listener (possible lingering listener/leak).
  - `read_udev_change_event` may leave event type zero when action is `"change"` but neither `HOTPLUG=1` nor `LEASE=1`; consumers must tolerate unspecified change payloads.
  - Global process env mutation (`setenv("XDG_SESSION_TYPE", ...)`) can affect other components in-process.
- **Study notes**
  - Verify contracts in `wlr/backend/session.h` for expected listener ownership and event type semantics.
  - Cross-check `backend/session/session.h` struct layout (`seat_handle`, `udev_event`, signal fields) for lifetime assumptions.
  - Follow consumers of `events.add_drm_card` and device `change/remove` to confirm error/unknown-event handling paths.

