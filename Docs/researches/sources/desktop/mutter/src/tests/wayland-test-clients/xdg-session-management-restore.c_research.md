# Research: sources/desktop/mutter/src/tests/wayland-test-clients/xdg-session-management-restore.c

Source group: `group-011687-5b9a29b84a60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/wayland-test-clients/wayland-test-client-utils.c`
- **Purpose:** Core test harness for Wayland client tests: display/bootstrap, surface lifecycle, event wiring, buffer allocation (SHM + dma-buf), clipboard helpers, and test-driver sync waits.
- **Important symbols/configuration:**
  - GObject types: `WaylandDisplay`, `WaylandSurface`, abstract `WaylandBuffer` + `WaylandBufferShm`/`WaylandBufferDmabuf`.
  - Signals: display (`sync-event`, `surface-painted`, `selection-owner-changed`), surface (`configure`, pointer/keyboard/button/key events).
  - Capability-gated binding in registry (`TEST_DRIVER`, `XDG_SHELL_V4/V6`, `CURSOR_SHAPE_V2`).
  - Wait helpers: `wait_for_effects_completed/window_shown/view_verified/sync_event`.
- **Dependencies:** Wayland client protocol objects, GLib/GObject main loop/signals/hash tables, GBM/DRM formats/modifiers, generated protocol headers (`test_driver`, `xdg`, `dmabuf`, color/cursor/etc.).
- **Integration role:** Shared utility layer used by almost every test client in this directory; standardizes protocol setup, drawing, and synchronization with Mutter’s test driver.
- **Risks:**
  - Heavy `g_assert`/`g_error` usage means hard abort on protocol/environment mismatch.
  - Global static callbacks (`effects_complete_callback`, etc.) are not multi-instance-safe.
  - Varargs API `wayland_display_set_selection()` is type/order fragile.
  - Many no-op listeners intentionally ignore events; behavior assumptions may hide regressions.
- **Study notes:** Start from `wayland_display_new_full()` (bootstrap path), then `handle_registry_global()` (protocol matrix), then buffer allocators (`wayland_buffer_*_allocate`) for format coverage.

---

### `sources/desktop/mutter/src/tests/wayland-test-clients/wayland-test-client-utils.h`
- **Purpose:** Public test utility API and shared structs for Wayland test clients.
- **Important symbols/configuration:**
  - `WaylandDisplayCapabilities` bitflags drive protocol version/feature expectations.
  - `WaylandDisplay` stores all bound globals, input focus state, test-driver/session state, clipboard state.
  - `WaylandSurface` tracks configure serials, size/state, paint mode, alpha/input-region flags.
  - Exposes helpers for creation, drawing, waits, selection I/O, and buffer access.
- **Dependencies:** Generated protocol client headers, Wayland client API, GLib object model, GBM/DRM types.
- **Integration role:** Contract between utility implementation and individual test binaries.
- **Risks:** Structs are exposed (not opaque), so tests can mutate internals directly; easier for tests but increases coupling.
- **Study notes:** Cross-check any direct field mutation in tests (`manual_paint`, `display->test_state`, etc.) against lifecycle assumptions in the `.c`.

---

### `sources/desktop/mutter/src/tests/wayland-test-clients/xdg-activation-before-mapped.c`
- **Purpose:** Verifies activation token flow where target window is activated before/around initial map.
- **Important symbols/configuration:**
  - `request_token()` requests token on `keyboard-enter` serial from seat/surface.
  - Sync points: `test_driver_sync_point(...,0)` before creating activated surface, then `...,1` after focus transfer.
- **Dependencies:** `xdg_activation_v1`, utility surface/display signals (`keyboard-enter`, `wait_for_sync_event`).
- **Integration role:** End-to-end compositor behavior test for focus/activation sequencing.
- **Risks:** Relies on keyboard focus event arrival; if test environment input routing changes, it can hang in wait loops.
- **Study notes:** Event chain is key: configure/commit -> keyboard enter -> token -> activate second surface -> keyboard enter on second surface.

---

### `sources/desktop/mutter/src/tests/wayland-test-clients/xdg-activation-no-serial.c`
- **Purpose:** Exercises activation token creation/activation without providing input serial.
- **Important symbols/configuration:**
  - Manual registry listener binds `xdg_activation_v1`.
  - `get_token()` commits token request without `set_serial`.
  - `handle_xdg_surface_configure()` draws and exits run loop after one configured frame.
- **Dependencies:** Utility display creation/drawing plus direct `xdg_activation_v1` protocol usage.
- **Integration role:** Negative/lenient protocol behavior check (startup notification path lacking serial).
- **Risks:** Global static state (`activation`, `surface`, `running`) and roundtrip-based waits can stall on compositor/protocol failures.
- **Study notes:** Compare with serial-based sibling test to isolate serial validation differences.

