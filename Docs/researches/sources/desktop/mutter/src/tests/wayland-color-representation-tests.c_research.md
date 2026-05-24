# Research: sources/desktop/mutter/src/tests/wayland-color-representation-tests.c

Source group: `group-011656-ea1ae2cb4001`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/stage-view-tests.c`
- **Purpose:** Validates Clutter stage-view behavior across multi-monitor layouts: view membership, signal emission, reparent/hide edge cases, frame-clock selection, timeline clock migration, hotplug rebuilds, and X11 frame-drawn fallback paths.
- **Important symbols/config:** `initial_test_case_setup` (2x1024x768 outputs), helpers `is_on_stage_views()`, `assert_is_stage_view()`, `ensure_view_count()`, and many `meta_test_actor_stage_views_*` cases; uses `META_CONTEXT_TEST_FLAG_TEST_CLIENT | META_CONTEXT_TEST_FLAG_NO_ANIMATIONS`.
- **Dependencies:** Clutter stage/view internals, monitor test harness (`meta_create_monitor_test_setup`, `meta_monitor_manager_test_emulate_hotplug`), Meta test client APIs, X11 window actor internals.
- **Integration role:** Regression net for compositor correctness when stage views are rebuilt/cleared; protects frame scheduling/timeline routing and X11 `_NET_WM_FRAME_DRAWN` behavior during monitor churn.
- **Risks:** Timing-sensitive loops (`meta_wait_for_paint`, GLib main loop), reliance on private APIs, and fragile assumptions about exact signal/order semantics.
- **Study notes:** Trace tests by scenario: static layout -> movement/reparent/hide -> hotplug rebuild -> frame clocks/timelines -> resource freeing -> X11 queue-frame-drawn fallback.

### `sources/desktop/mutter/src/tests/surface-scale-tests.c`
- **Purpose:** Tests Wayland surface/cursor scaling across dynamic monitor scale changes (2.0 then 2.5) with an active client.
- **Important symbols/config:** `test_case_base_setup`; `bump_output_serial()` forces monitor identity/version changes; sync handshake uses `meta_wayland_test_driver_emit_sync_event(scale*120)`.
- **Dependencies:** Monitor emulation, Wayland test driver/client utilities, cursor stack (`meta_get_current_cursor`, `meta_wait_for_cursor_change`).
- **Integration role:** Ensures scale transitions propagate correctly to live Wayland clients and cursor pipeline.
- **Risks:** Serial/scale sequencing is strict; missing sync can produce flaky assertions.
- **Study notes:** Focus on why output serial bump is mandatory before each emulated hotplug.

### `sources/desktop/mutter/src/tests/test-client.c`
- **Purpose:** Script-driven GTK test client process used by Mutter tests to create/manipulate windows and emit deterministic replies (`OK`).
- **Important symbols/config:** Global command interpreter `process_line()`, `windows` hash table, `--wayland`/X11 mode switch, sync flow controls (`stop_after_next`, `continue`, `sleep`), popup helpers and X11 WM protocol controls.
- **Dependencies:** GTK/GDK, X11/XRandR/XSync, Wayland GDK exported-handle APIs, GLib async I/O.
- **Integration role:** Acts as controllable external client endpoint for `MetaTestClient` orchestration in integration tests.
- **Risks:** Very large command surface; mixed sync/async read paths; backend-specific branches can drift; direct X11 protocol mutation is brittle.
- **Study notes:** Start with command taxonomy: lifecycle, focus/protocol, geometry/state, assertions, clipboard/popup, flow-control.

### `sources/desktop/mutter/src/tests/test-runner.c`
- **Purpose:** Executes `.metatest` scripts, dispatching high-level commands into Mutter internals and test clients, then prints TAP-like `ok/not ok`.
- **Important symbols/config:** `TestCase` runtime state; core dispatcher `test_case_do()`; wait pipeline (`test_case_wait`, `test_case_dispatch`); monitor/workspace/input/assert command families; `BAD_COMMAND` macro.
- **Dependencies:** Meta display/compositor/workspace/window internals, virtual input, monitor config manager, Wayland/X11-private helpers, GLib/GIO file enumeration.
- **Integration role:** Main scenario engine binding textual metatest scripts to compositor actions and assertions.
- **Risks:** Monolithic command parser (hard to maintain), heavy private-API coupling, and cleanup failures intentionally treated as fatal pollution risks.
- **Study notes:** Read in layers: lifecycle (`new_client/quit_client`) -> state mutators -> assertions -> synchronization semantics -> cleanup invariants.

### `sources/desktop/mutter/src/tests/tiling-hotplug-test.c`
- **Purpose:** Regressions for window tiling state across monitor hotplug/unplug sequences.
- **Important symbols/config:** `meta_test_monitor_wm_tiling()` runs two multi-step scenarios; uses Wayland test client and direct `MetaWindow` operations (`meta_window_tile`, `meta_window_move_to_monitor`).
- **Dependencies:** Monitor-tests common harness, compositor laters dispatch helper, core window private APIs.
- **Integration role:** Guards WM tiling logic under topology churn.
- **Risks:** Scenario ordering is stateful; missing dispatch/wait can hide race conditions.
- **Study notes:** Treat as scenario test, not unit test: comments define the canonical flow.

### `sources/desktop/mutter/src/tests/unit-tests.c`
- **Purpose:** Aggregates unit-style test suites and includes explicit tests for `MetaLaters` ordering semantics.
- **Important symbols/config:** Global `test_context`; tests `meta_test_util_later_order()` and `meta_test_util_later_schedule_from_later()` validate callback ordering across later phases.
- **Dependencies:** Meta compositor/display/laters plus imported test initializers (`boxes`, `monitor transform`, `HDR metadata`, etc.).
- **Integration role:** Entry point for non-scenario internal logic tests.
- **Risks:** Event-loop ordering assumptions may be backend-sensitive.
- **Study notes:** Key invariant: callbacks in same later bucket run LIFO; scheduling a later-phase callback from earlier phase is honored before redraw.

### `sources/desktop/mutter/src/tests/unit-tests.h`
- **Purpose:** Shared declaration of global `MetaContext *test_context` for unit-test modules.
- **Important symbols/config:** `extern MetaContext *test_context;`.
- **Dependencies:** `meta/meta-context.h`.
- **Integration role:** Lightweight cross-file test context linkage.
- **Risks:** Global mutable state; avoid misuse across independently-run binaries.
- **Study notes:** Minimal header, but central for unit test helpers expecting global context access.

### `sources/desktop/mutter/src/tests/viewport-tests.c`
- **Purpose:** Tests Wayland buffer-less viewport behavior and resulting frame geometry.
- **Important symbols/config:** `test_wayland_viewport_buffer_less()` asserts window rect `(400,400,200x200)`; setup creates `MetaWaylandTestDriver` and a 1000x1000 virtual monitor in `before-tests`.
- **Dependencies:** Headless test context, Wayland test client/driver, monitor test utilities.
- **Integration role:** Validates viewport protocol handling when no buffer is attached in expected states.
- **Risks:** Busy-wait loops on window visibility can stall if client protocol changes.
- **Study notes:** Observe explicit use of `META_TEST_RUN_FLAG_CAN_SKIP` for environment-dependent execution.

### `sources/desktop/mutter/src/tests/wayland-buffer-tests.c`
- **Purpose:** Runs Wayland buffer-related client scenarios (transform, single-pixel, YCbCr, shm-destroy-before-release).
- **Important symbols/config:** Thin wrappers around `meta_wayland_test_client_new(...)`; one test checks expected warning log on invalid shm lifecycle.
- **Dependencies:** Wayland test runner/driver utilities.
- **Integration role:** Smoke/regression harness for protocol/client fixtures implemented in separate test clients.
- **Risks:** Most assertions are delegated externally; failures may be opaque without client-side fixture context.
- **Study notes:** Start from the referenced client names (`buffer-transform`, `ycbcr`, etc.) to locate deep behavior checks.

### `sources/desktop/mutter/src/tests/wayland-client-tests.c`
- **Purpose:** Verifies lifecycle semantics of `MetaWaylandClient` when connection is owned/used indirectly from another thread.
- **Important symbols/config:** Thread funcs for self-terminate and indefinite dispatch; signal `client-destroyed`; tests `indirect/self-terminate` and `indirect/destroy`.
- **Dependencies:** libwayland-client, `meta-wayland-client-private`, GLib threads/main-loop iteration.
- **Integration role:** Protects compositor-side cleanup and destruction signaling around client FD ownership.
- **Risks:** Cross-thread timing and busy iteration loops can be flaky under load.
- **Study notes:** Distinguish two cases: peer disconnects itself vs compositor destroys client while peer dispatch loop runs.

### `sources/desktop/mutter/src/tests/wayland-color-management-test.c`
- **Purpose:** Validates Wayland color-management protocol mapping to internal `ClutterColorState` models, including ICC paths.
- **Important symbols/config:** `color_management()` sync-point sequence 0..4 asserts colorspace/EOTF/luminance/primaries and ICC state; `TEST_COLOR_EPSILON` for float comparisons.
- **Dependencies:** Wayland test driver/client, color-state APIs, Wayland surface internals, virtual monitor setup.
- **Integration role:** Regression coverage for color pipeline state transitions from client protocol to compositor rendering metadata.
- **Risks:** Float tolerance and protocol sequencing are strict; implementation changes to defaults can break expectations.
- **Study notes:** Map each sync point to one color model mode: default sRGB -> BT2020 PQ HDR-like -> explicit sRGB luminance -> explicit primaries/gamma -> ICC profile.

### `sources/desktop/mutter/src/tests/wayland-color-representation-tests.c`
- **Purpose:** Tests Wayland color-representation state handling (premult/coefficient enums), invalid-state error handling, and premult reftest.
- **Important symbols/config:** `get_surface_from_window()` inspects `surface->committed_state`; sync points drive state transitions; expected warning logs for invalid client behavior.
- **Dependencies:** Wayland test runner/driver, Wayland surface/window private structs.
- **Integration role:** Ensures protocol fields are committed/reset correctly and malformed requests are rejected.
- **Risks:** Uses private struct fields directly; brittle if state layout changes.
- **Study notes:** The `state` test is the core semantic validator; `bad-state*` are protocol robustness checks.

### `sources/desktop/mutter/src/tests/wayland-cursor-tests.c`
- **Purpose:** Covers cursor-shape protocol validation and delayed cursor updates across pointer focus transitions.
- **Important symbols/config:** `cursor_shape()` runs invalid-protocol subcases and reftest; `delayed_cursor()` orchestrates two clients (`src`/`dst`) with explicit pointer motion and sync points.
- **Dependencies:** Backend cursor controls (`meta_backend_inhibit_hw_cursor`), virtual pointer device, Wayland test runner/utilities.
- **Integration role:** Guards compositor cursor state machine, including client error paths and delayed updates.
- **Risks:** Hardware cursor workaround indicates known renderer fragility; motion timing can be environment-sensitive.
- **Study notes:** Follow pointer path comments in `delayed_cursor()`; they encode expected focus/cursor transitions.

### `sources/desktop/mutter/src/tests/wayland-drm-lease-tests.c`
- **Purpose:** Tests Wayland DRM lease protocol behaviors: connection, request validation, and error handling.
- **Important symbols/config:** Multiple short test cases with expected warnings on invalid requests; `before-tests` configures `gpu-path` into test driver and applies `vkms-640x480.xml`.
- **Dependencies:** Native backend/KMS APIs, monitor manager reload, Wayland test driver/client.
- **Integration role:** Privileged protocol regression coverage for leasing outputs to clients.
- **Risks:** Guarded by `#ifndef MUTTER_PRIVILEGED_TEST`; may silently no-op outside privileged env; strong dependency on VKMS/KMS setup.
- **Study notes:** Environment setup is half the test; failures often indicate harness/device config, not protocol logic alone.

### `sources/desktop/mutter/src/tests/wayland-fractional-scale-test.c`
- **Purpose:** Verifies fractional-scale monitor reconfiguration updates Wayland surface logical size while preserving buffer pixel size.
- **Important symbols/config:** Macros `assert_wayland_surface_size` / `assert_wayland_buffer_size`; sync points 0/1/2 around monitor configs `1.25` and `1.5`.
- **Dependencies:** Virtual monitor + custom monitor XML configs, Wayland test driver/client, monitor manager reload.
- **Integration role:** Protects client-visible sizing semantics under fractional scaling.
- **Risks:** Depends on external XML monitor config fixtures and exact layout math.
- **Study notes:** Key invariant: logical size shrinks with scale (`1920x1080 -> 1536x864 -> 1280x720`) while buffer remains `1920x1080`.

