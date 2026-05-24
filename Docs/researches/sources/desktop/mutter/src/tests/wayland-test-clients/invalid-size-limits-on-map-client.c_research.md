# Research: sources/desktop/mutter/src/tests/wayland-test-clients/invalid-size-limits-on-map-client.c

Source group: `group-011686-447ad070bded`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/wayland-test-clients/buffer-less-viewport-client.c`
- **Purpose:** Exercises `wp_viewporter` behavior when destination size is set before/around initial commits, including a very small initial buffer and later destination updates.
- **Important symbols/config:** Global `wl_surface`/`wp_viewport`; `handle_xdg_surface_configure()` acks then commits; `handle_xdg_toplevel_configure()` draws `1x1` and sets destination `200x200`.
- **Dependencies:** `wayland-test-client-utils.h`, xdg-shell, viewporter, GLib main context loop.
- **Integration role:** Minimal protocol client used by Mutter tests to validate compositor handling of viewport destination with small/implicit buffer state.
- **Risks/study notes:** Empty close handler and infinite loop mean harness must terminate externally; ordering of early `wl_surface_commit()` calls is the key thing to verify.

### `sources/desktop/mutter/src/tests/wayland-test-clients/buffer-transform.c`
- **Purpose:** Validates compositor handling of all `wl_surface_set_buffer_transform()` modes, including 90/270 paths requiring rotated buffer dimensions.
- **Important symbols/config:** `draw_main(rotated)` builds quadrant color pattern; `wait_for_configure()` waits for fullscreen size; sequential `wait_for_view_verified(display, 0..7)`.
- **Dependencies:** GBM/DRM formats via `wayland_buffer_create()`, xdg-shell fullscreen flow, test-driver verify hooks.
- **Integration role:** Reference-style visual correctness test for transform matrix/orientation logic.
- **Risks/study notes:** Uses global window size state from configure; if configure ordering changes, false failures possible; assumes buffer creation succeeds for linear XRGB8888.

### `sources/desktop/mutter/src/tests/wayland-test-clients/color-management.c`
- **Purpose:** Tests color-management protocol image descriptions from parametric metadata and ICC files, then applies them to a surface.
- **Important symbols/config:** `create_image_description_from_params()`, `create_image_description_from_icc()`, `ImageDescriptionContext`, float scaling helpers, sync points `0..4`.
- **Dependencies:** `color-management-v1` protocol, file I/O (`open`, `fstat`), `G_TEST_SRCDIR/icc-profiles/sRGB.icc`, xdg-shell setup.
- **Integration role:** Protocol conformance and state transition client for color surface metadata updates.
- **Risks/study notes:** No graceful handling for missing ICC/test env; strict asserts on creation success; close/fd cleanup is implicit through process end.

### `sources/desktop/mutter/src/tests/wayland-test-clients/color-representation.c`
- **Purpose:** Exercises `wp_color_representation_surface_v1` state setting, invalid-state error paths, and alpha interpretation ref-tests.
- **Important symbols/config:** Modes selected by `argv[1]` (`state`, `bad-state`, `bad-state-2`, `premult-reftest`); format choice (`YUV420`, `YUYV`, `ARGB8888`) drives expected validity.
- **Dependencies:** color representation protocol manager in `WaylandDisplay`, test-driver sync/verify hooks.
- **Integration role:** Validates compositor enforcement of format-dependent chroma/coefficients rules and alpha-mode rendering behavior.
- **Risks/study notes:** Assumes argument presence (`argv[1]` direct access); invalid-state cases rely on immediate protocol error/roundtrip semantics.

### `sources/desktop/mutter/src/tests/wayland-test-clients/cursor-shape.c`
- **Purpose:** Tests cursor-shape protocol correctness, invalid shape error handling, protocol version mismatch scenario, and rendering transitions.
- **Important symbols/config:** `wait_for_pointer_enter()`, global `pointer/serial`; modes `v2-shape-on-v1`, `bad-shape`, `ref-test`; optional capability `WAYLAND_DISPLAY_CAPABILITY_CURSOR_SHAPE_V2`.
- **Dependencies:** cursor-shape manager protocol, pointer enter signal from test utils, compositor verification images.
- **Integration role:** Negative/positive protocol behavior checks for shape selection versus surface cursor.
- **Risks/study notes:** Error-path success is defined as dispatch failure (`-1`); tight coupling to exact protocol error timing.

### `sources/desktop/mutter/src/tests/wayland-test-clients/cursor-tests-client.c`
- **Purpose:** Comprehensive cursor scaling/transform test across buffer-scale, viewport, cropped viewport, and shape-based cursor modes.
- **Important symbols/config:** `CursorScaleMethod`, `cursor_transform`, transform mapping helper, hotspot math under monitor transform inversion, properties `cursor-theme-size`, `scale-num`, `scale-denom`.
- **Dependencies:** `wayland-cursor`, `mtk` transform utilities, viewporter, cursor-shape protocol, test-driver sync.
- **Integration role:** Cross-checks compositor cursor size/hotspot behavior under fractional scaling and transform combinations.
- **Risks/study notes:** Heavy reliance on math/rounding (`ceilf`, `roundf`) and transform correctness; assumes cursor theme contains requested `cursor_name`.

### `sources/desktop/mutter/src/tests/wayland-test-clients/delayed-cursor.c`
- **Purpose:** Two-client coordination test for delayed cursor-shape updates across source/destination surfaces.
- **Important symbols/config:** Modes `src` and `dst`; sync points `0..3`; per-mode shape changes (`MOVE`, `TEXT`) after pointer enter and view verification.
- **Dependencies:** cursor-shape v2 capability, test-driver synchronization between processes.
- **Integration role:** Validates ordering/race handling of cursor updates when pointer focus transitions across surfaces.
- **Risks/study notes:** Requires orchestrated external harness running both roles; sync-point contract is strict.

### `sources/desktop/mutter/src/tests/wayland-test-clients/dma-buf-scanout.c`
- **Purpose:** Tests dmabuf scanout path, buffer lifetime/release, fullscreen state tracking, and optional same-buffer reuse.
- **Important symbols/config:** `active_buffers` + `buffer_listener`, `reuse_buffer`/`reused_buffer`, `on_sync_event` serial `0` stop, serial `1` redraw.
- **Dependencies:** GBM device/modifier negotiation via `display->formats`, xdg-shell fullscreen, test-driver sync points keyed by `window_state`.
- **Integration role:** Stresses direct-scanout eligibility and compositor buffer release semantics under repeated commits.
- **Risks/study notes:** Potential long-lived refs if releases fail; one assert typo checks `prev_width` in height assertion path, worth scrutiny.

### `sources/desktop/mutter/src/tests/wayland-test-clients/dnd-order.c`
- **Purpose:** Verifies drag-icon ordering differences when starting drag before vs after icon surface commit.
- **Important symbols/config:** `on_button_event()` runs two scenarios sequentially with frame callbacks and `wait_for_view_verified(0/1)`.
- **Dependencies:** `wl_data_device_manager`, unassigned surfaces from test utils, GLib main loop.
- **Integration role:** Regression guard for DnD icon visibility/order semantics in compositor transaction handling.
- **Risks/study notes:** Single button event drives whole test; assumes frame callback implies icon composited.

### `sources/desktop/mutter/src/tests/wayland-test-clients/dnd-reuse-icon.c`
- **Purpose:** Tests reusing the same drag icon surface across consecutive drags after first drag teardown.
- **Important symbols/config:** Uses `test_driver_sync_actor_destroyed()` callback to wait actor destruction; reuses `dnd_surface` with new buffer color.
- **Dependencies:** data-device protocol, test-driver actor-destroy sync, frame callbacks.
- **Integration role:** Catches lifecycle bugs where reused icon surfaces are mishandled after prior drag ends.
- **Risks/study notes:** Strong dependence on exact actor-destroy timing; if compositor destruction semantics change, test may become flaky.

### `sources/desktop/mutter/src/tests/wayland-test-clients/drm-lease.c`
- **Purpose:** Full protocol test client for `wp_drm_lease_*`: discovery, device release, lease success/failure, duplicate/empty request errors.
- **Important symbols/config:** In-memory model (`DrmLeaseClient/Device/Connector/Lease`), explicit `event_queue` assertions on event ordering, per-test entrypoints by `argv[1]`.
- **Dependencies:** `drm-lease-v1-client-protocol.h`, Wayland registry handling, errno/protocol error checks (`EPROTO`, specific enum errors).
- **Integration role:** High-coverage conformance/regression suite for Mutter DRM lease implementation and multi-client interactions.
- **Risks/study notes:** Uses hash-table iteration order in “get_at_index” helpers (not deterministic by API contract), so test assumes stable insertion/iteration behavior in practice.

### `sources/desktop/mutter/src/tests/wayland-test-clients/fixed-size-client.c`
- **Purpose:** Creates a fixed-size toplevel and keeps dispatching indefinitely.
- **Important symbols/config:** Width/height from `argv[1]/argv[2]`; `wayland_surface_fixate_size(surface)`.
- **Dependencies:** test-driver display capability and surface helper API.
- **Integration role:** Simple helper client for tests validating fixed-size behavior and configure constraints.
- **Risks/study notes:** No argument validation; infinite loop means external harness must terminate process.

### `sources/desktop/mutter/src/tests/wayland-test-clients/fractional-scale.c`
- **Purpose:** Tests fractional-scale protocol handling and redraw sizing based on preferred scale.
- **Important symbols/config:** `maybe_redraw()` gates on configure+scale readiness; `buffer = ceil(logical * scale)`; frame callback increments sync points.
- **Dependencies:** `wp_fractional_scale_manager_v1`, viewporter, xdg-shell fullscreen, test-driver sync.
- **Integration role:** Validates dynamic re-render behavior when compositor updates preferred fractional scale.
- **Risks/study notes:** State flags (`waiting_for_configure`, `waiting_for_scale`) are central; incorrect flag transitions would deadlock redraws.

### `sources/desktop/mutter/src/tests/wayland-test-clients/fullscreen.c`
- **Purpose:** Minimal fullscreen toplevel smoke test with draw on configure and sync-event-driven exit.
- **Important symbols/config:** `handle_xdg_surface_configure()` draws `10x10`; `on_sync_event(serial==0)` ends loop.
- **Dependencies:** xdg-shell, test-driver sync-event signal.
- **Integration role:** Basic fullscreen map/configure pipeline check in test harness.
- **Risks/study notes:** Relies on compositor sending expected sync event; close handler asserts unreachable.

### `sources/desktop/mutter/src/tests/wayland-test-clients/idle-inhibit.c`
- **Purpose:** Validates `zwp_idle_inhibit_manager_v1` discovery and inhibitor create/destroy flow.
- **Important symbols/config:** Registry listener binds manager by interface string; creates inhibitor for a small test surface then destroys it.
- **Dependencies:** `idle-inhibit-unstable-v1` protocol, manual registry roundtrip.
- **Integration role:** Protocol smoke test ensuring Mutter exposes and accepts idle inhibition requests.
- **Risks/study notes:** Global manager pointer must be present; test has no fallback/assert message for missing global beyond likely crash/assert downstream.

### `sources/desktop/mutter/src/tests/wayland-test-clients/invalid-geometry.c`
- **Purpose:** Sends intentionally problematic window-geometry sequences, including subsurface interactions.
- **Important symbols/config:** `on_configure()` sets geometry then commits twice via raw and helper paths; optional `with-subsurface` scenario manipulates decoration-like subsurface.
- **Dependencies:** xdg-shell geometry API, subcompositor.
- **Integration role:** Regression test for compositor robustness against common client geometry protocol violations.
- **Risks/study notes:** Intentionally invalid behavior; expected outcome depends on compositor tolerance vs strict protocol enforcement in test context.

### `sources/desktop/mutter/src/tests/wayland-test-clients/invalid-size-limits-on-map-client.c`
- **Purpose:** Tests contradictory min/max size limits at map time.
- **Important symbols/config:** Sets min `(200,200)` and max `(200,200)` while initial surface is `250x250`; configure callback asserts received size remains `250x250`.
- **Dependencies:** xdg-toplevel size-limit setters, configure signal from test utils.
- **Integration role:** Ensures compositor does not retroactively force invalid/contradictory limits during initial mapping.
- **Risks/study notes:** Infinite loop; no argv validation; behavior tightly coupled to expected policy in Mutter tests.

### `sources/desktop/mutter/src/tests/wayland-test-clients/invalid-subsurfaces.c`
- **Purpose:** Creates circular subsurface parent graphs (2-node and 3-node) and expects protocol failure.
- **Important symbols/config:** `test_circular_subsurfaces1/2`; checks `wl_display_roundtrip(...) == -1`.
- **Dependencies:** subcompositor protocol only (no xdg shell).
- **Integration role:** Negative protocol conformance checks for cycle rejection.
- **Risks/study notes:** Pure error-path test; failure to get `-1` indicates compositor accepted invalid graph.

### `sources/desktop/mutter/src/tests/wayland-test-clients/invalid-xdg-shell-actions.c`
- **Purpose:** Tries invalid xdg action (`xdg_surface_set_window_geometry(..., 0,0)`) after configure.
- **Important symbols/config:** Single-shot guard `sent_invalid_once`; runs roundtrip and exits loop on success path.
- **Dependencies:** xdg-shell; helper draw/dispatch.
- **Integration role:** Checks compositor handling/tolerance of invalid geometry action.
- **Risks/study notes:** Test currently expects no immediate fatal error (`roundtrip != -1`), so it validates robustness more than strict client kill.

### `sources/desktop/mutter/src/tests/wayland-test-clients/keyboard.c`
- **Purpose:** Multi-scenario keyboard event-order/modifier/focus-switch test client.
- **Important symbols/config:** `test_name=argv[1]`, masks `SHIFT_MASK`/`SUPER_MASK`, counters (`key_event_count`, `enter_event_count`, `sync_point_count`), detailed assertions in key/modifier callbacks.
- **Dependencies:** `wl_seat`/`wl_keyboard` registry bind, Linux keycode constants, test-driver sync points.
- **Integration role:** Verifies compositor emits key + modifier events in correct order and preserves modifier state across focus transitions.
- **Risks/study notes:** Strict event sequencing assumptions; fragile if protocol timing or synthesized events vary; direct `argv[1]` access without count checks.

### `sources/desktop/mutter/src/tests/wayland-test-clients/kms-cursor-hotplug-helper.c`
- **Purpose:** Helper for KMS cursor hotplug behavior, including cursor update and cursor-surface destruction during runtime.
- **Important symbols/config:** Two cursor images (`default`, `text`), pointer enter sets first cursor; sync-event serial `0` swaps/destroys cursor surface then syncs; serial `1` exits.
- **Dependencies:** `wl_seat` pointer path, `wayland-cursor`, xdg-shell toplevel, test-driver sync events.
- **Integration role:** Reproduces cursor-surface lifecycle events around hotplug-like sequencing.
- **Risks/study notes:** Uses `wl_surface_damage` (not damage_buffer) on cursor surface; assumes test harness drives sync serials correctly.

### `sources/desktop/mutter/src/tests/wayland-test-clients/meson.build`
- **Purpose:** Build manifest for all wayland test client executables and shared utility sources/dependencies.
- **Important symbols/config:** `wayland_test_clients` array with per-client `name`, optional `extra_deps`/`extra_sources`; loop constructs executables and `test_client_executables` map.
- **Dependencies:** Core deps (`glib`, `gobject`, `wayland-client`, `libdrm`, `libgbm`, `xkbcommon`, etc.) plus protocol-generated sources.
- **Integration role:** Central integration point wiring each client into Mutter test install/runner environment.
- **Risks/study notes:** Adding new test clients requires updating this list; missing `extra_deps` leads to link failures (e.g., cursor/mtk-specific tests).

### `sources/desktop/mutter/src/tests/wayland-test-clients/service-client.c`
- **Purpose:** Validates opening a Wayland connection via Mutter’s D-Bus service channel and using it for a test surface.
- **Important symbols/config:** `MetaDBusServiceChannel` proxy call `open_wayland_service_connection_sync`, fd extraction via `GUnixFDList`, `wl_display_connect_to_fd`.
- **Dependencies:** Generated D-Bus code (`meta-dbus-service-channel.h`), GLib/GIO Unix FD APIs, test-driver sync events.
- **Integration role:** End-to-end bridge test for service-mediated Wayland client connections (portal-backend type).
- **Risks/study notes:** Sync loop waits for `last_sync_event == 1`; no timeout path, so harness hangs on missing signal.

### `sources/desktop/mutter/src/tests/wayland-test-clients/shm-destroy-before-release.c`
- **Purpose:** Tests destroying a `wl_buffer` client resource before compositor applies queued synced-subsurface commit referencing it.
- **Important symbols/config:** Shared SHM pool resized from 1 to 2 images; synced subsurface commit queued; `wl_buffer_destroy(buffer2)` before parent commit; verifies expected visuals before/after.
- **Dependencies:** SHM protocol (`wl_shm_pool`), mmap anonymous file helper, subcompositor sync mode, test-driver sync/verify.
- **Integration role:** Regression case for compositor-side buffer lifetime handling across deferred synchronized state application.
- **Risks/study notes:** Requires compositor to retain internal buffer safely after client-side resource destroy; subtle lifetime bug detector.

### `sources/desktop/mutter/src/tests/wayland-test-clients/single-pixel-buffer.c`
- **Purpose:** Exercises single-pixel-buffer protocol across toplevel/subsurface, alpha/color variants, and buffer reuse.
- **Important symbols/config:** Global `buffer` with release listener; repeated `create_u32_rgba_buffer(...)`, `wait_for_view_verified(0..8)`, viewport scaling to window/subsurface sizes.
- **Dependencies:** `wp_single_pixel_buffer_manager_v1`, viewporter, subcompositor, fullscreen xdg flow.
- **Integration role:** Validates compositor expansion/composition of single-pixel buffers, including transparency and resource reuse semantics.
- **Risks/study notes:** Buffer release waiting is strict; any compositor retention policy change can alter timing and induce hangs.

### `sources/desktop/mutter/src/tests/wayland-test-clients/stable-rounding.c`
- **Purpose:** Tests stable fractional scaling/rounding with parent + two subsurfaces and source cropping.
- **Important symbols/config:** `maybe_redraw()` computes half-size buffers via `ceilf(logical * scale / 2)`, striped pattern generation, right quadrant uses `wp_viewport_set_source(...)`.
- **Dependencies:** fractional-scale manager, viewporter, subcompositor, test-driver sync points.
- **Integration role:** Detects off-by-one and instability issues when scaling/cropping subdivided content.
- **Risks/study notes:** Explicitly mutates `logical_width` from 640 to 638 to force tricky rounding path; highly sensitive to rounding rules.

### `sources/desktop/mutter/src/tests/wayland-test-clients/subsurface-corner-cases.c`
- **Purpose:** Large scenario test for synchronized/desynchronized subsurface mapping, movement, unmapping, recreation, stacking, and grandchild behavior.
- **Important symbols/config:** Sequence verified by `wait_for_view_verified(0..14)` with comments documenting expected state transitions.
- **Dependencies:** xdg fullscreen toplevel, subcompositor hierarchy, view verification hooks.
- **Integration role:** Broad regression suite for subsurface transaction semantics and default placement rules.
- **Risks/study notes:** Very order-dependent; any compositor pipeline reordering can break expected snapshot IDs.

### `sources/desktop/mutter/src/tests/wayland-test-clients/subsurface-parent-unmapped.c`
- **Purpose:** Reproduces popup+subsurface lifecycle where popup is dismissed and reopened on same `wl_surface`.
- **Important symbols/config:** Pointer click creates grabbing popup; popup frame callback emits sync point; `on_sync_event` clears popup role state and triggers second click path.
- **Dependencies:** `wl_seat` pointer input, xdg popup/positioner/grab, subcompositor, test-driver sync.
- **Integration role:** Regression for stale subsurface associations after parent actor destruction/unmap/remap.
- **Risks/study notes:** Infinite dispatch loop with `exit(EXIT_SUCCESS)` in callback; behavior relies on harness-generated second click after sync point 1.

### `sources/desktop/mutter/src/tests/wayland-test-clients/subsurface-remap-toplevel.c`
- **Purpose:** Tests remapping a toplevel surface with an existing subsurface after actor destruction.
- **Important symbols/config:** State machine (`STATE_*`), `test_driver_sync_actor_destroyed()` callback, reset via `wl_surface_attach(NULL)` then reinit xdg role on same surface.
- **Dependencies:** xdg-shell, subcompositor, frame callbacks, test-driver actor-destroy sync.
- **Integration role:** Ensures compositor correctly rebuilds actor tree and subsurface relation on toplevel remap.
- **Risks/study notes:** Uses `exit(EXIT_SUCCESS)` from frame callback; state transitions must remain exact.

### `sources/desktop/mutter/src/tests/wayland-test-clients/subsurface-reparenting.c`
- **Purpose:** Tests subsurface reparenting by destroying/recreating toplevel role while reusing subsurface surface.
- **Important symbols/config:** State machine with actor-destroy callback; destroys old `xdg_toplevel/xdg_surface/surface`, then reinitializes and reattaches subsurface.
- **Dependencies:** xdg-shell, subcompositor, frame callbacks, test-driver actor-destroy synchronization.
- **Integration role:** Regression guard for compositor handling of subsurface parent changes across full parent recreation.
- **Risks/study notes:** Permanent dispatch loop; success exits from callback; race-prone if actor destroy notification timing changes.

### `sources/desktop/mutter/src/tests/wayland-test-clients/surface-scale-client.c`
- **Purpose:** Verifies preferred fractional scales and integer preferred buffer scales are consistent across toplevel, cursor surface, and subsurface.
- **Important symbols/config:** `watch_preferred_scales()`, `check_scales()`, pointer-enter creates cursor surface and sets cursor image, sync serial carries scale changes.
- **Dependencies:** fractional-scale protocol, `wayland-cursor`, subcompositor, test-driver sync-event signaling.
- **Integration role:** Cross-surface scale propagation/regression test including cursor-specific path.
- **Risks/study notes:** Loop logic assumes sync serial values encode scale and eventually become `0` to stop; strict epsilon checks can expose tiny float mismatches.

### `sources/desktop/mutter/src/tests/wayland-test-clients/toplevel-reuse-surface.c`
- **Purpose:** Tests destroying and recreating xdg toplevel role on the same `wl_surface` after unmapping.
- **Important symbols/config:** `TestWindow.state` transitions, first configure paints/unmaps/recreates role, second configure repaints then done.
- **Dependencies:** xdg-shell role APIs, effect completion wait helper.
- **Integration role:** Validates role lifecycle correctness and surface reuse semantics in compositor.
- **Risks/study notes:** Blocking waits inside configure handler (`wait_for_effects_completed`) rely on reentrancy assumptions in test harness.

### `sources/desktop/mutter/src/tests/wayland-test-clients/toplevel-show-states.c`
- **Purpose:** Verifies shown-state/surface-painted flow for xdg shell (with V6 capability enabled in test display).
- **Important symbols/config:** Sends sync point `0`, waits, then listens for `surface-painted` and sends sync point `1` before exit.
- **Dependencies:** test-driver capability flags include `WAYLAND_DISPLAY_CAPABILITY_XDG_SHELL_V6`, surface helper.
- **Integration role:** Lightweight coordination client for tests asserting toplevel show-state transitions.
- **Risks/study notes:** Depends on compositor emitting `surface-painted`; no timeout fallback.

### Cross-file study notes
- Most clients are **protocol conformance/regression harnesses** with strict event ordering and external orchestration via `test_driver_sync_point`, `wait_for_sync_event`, and `wait_for_view_verified`.
- Common dependency hub is `wayland-test-client-utils.*`; behavior of helper abstractions (dispatch, drawing, signals, protocol managers) is critical to interpreting failures.
- Many binaries intentionally run forever or exit from callbacks; test runner must own lifecycle/timeout handling.

