# Research: sources/graphics/wlroots/protocol/wlr-foreign-toplevel-management-unstable-v1.xml

Source group: `group-022300-59ca30fcc513`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wlroots/protocol/drm.xml`
- **Purpose:** Defines legacy `wl_drm` protocol (`version="2"`) for creating `wl_buffer` objects from DRM-backed memory.
- **Important symbols/config:** `wl_drm` requests (`authenticate`, `create_buffer`, `create_planar_buffer`, `create_prime_buffer`), events (`device`, `format`, `authenticated`, `capabilities`), enums `error`, `format` (DRM fourcc list), `capability.prime`.
- **Dependencies:** Wayland core (`wl_buffer`), Linux DRM concepts (`drmGetMagic`, `drmAuthMagic`, flink names, PRIME FDs), fourcc compatibility with `drm_fourcc.h`.
- **Integration role:** Compatibility bridge for compositor/client buffer sharing, especially older paths versus modern linux-dmabuf flows.
- **Risks:** Legacy mechanisms (flink/auth) are fragile/security-sensitive; strict format agreement required; auth ordering errors block buffer creation.
- **Study notes:** Track where wlroots still enables `wl_drm` and whether linux-dmabuf has fully replaced this path for target compositors.

## FILE: `sources/graphics/wlroots/protocol/input-method-unstable-v2.xml`
- **Purpose:** Experimental IME protocol enabling a client to act as seat input method with text composition, popup UI, and keyboard grab.
- **Important symbols/config:** Interfaces `zwp_input_method_v2`, `zwp_input_popup_surface_v2`, `zwp_input_method_keyboard_grab_v2`, `zwp_input_method_manager_v2`; active/inactive state; `done`/`commit` serial model; `unavailable` handling.
- **Dependencies:** `wl_seat`, `wl_surface`, keyboard enums from `wl_keyboard`, and `zwp_text_input_v3` enums for cause/hint/purpose.
- **Integration role:** Core IME pipeline for preedit/commit text, candidate popup placement, and optional hardware keyboard interception.
- **Risks:** Complex double-buffered state + serial rules can cause no-op commits; UTF-8 byte offsets are error-prone; keyboard grab has high trust/security implications.
- **Study notes:** Validate lifecycle ordering (`activate`→state events→`done`; IME requests→`commit`) and one-input-method-per-seat behavior.

## FILE: `sources/graphics/wlroots/protocol/meson.build`
- **Purpose:** Build-system hub for protocol code generation via `wayland-scanner`.
- **Important symbols/config:** Requires `wayland-protocols >= 1.47`; resolves `pkgdatadir`; protocol map includes upstream stable/staging/unstable plus local XMLs; generates `-protocol.c`, `-protocol.h`, `-client-protocol.h`.
- **Dependencies:** Meson `dependency()` and `custom_target()`, native `wayland-scanner`, `wayland_kwargs`, `wlr_files`, `wlr_deps`.
- **Integration role:** Central registry tying XML protocol specs to compiled server/client headers used throughout wlroots.
- **Risks:** Tool/version mismatch can break generation; staging protocol path changes upstream can fail builds; client headers are `build_by_default: false` (easy to miss in consumers).
- **Study notes:** When adding/updating protocol files, mirror existing `protocols` entry pattern and confirm scanner outputs are consumed where expected.

## FILE: `sources/graphics/wlroots/protocol/server-decoration.xml`
- **Purpose:** KDE server-decoration negotiation protocol for server-side vs client-side window decorations.
- **Important symbols/config:** `org_kde_kwin_server_decoration_manager` + `org_kde_kwin_server_decoration`; mode enum (`None`, `Client`, `Server`); events `default_mode`, `mode`; request `request_mode`.
- **Dependencies:** `wl_surface` role assignment and shell-surface ecosystem.
- **Integration role:** Allows compositor policy + client preference handshake for decoration style.
- **Risks:** Non-standard KDE-specific protocol may need fallback paths; repeated mode renegotiation can create policy feedback loops.
- **Study notes:** Check how compositor reconciles this with xdg-decoration support when both exist.

## FILE: `sources/graphics/wlroots/protocol/virtual-keyboard-unstable-v1.xml`
- **Purpose:** Experimental protocol to inject keyboard input as virtual hardware.
- **Important symbols/config:** `zwp_virtual_keyboard_manager_v1.create_virtual_keyboard`; `zwp_virtual_keyboard_v1` requests `keymap`, `key`, `modifiers`; errors `no_keymap`, manager `unauthorized`.
- **Dependencies:** `wl_seat`, `wl_keyboard` enum semantics, keymap FD transport.
- **Integration role:** Used by input methods, remote input agents, accessibility tools, testing/instrumentation.
- **Risks:** Input injection is sensitive; keymap must be set first; timestamp consistency expectations can cause behavior bugs.
- **Study notes:** Confirm compositor authorization policy and rejection paths for untrusted clients.

## FILE: `sources/graphics/wlroots/protocol/wlr-data-control-unstable-v1.xml`
- **Purpose:** Privileged clipboard/selection control protocol (regular + primary selection in v2).
- **Important symbols/config:** Manager/device/source/offer interfaces; `set_selection`, `set_primary_selection`; offer MIME negotiation and FD transfer; v2 `used_source` error.
- **Dependencies:** `wl_seat`, MIME strings, Unix FD streaming.
- **Integration role:** Enables clipboard managers/history daemons and centralized selection mediation.
- **Risks:** High data-exfiltration surface; source objects are one-shot (reuse is protocol error); easy FD/object lifetime leaks.
- **Study notes:** Verify seat teardown (`finished`) and correct destruction/replacement of prior offers on each new selection event.

## FILE: `sources/graphics/wlroots/protocol/wlr-export-dmabuf-unstable-v1.xml`
- **Purpose:** Low-overhead frame capture by exporting DMA-BUF objects.
- **Important symbols/config:** `zwlr_export_dmabuf_manager_v1.capture_output`; frame lifecycle events `frame`→`object`*→`ready` or `cancel`; `flags.transient`; `cancel_reason`.
- **Dependencies:** `wl_output`, DRM fourcc/modifier semantics, multi-plane DMA-BUF FD handling.
- **Integration role:** Efficient screen capture/streaming path with minimal copies compared to shm-based capture.
- **Risks:** FD ownership is strict; multi-object/plane mapping mistakes are common; temporary/permanent cancel reasons must be handled differently.
- **Study notes:** Compare consumer behavior with screencopy protocol fallbacks and permissions model in compositor.

## FILE: `sources/graphics/wlroots/protocol/wlr-foreign-toplevel-management-unstable-v1.xml`
- **Purpose:** Exposes open toplevel windows to external clients (taskbars/docks) and allows control requests.
- **Important symbols/config:** Manager `toplevel` discovery + `stop/finished`; handle events (`title`, `app_id`, `state`, `output_*`, `parent`, `closed`, `done`) and control requests (maximize/minimize/activate/close/fullscreen/rectangle).
- **Dependencies:** `wl_output`, `wl_seat`, `wl_surface`, alignment with xdg-toplevel state concepts.
- **Integration role:** Window list/control API for shell UI components.
- **Risks:** Requests are advisory (no guarantee applied); stale handles during churn; metadata exposure/privacy considerations.
- **Study notes:** Ensure UI clients treat `done` as atomic boundary and clean up on `closed` promptly.

## FILE: `sources/graphics/wlroots/protocol/wlr-gamma-control-unstable-v1.xml`
- **Purpose:** Privileged per-output gamma LUT control.
- **Important symbols/config:** Manager `get_gamma_control`; control events `gamma_size`, `failed`; request `set_gamma(fd)`; exclusive per-output ownership.
- **Dependencies:** `wl_output`, gamma ramp binary layout via FD mapping.
- **Integration role:** Night-light, calibration, accessibility color correction tooling.
- **Risks:** Exclusive lock conflicts; invalid LUT payload causes protocol errors/failure; output may not support gamma.
- **Study notes:** Verify exact buffer size interpretation in implementation and restore-on-destroy behavior.

## FILE: `sources/graphics/wlroots/protocol/wlr-layer-shell-unstable-v1.xml`
- **Purpose:** Creates desktop-layer surfaces (background/panels/overlays/lock screens) with explicit placement and focus semantics.
- **Important symbols/config:** `zwlr_layer_shell_v1.get_layer_surface`; layer-surface state requests (`set_size`, `set_anchor`, `set_exclusive_zone`, `set_margin`, `set_keyboard_interactivity`, `set_layer`, `set_exclusive_edge`, `ack_configure`), events `configure`/`closed`, rich error enums.
- **Dependencies:** `wl_surface` role/lifecycle, `wl_output`, `xdg_popup`, commit/ack patterns.
- **Integration role:** Foundational shell protocol for non-toplevel desktop components.
- **Risks:** Strict initial null-commit + configure-ack flow; anchor/exclusive-edge validity rules cause protocol errors; focus policy misuse can lock user input.
- **Study notes:** Test corner cases around remap/unmap, exclusive zone with corner anchors, and version-gated features (`on_demand`, `set_exclusive_edge`).

## FILE: `sources/graphics/wlroots/protocol/wlr-output-management-unstable-v1.xml`
- **Purpose:** Full output configuration protocol for enumerating heads/modes and applying atomic layout/state changes.
- **Important symbols/config:** Manager/head/mode/config/config_head interfaces; `done(serial)` snapshot model; config result events `succeeded`/`failed`/`cancelled`; v4 adaptive sync controls.
- **Dependencies:** `wl_output.transform`, fixed-point scale, dynamic hotplug lifecycle.
- **Integration role:** Backend for display settings tools and policy daemons.
- **Risks:** Must configure every head exactly once per config; stale serials cancel configs; property “set once” constraints produce protocol errors.
- **Study notes:** Treat manager `done` as transaction boundary and retry on `cancelled` with fresh serial after topology changes.

## FILE: `sources/graphics/wlroots/protocol/wlr-output-power-management-unstable-v1.xml`
- **Purpose:** Controls power mode (`on`/`off`) for outputs currently in compositor space.
- **Important symbols/config:** Manager `get_output_power`; per-output object `set_mode`; events `mode`, `failed`; enum `invalid_mode`.
- **Dependencies:** `wl_output`; complementary to output-management for non-active heads.
- **Integration role:** Idle/power daemons and shells that blank displays without full reconfiguration.
- **Risks:** Exclusive control conflicts and output disappearance invalidate objects; abrupt power state changes can disrupt UX.
- **Study notes:** Handle `failed` as terminal and recreate object when outputs reappear.

## FILE: `sources/graphics/wlroots/protocol/wlr-screencopy-unstable-v1.xml`
- **Purpose:** Captures output frames into client-provided buffers (shm and optionally linux-dmabuf).
- **Important symbols/config:** Manager capture requests (full output or region); frame lifecycle with `buffer`/`linux_dmabuf` enumeration, `buffer_done`, `copy`/`copy_with_damage`, `flags`, `damage`, `ready`/`failed`; `y_invert` flag.
- **Dependencies:** `wl_output`, `wl_buffer`, `wl_shm.format`, linux-dmabuf formats.
- **Integration role:** Screenshots, recorders, and incremental capture pipelines.
- **Risks:** One-shot frame objects (`already_used`); buffer validation failures; orientation/stride handling bugs; permission/privacy concerns.
- **Study notes:** Prefer version-aware clients (v3 buffer negotiation, v2 damage path) and robust fallback between shm/dmabuf.

## FILE: `sources/graphics/wlroots/protocol/wlr-virtual-pointer-unstable-v1.xml`
- **Purpose:** Emulates pointer devices for synthetic cursor movement/button/scroll input.
- **Important symbols/config:** Pointer requests mirror `wl_pointer` (`motion`, `motion_absolute`, `button`, `axis*`, `frame`); manager creates virtual pointer with optional seat/output binding in v2.
- **Dependencies:** `wl_pointer` enums, `wl_seat`, optional `wl_output`.
- **Integration role:** Remote desktop control, automated testing, accessibility/input virtualization.
- **Risks:** Synthetic input security surface; invalid enum values are protocol errors; incorrect axis/frame sequencing can degrade gesture behavior.
- **Study notes:** Validate compositor policy for trusted clients and mapping semantics when both seat and output hints are provided.