---

### `sources/desktop/mutter/src/tests/wayland-test-clients/xdg-activation-serial.c`
- **Purpose:** Validates activation using specific serial sources (pointer/key press/release), including cross-client activation.
- **Important symbols/configuration:**
  - `SerialSource` enum selected by CLI arg.
  - `get_token(surface, serial)` sets serial+surface before commit.
  - Uses parent and child displays; binds separate activation globals (`activation`/`child_activation`).
- **Dependencies:** Utility signal bridge (`button-event`, `key-event`), `xdg_activation_v1`, test-driver-capable displays.
- **Integration role:** Covers policy around which serial events are accepted for activation and whether cross-client activation works.
- **Risks:** `running` never flipped locally; relies on external harness/event side-effects to terminate. Incorrect argument leads assert abort.
- **Study notes:** Distinguish two paths: pointer events create child on `child_display`, key events create child on same display.

---

### `sources/desktop/mutter/src/tests/wayland-test-clients/xdg-apply-limits.c`
- **Purpose:** Tests xdg toplevel min/max size behavior across surface reset/remap with subsurface present.
- **Important symbols/configuration:**
  - State machine (`STATE_*`) controls configure/frame/destroy transitions.
  - `reset_surface()` detaches buffer and waits for actor-destroy callback from test driver.
  - Applies fixed limits: `xdg_toplevel_set_min_size/max_size(700,500)`.
- **Dependencies:** Utility drawing/dispatch, xdg-shell, wl_subcompositor, test-driver sync callbacks.
- **Integration role:** Regression test for compositor applying limits after actor teardown/recreation.
- **Risks:** Uses `exit(EXIT_SUCCESS)` inside frame callback; abrupt exit bypasses some cleanup. State-machine mismatches assert hard.
- **Study notes:** Trace transitions: configure1 -> frame1 -> reset/destroyed -> configure2 -> frame2 -> success.

---

### `sources/desktop/mutter/src/tests/wayland-test-clients/xdg-foreign.c`
- **Purpose:** Tests xdg-foreign v1/v2 export/import interop, including invalid handles and destruction notifications.
- **Important symbols/configuration:**
  - Binds `zxdg_exporter/importer` v1 and v2 from registry.
  - Exports `window1` via v1 and `window3` via v2; imports cross-version.
  - Parent graph mixes `set_parent_of` and native `xdg_toplevel_set_parent`.
- **Dependencies:** Utility window creation/sync event, xdg-foreign unstable v1/v2 protocols.
- **Integration role:** Interop and lifecycle test for foreign toplevel parenting APIs.
- **Risks:** Wait condition `while (!handle1 && !handle3)` exits when either handle appears, not necessarily both; can race later import usage.
- **Study notes:** Destruction phase checks imported objects receive destroyed events after exporter destroy.

---

### `sources/desktop/mutter/src/tests/wayland-test-clients/xdg-session-management-replace.c`
- **Purpose:** Validates session replacement flow: second client restores same session ID and first client gets `replaced`.
- **Important symbols/configuration:**
  - Custom `TestDisplayState` attached via `display->test_state`.
  - `xx_session_manager_v1_get_session(..., state1.id)` on second display triggers restore semantics.
  - Tracks created/restored/replaced and per-toplevel `configured/restored`.
- **Dependencies:** Experimental `session-management-v1` protocol, utility display/surface/signals.
- **Integration role:** Multi-client takeover test for compositor session manager behavior.
- **Risks:** TODO left unresolved (“client1 inert” not checked), so coverage is partial.
- **Study notes:** Key assertion is reception of `state1.received_replaced` after client2 restore path.

---

### `sources/desktop/mutter/src/tests/wayland-test-clients/xdg-session-management-restore.c`
- **Purpose:** Tests creating vs restoring a session depending on optional session ID argument.
- **Important symbols/configuration:**
  - `simple(display, session_id)` branches expected event (`created` when null, `restored` when provided).
  - Uses `xx_session_v1_restore_toplevel()` and waits until first paint sync point.
- **Dependencies:** Session-management protocol, utility signals (`surface-painted`, sync-event handshake).
- **Integration role:** Baseline restore behavior test used by parent harness checks.
- **Risks:** Global `running` gate is toggled via first `surface-painted`; if paint signal path regresses, loop hangs.
- **Study notes:** Good example of combining protocol events with utility-level “painted” signal for deterministic progression.

---

