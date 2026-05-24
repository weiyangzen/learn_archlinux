# Research: sources/desktop/mutter/src/tests/native-persistent-virtual-monitor.c

Source group: `group-011655-bd1c04a3d6ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/native-kms-hotplug.c`
- **Purpose:** End-to-end hotplug regression tests for native KMS monitor handling across redraw/present cycles, config switching, and power-save interactions.
- **Important symbols/config:** `State { INIT, PAINTED, PRESENTED }`; tests `/hotplug/reload`, `/hotplug/disconnect-connect`, `/hotplug/switch-config`, `/hotplug/power-save-no-implicit-on`; uses `META_CONTEXT_TEST_TYPE_VKMS` + `META_CONTEXT_TEST_FLAG_NO_X11`.
- **Dependencies:** Clutter stage signals (`after-paint`, `presented`), `MetaMonitorManager`, `MetaUdev`, DRM mock filters (`DRM_MOCK_CALL_FILTER_GET_CONNECTOR`), virtual input (`libevdev uinput`, `ClutterVirtualInputDevice`), DBus property set for `org.gnome.Mutter.DisplayConfig.PowerSaveMode`.
- **Integration role:** Validates compositor behavior when connectors disappear/reappear during and after page flips; verifies monitor list transitions and that hotplug does not implicitly force power-save mode changes.
- **Risks:** Busy `g_main_context_iteration` loops can hang if signals do not arrive; high coupling to timing/order of paint/present and mock hotplug semantics.
- **Study notes:** Track state machine transitions and where monitor counts are asserted before/after `meta_wait_for_monitors_changed()`.

### `sources/desktop/mutter/src/tests/native-kms-render.c`
- **Purpose:** Native KMS rendering tests for frame update invariants, direct scanout correctness, fallback behavior, update inhibition, hotplug interaction, and empty monitor config recovery.
- **Important symbols/config:** `KmsRenderingTest` state bag; tests under `/backends/native/kms/render/*`; `CLUTTER_PAINT=disable-triple-buffering` set in `main`.
- **Dependencies:** KMS internals (`MetaKmsDevice`, `MetaKmsUpdate`, atomic/non-atomic paths), DRM ioctls (`drmModeGetCrtc`), Wayland test driver/client (`dma-buf-scanout`), DRM mock error injection for commit/flip failures.
- **Integration role:** Confirms whether displayed CRTC FB matches scanout buffer, and that scanout failure paths repaint fallback content and still present.
- **Risks:** Heavily asynchronous and timing-sensitive; assertions depend on precise signal ordering and kernel-thread behavior (`MUTTER_DEBUG_KMS_THREAD_TYPE` gate).
- **Study notes:** Follow `on_scanout_before_paint` → sabotage → result listener → fallback repaint guard flow; this is the core failure-recovery path.

### `sources/desktop/mutter/src/tests/native-kms-updates.c`
- **Purpose:** Unit/integration tests for `MetaKmsUpdate` construction, merge semantics, page-flip callbacks, and callback-context threading.
- **Important symbols/config:** `populate_update()` with `POPULATE_UPDATE_FLAG_PLANE/MODE`; tests `/backends/native/kms/update/*`; `PageFlipData`, `ThreadData`, `CallbackData`.
- **Dependencies:** KMS update APIs (plane assignment, mode sets, gamma, connector/CRTC properties), VKMS test helpers, GLib threading/main contexts.
- **Integration role:** Acts as correctness contract for update object contents and listener lifecycle across same-thread and off-thread callback contexts.
- **Risks:** Thread/context registration mistakes can deadlock; merge assertions assume exact precedence rules (e.g., later cursor/privacy/max_bpc overrides).
- **Study notes:** `meta_kms_update_merge_from()` assertions clearly document intended override behavior.

### `sources/desktop/mutter/src/tests/native-kms.c`
- **Purpose:** Focused test of KMS kernel-thread inhibition/uninhibition behavior.
- **Important symbols/config:** `/backends/native/kms/inhibit-kernel-thread`; callbacks `assert_not_thread`/`assert_thread`; `meta_kms_inhibit_kernel_thread()` and `_uninhibit_`.
- **Dependencies:** `MetaBackendNative`, `MetaKms` as `MetaThread`.
- **Integration role:** Verifies task execution switches between dedicated thread and caller thread when kernel thread is inhibited.
- **Risks:** Relies on eventual `g_main_context_iteration()` flush to complete posted task.
- **Study notes:** Small but important for debugging “user-thread vs kernel-thread” execution mode issues.