### `sources/desktop/mutter/src/tests/wayland-test-clients/xdg-session-management.c`
- **Purpose:** Core session-management functional test: add toplevels before/after initial commit and inert behavior after toplevel destruction.
- **Important symbols/configuration:**
  - `basic()` tests `xx_session_v1_add_toplevel()` timing semantics.
  - `toplevel_inert()` destroys surface then calls `xx_toplevel_session_v1_remove()` expecting no effect/crash.
- **Dependencies:** Session-management protocol + utility surface/configure dispatch.
- **Integration role:** Primary conformance/regression coverage for session association API.
- **Risks:** In `basic()`, second configure signal is connected on `toplevel1` but intended for `toplevel2`; likely test bug/flaky wait.
- **Study notes:** Verify that potential signal miswire is intentional or typo; it impacts reliability of “add after commit” branch.

---

### `sources/desktop/mutter/src/tests/wayland-test-clients/xdg-toplevel-bounds.c`
- **Purpose:** Validates `xdg_toplevel.configure_bounds` delivery and client use of bounds for rendering size.
- **Important symbols/configuration:**
  - Stores bounds in `pending_bounds_width/height` via configure-bounds callback.
  - On first configure, asserts bounds > 0 and draws `bounds - 10`.
  - Uses test-driver sync point and `sync-event` callback for completion.
- **Dependencies:** xdg-shell v4 capability, utility dispatch/drawing/sync.
- **Integration role:** Ensures compositor provides usable bounds and accepts client commits sized relative to them.
- **Risks:** State machine has assert-heavy strict path; any extra configure ordering changes can fail test.
- **Study notes:** Check protocol version gating (`WAYLAND_DISPLAY_CAPABILITY_XDG_SHELL_V4`) tied to listener signature including bounds event.

---

### `sources/desktop/mutter/src/tests/wayland-test-clients/xdg-toplevel-suspended.c`
- **Purpose:** Broad behavioral test for `XDG_TOPLEVEL_STATE_SUSPENDED` across minimize/workspace/occlusion/clone/screen-shield/delayed-map scenarios.
- **Important symbols/configuration:**
  - Helper polling: `wait_for_state()` / `wait_for_no_state()`.
  - Command IDs mapped to external harness actions through `test_driver_sync_point`.
  - Requires xdg-shell v6 capability for suspended state semantics.
- **Dependencies:** Utility surface helpers, test-driver control plane, `mtk` time macros (`s2ms`, `ms2us`).
- **Integration role:** Regression suite for compositor’s suspension policy and timing.
- **Risks:** Timing-sensitive checks (e.g., ~3s suspension threshold, 6s waits) can be flaky on loaded CI.
- **Study notes:** `test_delayed_map()` is strongest timing assertion; useful anchor for investigating suspend timeout changes.

---

### `sources/desktop/mutter/src/tests/wayland-test-clients/xdg-toplevel-tag.c`
- **Purpose:** Verifies setting toplevel tag after configure via `xdg_toplevel_tag_manager_v1`.
- **Important symbols/configuration:**
  - On first `configure`, calls `set_toplevel_tag(..., "topleveltag-test")`.
  - Uses `test_driver_sync_point(...,0)` then `wait_for_sync_event`.
- **Dependencies:** Utility display/surface, `xdg-toplevel-tag-v1` protocol via utility-bound manager.
- **Integration role:** Focused protocol smoke test for new tagging API.
- **Risks:** Assumes manager is always present/asserted by utility bootstrap; missing global aborts earlier.
- **Study notes:** Minimal case; good template for adding future one-shot protocol tests.

---

### `sources/desktop/mutter/src/tests/wayland-test-clients/ycbcr.c`
- **Purpose:** Validates YCbCr buffer format handling and color-representation coefficient/range conversions with visual verification checkpoints.
- **Important symbols/configuration:**
  - Shader generators: `shader_luma_gradient`, `shader_color_gradient`.
  - `draw()` writes raw pixels for `DRM_FORMAT_YUYV/YUV420/YUV422/YUV444` through mapped planes.
  - Color tagging via `wp_color_representation_surface_v1_set_coefficients_and_range`.
  - Verification via `wait_for_view_verified(sequence)` with expected IDs per scenario.
- **Dependencies:** Utility buffer abstraction (including multi-plane mmap), color-representation protocol, test-driver verification/effects sync.
- **Integration role:** End-to-end color pipeline regression coverage from client buffer encoding through compositor conversion.
- **Risks:** Hardcoded expected verification sequence IDs and format assumptions are brittle if renderer/reference images evolve.
- **Study notes:** Pair each `wait_for_view_verified(n)` with preceding draw/tag change to map expected reference cases quickly.