### `sources/desktop/mutter/src/tests/native-persistent-virtual-monitor.c`
- **Purpose:** Startup/runtime test that `--virtual-monitor 800x600` produces a persistent monitor with expected logical layout and successful paint.
- **Important symbols/config:** Launch args force `--wayland --headless --virtual-monitor 800x600`; plugin type `META_TYPE_TEST_SHELL`.
- **Dependencies:** `MetaContext` lifecycle (`configure/setup/start/run_main_loop`), monitor manager/logical monitor APIs.
- **Integration role:** Validates command-line virtual monitor provisioning path in non-test-context startup flow.
- **Risks:** Depends on `presented` arriving; if rendering pipeline stalls, termination never happens.
- **Study notes:** Useful reference for full `MetaContext` (non-`meta_create_test_context`) bootstrapping in tests.

### `sources/desktop/mutter/src/tests/native-pointer-constraints.c`
- **Purpose:** Regression test for pointer validity/current-monitor selection across hotplug and custom monitor config with pointer constraints.
- **Important symbols/config:** `/backends/native/pointer-constraints/warp-on-hotplug`; uses `pointer-constraint.xml` via `meta_set_custom_monitor_config_full`.
- **Dependencies:** virtual monitors, virtual pointer device, cursor tracker, Wayland test client helper commands.
- **Integration role:** Ensures pointer remains on a valid logical monitor as monitor topology changes and client windows appear.
- **Risks:** Minimal explicit coordinate assertions; mostly asserts non-null current logical monitor, so some subtle misplacement could pass.
- **Study notes:** Good entry point for monitor+input integration path, but pair with stricter coordinate tests elsewhere.

### `sources/desktop/mutter/src/tests/native-screen-cast.c`
- **Purpose:** Harness tests that run external screen-cast clients and respond to simple text commands (currently `post_damage`).
- **Important symbols/config:** tests `/backends/native/screen-cast/record-virtual` and `/record-virtual-driver`; async line reader over subprocess stdout.
- **Dependencies:** `meta_launch_test_executable`, `meta_wait_test_process`, stage redraw, GLib async stream I/O.
- **Integration role:** Parent-side coordinator for screen-cast client-driver binaries.
- **Risks:** Unknown command is fatal; command protocol is stringly typed and minimal.
- **Study notes:** Command-processing path is tiny; failures are usually in client binaries or DBus/PipeWire setup, not here.

### `sources/desktop/mutter/src/tests/native-thread.c`
- **Purpose:** Comprehensive behavioral test suite for `MetaThread` APIs: sync/async impl tasks, callback queueing/destruction, FD/idle sources, flushing, thread-type changes, off-thread use, scheduling priority.
- **Important symbols/config:** extensive state structs (`AsyncData`, `FlushData`, `CallbackData`, etc.); tests under `/backends/native/thread/*`.
- **Dependencies:** `meta-thread-impl` internals, GLib threads/main loops/condvars, RTKit DBus mock (`org.freedesktop.RealtimeKit1`).
- **Integration role:** Defines many contract-level guarantees for thread execution context and callback delivery semantics.
- **Risks:** High complexity and long-running timing paths (`sleep` in flush tests); brittle if scheduler assumptions change.
- **Study notes:** `run_thread_tests()` is the core map of expected thread subsystem behavior; read sequentially.

### `sources/desktop/mutter/src/tests/native-virtual-monitor.c`
- **Purpose:** Test creation/removal of a headless virtual monitor and associated config/view lifecycle.
- **Important symbols/config:** `/backends/native/virtual-monitor/create`; verifies vendor/product/serial and ref-test snapshots before/after adding actor.
- **Dependencies:** monitor manager/config manager, renderer views, ref-test verification helpers.
- **Integration role:** Ensures virtual monitor creation produces consistent monitor config + render target and cleans up to empty state on removal.
- **Risks:** Ref-image comparisons can be environment-sensitive if rendering changes.
- **Study notes:** Good reference for expected empty→configured→empty monitor manager transitions.

### `sources/desktop/mutter/src/tests/org.gnome.mutter.test.gschema.xml`
- **Purpose:** Test schema defining a single key binding setting for tests.
- **Important symbols/config:** schema `org.gnome.mutter.test`; key `test-binding` type `as`, default `['<Super>t']`.
- **Dependencies:** GSettings schema infrastructure.
- **Integration role:** Provides deterministic test-only settings namespace.
- **Risks:** Very low; only one key.
- **Study notes:** Useful when tests require a known binding without touching production schemas.

### `sources/desktop/mutter/src/tests/orientation-manager-unit-tests.c`
- **Purpose:** Unit tests for orientation manager behavior with/without sensor daemon/device and for orientation-changed signal behavior.
- **Important symbols/config:** tests `/backends/orientation-manager/*`; uses `MetaSensorsProxyMock`.
- **Dependencies:** `MetaOrientationManager`, mock sensors proxy, GLib main loop/timeout.
- **Integration role:** Validates orientation state propagation from sensor proxy into compositor-facing API.
- **Risks:** Polling loops may wait indefinitely if mock signaling fails.
- **Study notes:** Loop over all `META_N_ORIENTATIONS` documents expected “no signal on UNDEFINED” behavior.

### `sources/desktop/mutter/src/tests/orientation-manager-unit-tests.h`
- **Purpose:** Header exposing orientation test initializer.
- **Important symbols/config:** `init_orientation_manager_tests(void)`.
- **Dependencies:** `meta/meta-orientation-manager.h`.
- **Integration role:** Enables test-suite aggregation without embedding implementation details.
- **Risks:** None notable.
- **Study notes:** Pure declaration file.

### `sources/desktop/mutter/src/tests/ref-test-sanity.c`
- **Purpose:** Sanity-check for reference image test infrastructure (pass + expected-fail mismatch path).
- **Important symbols/config:** `/tests/ref-test/sanity`; setup/teardown create a virtual monitor; deliberate mismatch guarded by expected critical log.
- **Dependencies:** virtual monitor APIs, `meta_ref_test_verify_view`, Clutter stage actors.
- **Integration role:** Validates that ref-test mechanism both accepts matching frames and reports pixel-difference failures.
- **Risks:** Baseline image drift can fail unexpectedly; expected log pattern must match message text.
- **Study notes:** Demonstrates proper use of `g_test_expect_message()` around intentional mismatch.

### `sources/desktop/mutter/src/tests/remote-desktop-tests-client.c`
- **Purpose:** Remote-desktop client helper binary that drives libei input and cooperates with parent test via stdin/stdout command protocol.
- **Important symbols/config:** test modes `emit-after-unbind`, `keyboard-layout`, `change-viewport`; `send_command()` expects `OK` responses.
- **Dependencies:** `remote-desktop-utils`, PipeWire init, libei device events, Linux keycodes.
- **Integration role:** Simulates real remote desktop sender behavior against Mutter remote desktop/screencast services.
- **Risks:** Protocol coupling to parent (`flush_input`, `switch_keyboard_layout`, `update_viewports`) can break silently if command names drift.
- **Study notes:** Old device refs after capability/layout change are intentionally used to stress invalidation/rebind behavior.

### `sources/desktop/mutter/src/tests/remote-desktop-tests.c`
- **Purpose:** Parent-side tests coordinating `mutter-remote-desktop-tests-client` and servicing its control commands.
- **Important symbols/config:** tests `/backends/native/remote-desktop/{emit-after-unbind,keyboard-layout,change-viewport}`; `remote_desktop_test_client_command()`.
- **Dependencies:** backend keymap async API, DBus session manager/session lookup, EIS viewport-change signal, subprocess command watcher.
- **Integration role:** Verifies end-to-end remote desktop behavior for capability unbind, keymap switch propagation, and viewport updates.
- **Risks:** Relies on subprocess text protocol and session teardown timing loops.
- **Study notes:** `change-viewport` final assertion checks pointer remains at `(1.0,1.0)` after viewport update path.

### `sources/desktop/mutter/src/tests/remote-desktop-utils.c`
- **Purpose:** Shared utility layer for remote desktop and screencast tests: PipeWire setup, stream processing, DBus session management, EIS input plumbing.
- **Important symbols/config:** global PipeWire core/context/source; `Stream`, `Session`, `RemoteDesktop`, `ScreenCast` lifecycle APIs; cursor metadata extraction; `session_add/remove_seat_capability`.
- **Dependencies:** PipeWire (`pw_*`, SPA pods/meta), libei, generated DBus proxies for RemoteDesktop/ScreenCast.
- **Integration role:** Central integration glue used by multiple test binaries; abstracts low-level event loops and protocol boilerplate.
- **Risks:** Global singleton PipeWire state can limit parallel test isolation; many fatal `g_error` paths.
- **Study notes:** `on_stream_process()` keeps latest buffer semantics by dequeuing all and retaining most recent; important for cursor/frame assertions.

### `sources/desktop/mutter/src/tests/remote-desktop-utils.h`
- **Purpose:** Public test utility API/types for remote desktop and screencast helper programs.
- **Important symbols/config:** enums `CursorMode`, `StreamType`; structs `Stream`, `Session`, `RemoteDesktop`, `ScreenCast`; helper macro `assert_cursor_position`.
- **Dependencies:** libei, PipeWire/SPA, generated DBus headers.
- **Integration role:** Shared contract between `remote-desktop-utils.c` and client test binaries.
- **Risks:** Structs are exposed (not opaque), so internal layout changes ripple to all users.
- **Study notes:** `cursor_mode_from_string()` asserts on unknown values (no graceful fallback).

### `sources/desktop/mutter/src/tests/screen-cast-client-driver.c`
- **Purpose:** Dedicated driver-mode screencast client validating explicit frame triggering, resize renegotiation, compositor-damage-driven frames, and pointer-driven updates.
- **Important symbols/config:** uses PipeWire `PW_STREAM_FLAG_DRIVER`; `ignore_requests` gate for `SPA_NODE_COMMAND_RequestProcess`; command output `post_damage`.
- **Dependencies:** PipeWire loop/stream APIs, ScreenCast/RemoteDesktop DBus proxies.
- **Integration role:** Pairs with `native-screen-cast.c` parent harness; tests stricter frame sequencing than generic client.
- **Risks:** Duplicates utility logic rather than reusing shared module; can diverge from `remote-desktop-utils` behavior.
- **Study notes:** `active_buffer` management + `requested_buffer` flag prevents request-process reentrancy issues.

### `sources/desktop/mutter/src/tests/screen-cast-client.c`
- **Purpose:** Basic screencast client integration test for initial frame delivery, cursor metadata updates, and stream resizing.
- **Important symbols/config:** virtual stream 50x40 metadata cursor mode; waits for node/streaming/render and cursor `(5,6)`.
- **Dependencies:** shared `remote-desktop-utils` APIs.
- **Integration role:** Acts as simpler counterpart to driver client, used by `native-screen-cast.c`.
- **Risks:** `stream_wait_for_cursor_position` loop condition uses `&&` (waits while both mismatch), which may pass earlier than intended if one axis matches.
- **Study notes:** Good “happy-path” reference for setting up RemoteDesktop + ScreenCast together.

### `sources/desktop/mutter/src/tests/service-channel-tests.c`
- **Purpose:** Tests service-channel integration for identifying portal backend Wayland clients and opening tagged Wayland connections via DBus.
- **Important symbols/config:** tests `/service-channel/wayland` and `/service-channel/open-wayland-connection`; uses `OpenWaylandConnection` with `window-tag`.
- **Dependencies:** service channel/core Wayland internals, DBus proxy+FD passing (`GUnixFDList`), Wayland test client utilities.
- **Integration role:** Validates trusted service-client path and window tagging for service-channel-created Wayland clients.
- **Risks:** Threaded DBus/Wayland connection setup is timing-sensitive; potential hangs while waiting for client termination.
- **Study notes:** `on_before_tests` creates virtual monitor and test driver; required environment for client window creation/sync.

### `sources/desktop/mutter/src/tests/socket-launch.sh`
- **Purpose:** Tiny launcher wrapper exporting `LISTEN_PID=$$` then `exec`ing target command.
- **Important symbols/config:** environment variable `LISTEN_PID`.
- **Dependencies:** POSIX shell.
- **Integration role:** Supports socket-activated style test launching expectations.
- **Risks:** No validation of passed command.
- **Study notes:** Minimal helper; behavior is deterministic.

### `sources/desktop/mutter/src/tests/stacking.test.in`
- **Purpose:** Installed-test descriptor template for stacking metatests.
- **Important symbols/config:** `Exec` uses `mutter-installed-dbus-session.py` and `mutter-test-runner`; placeholders like `@stacking_test@`, `@libexecdir@`, `@apiversion@`; TAP output.
- **Dependencies:** installed-test infrastructure, dbus session wrapper, test runner.
- **Integration role:** Packaging/runtime glue to execute stacking tests in installed environment.
- **Risks:** Path substitution mistakes at build/install time break runtime execution.
- **Study notes:** Useful for understanding how `.metatest` files are launched outside build tree.

### `sources/desktop/mutter/src/tests/stage-tests.c`
- **Purpose:** Regression test for stage scheduling when stage is initially hidden and device-added event is queued.
- **Important symbols/config:** `/stage/scheduling/delayed-show`; plugin option `show-stage=false`.
- **Dependencies:** stage/event filter APIs, virtual monitor creation, virtual input device creation.
- **Integration role:** Ensures delayed stage show with pending device events still reaches paint/present without dropping scheduling.
- **Risks:** Event-dependent polling loop can hang if `CLUTTER_DEVICE_ADDED` not observed.
- **Study notes:** Sequence is key: create monitor → register filter → create device → schedule update → show stage → wait for presented.

