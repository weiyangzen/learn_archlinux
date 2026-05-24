# Research: sources/desktop/kwin/autotests/wayland/server/test_keyboard_shortcuts_inhibitor_interface.cpp

Source group: `group-010915-91747d25ab74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/autotests/wayland/server/CMakeLists.txt`
- **Purpose:** Defines Wayland server autotest executables and registers them with CTest.
- **Important symbols/configuration:** `add_executable(...)`, `target_link_libraries(...)`, `add_test(...)`, `ecm_mark_as_test(...)`; protocol codegen via `qt6_generate_wayland_protocol_client_sources(...)` for tablet, data-control, keyboard-shortcuts-inhibit, viewporter, screencast, input-method, layer-shell, text-input-v3.
- **Dependencies:** Qt6 (`Qt::Test`, `Qt::Gui`), `kwin`, `Wayland::Server`, `Wayland::Client`, `Plasma::KWaylandClient`, protocol XMLs from `WaylandProtocols_DATADIR`, `PLASMA_WAYLAND_PROTOCOLS_DIR`, and project-local protocol files.
- **Integration role:** Build-layer glue that binds generated protocol stubs and test sources to KWin’s internal test harness.
- **Risks:** Several tests rely on unstable/staging protocols; `testDataControlInterface` sources are listed both in `add_executable` and `target_sources` (maintenance/duplication risk).
- **Study notes:** Good index for protocol coverage scope and external protocol version usage in this test suite.

## `sources/desktop/kwin/autotests/wayland/server/test_datacontrol_interface.cpp`
- **Purpose:** Validates server/client behavior of ext-data-control v1 for clipboard and primary selection sync.
- **Important symbols/configuration:** Faux client wrappers (`DataControlDeviceManager`, `DataControlDevice`, `DataControlOffer`, `DataControlSource`), server-side `TestDataSource : AbstractDataSource`, tests for copy-to-control, copy-from-control, primary selection, and “Klipper race” behavior.
- **Dependencies:** KWin Wayland server interfaces (`Display`, `SeatInterface`, `DataControlDeviceManagerV1Interface`), KWayland client plumbing, generated `qwayland-ext-data-control-v1`.
- **Integration role:** Regression coverage for clipboard ownership transitions and conflict behavior with clipboard managers (notably `application/x-kde-onlyReplaceEmpty` scenario).
- **Risks:** Async timing sensitivity (`QSignalSpy::wait()` ordering); data-transfer fd path is not exercised (`requestData()` empty), so MIME negotiation is tested more than payload IO.
- **Study notes:** This file is key for understanding KWin’s policy around selection replacement races and server authority rules.

## `sources/desktop/kwin/autotests/wayland/server/test_display.cpp`
- **Purpose:** Tests core `KWin::Display` lifecycle, socket management, and client connection metadata.
- **Important symbols/configuration:** `testSocketName`, `testStartStop`, `testClientConnection`, `testConnectNoSocket`, `testAutoSocketName`; uses `wl_client_create`, `display.createClient`, and signal checks (`runningChanged`, `clientConnected`).
- **Dependencies:** KWin `Display`/`ClientConnection`, libwayland-server, Unix `socketpair`.
- **Integration role:** Base sanity checks for compositor runtime socket handling and client object wrapping.
- **Risks:** Environment-sensitive (`XDG_RUNTIME_DIR`), root execution guarded with `QEXPECT_FAIL`; relies on process identity metadata availability.
- **Study notes:** Good entry point for KWin’s client-wrapping model (`ClientConnection::get(wl_client*)`) and socket autogeneration behavior.

## `sources/desktop/kwin/autotests/wayland/server/test_inputmethod_interface.cpp`
- **Purpose:** End-to-end tests for input-method v1 and input-panel v1 interactions, including context events and keyboard grab.
- **Important symbols/configuration:** Client wrappers (`InputMethodV1`, `InputMethodV1Context`, `InputPanel`, `InputPanelSurface`), server interfaces (`InputMethodV1Interface`, `InputPanelV1Interface`), event tests (`commit_string`, `preedit`, `invoke_action`, `preferred_language`, `surrounding_text`, `reset`), table-driven hint/purpose mapping.
- **Dependencies:** KWin Wayland input method/output/seat/compositor APIs, KWayland client stack, generated protocol headers (`qwayland-input-method-unstable-v1`, `qwayland-server-text-input-unstable-v1`), fake output helper, Linux key codes.
- **Integration role:** Verifies protocol translation between compositor internals and IME client-facing events, plus keyboard-grab lifecycle.
- **Risks:** Contains explicit known failures (`SensitiveData`, `Pin`) and TODO coverage gap for detailed grab behavior; multi-threaded setup can be flaky under slow CI.
- **Study notes:** Most valuable file for semantic mapping between `TextInputContent*` enums and protocol wire values.

## `sources/desktop/kwin/autotests/wayland/server/test_keyboard_shortcuts_inhibitor_interface.cpp`
- **Purpose:** Tests keyboard-shortcuts-inhibit protocol object creation, activation state updates, and duplicate-inhibitor error handling.
- **Important symbols/configuration:** Client wrappers (`KeyboardShortcutsInhibitManager`, `KeyboardShortcutsInhibitor`), server manager `KeyboardShortcutsInhibitManagerV1Interface`, `findInhibitor(surface, seat)` usage.
- **Dependencies:** KWin compositor/seat/display + inhibit interface, KWayland client registry/compositor/seat/surface, generated unstable protocol header.
- **Integration role:** Validates compositor-side ownership and activation plumbing for shortcut suppression requests.
- **Risks:** Error-path assertion only checks generic `errorOccurred`; protocol error code/detail is not asserted.
- **Study notes:** Useful for understanding per-(surface, seat) uniqueness constraints and active/inactive signaling contract.

## `sources/desktop/kwin/autotests/wayland/server/test_layershellv1_interface.cpp`
- **Purpose:** Tests layer-shell v1 state ingestion and server representation (size, anchors, margins, layer, exclusive zone/edge, popup parenting).
- **Important symbols/configuration:** Client wrappers for `zwlr_layer_shell_v1`, `zwlr_layer_surface_v1`, `xdg_wm_base` family; data-driven tests for anchors/layers/exclusive edges; popup linkage via `get_popup`.
- **Dependencies:** KWin `LayerShellV1Interface`, `XdgShellInterface`, compositor/surface APIs, generated `qwayland-wlr-layer-shell-unstable-v1` and `qwayland-xdg-shell`.
- **Integration role:** Confirms that protocol state committed by clients becomes correct compositor-side `LayerSurfaceV1Interface` properties and xdg popup parenting.
- **Risks:** Mostly happy-path; invalid combinations and protocol error behaviors are not covered.
- **Study notes:** Strong reference for anchor bitmask interpretation and exclusive-edge derivation logic expectations.

## `sources/desktop/kwin/autotests/wayland/server/test_no_xdg_runtime_dir.cpp`
- **Purpose:** Ensures missing `XDG_RUNTIME_DIR` fails gracefully without crash.
- **Important symbols/configuration:** `qunsetenv("XDG_RUNTIME_DIR")`, `Display::addSocketName()` expected false, `display.start()`, `display.dispatchEvents()`.
- **Dependencies:** KWin `Display`, Qt test framework.
- **Integration role:** Defensive-runtime regression test for misconfigured environment.
- **Risks:** Minimal assertions beyond no-crash behavior; does not validate emitted error diagnostics.
- **Study notes:** Tiny but important guardrail around startup robustness.

## `sources/desktop/kwin/autotests/wayland/server/test_screencast.cpp`
- **Purpose:** Tests screencast v1 stream request/creation and finish signaling.
- **Important symbols/configuration:** Client wrappers (`ScreencastV1`, `ScreencastStreamV1`), server `ScreencastV1Interface` callback `windowScreencastRequested`, stream creation acknowledgement via `sendCreated(123)`.
- **Dependencies:** KWin screencast/compositor/display APIs, KWayland client connection/registry, generated Plasma screencast protocol header.
- **Integration role:** Validates initial control-plane handshake from client request to server stream object and stream closure propagation.
- **Risks:** Hardcoded node id and single scenario; no error/cancellation variants.
- **Study notes:** Good minimal example of custom KDE protocol roundtrip testing pattern.

## `sources/desktop/kwin/autotests/wayland/server/test_seat.cpp`
- **Purpose:** Unit-level tests for `SeatInterface` capabilities, pointer state tracking, keyboard repeat settings, and multi-seat registration.
- **Important symbols/configuration:** `setHasKeyboard/Pointer/Touch`, pointer button serial tracking via `notifyPointerButton` + `notifyPointerFrame`, pointer motion state, `keyboard()->setRepeatInfo`, `display.seats()` lifetime updates.
- **Dependencies:** KWin `Display`, `SeatInterface`, `KeyboardInterface`, `PointerInterface`.
- **Integration role:** Core behavioral contract tests for input seat bookkeeping independent of full client protocol flow.
- **Risks:** Server-only tests; does not validate client-visible wire events.
- **Study notes:** Useful for understanding internal seat state machine and serial semantics before protocol-layer analysis.

## `sources/desktop/kwin/autotests/wayland/server/test_tablet_interface.cpp`
- **Purpose:** Tests tablet-v2 device/tool/pad announcement and interaction events across one seat and multiple client tablet-seat objects.
- **Important symbols/configuration:** Rich test doubles (`DummyInputDevice`, `DummyInputDeviceTabletTool`, `TabletSeat`, `Tool`, `TabletPad`), tests for add tablet/tool/pad, pad button routing, proximity/motion/frame across surface changes.
- **Dependencies:** KWin tablet/seat/compositor/input-device internals, KWayland client stack, generated `qwayland-tablet-v2`.
- **Integration role:** Verifies translation from KWin input-device abstractions to Wayland tablet protocol objects and per-surface event delivery.
- **Risks:** Uses global static serial (`s_serial`) and timing-based waits; may be sensitive to test ordering/concurrency.
- **Study notes:** Best file for mapping KWin’s internal `InputDevice*` hierarchy to tablet protocol objects.

## `sources/desktop/kwin/autotests/wayland/server/test_textinputv1_interface.cpp`
- **Purpose:** Tests text-input v1 enable/disable flow, IME event forwarding, and content purpose/hint mapping.
- **Important symbols/configuration:** Client wrapper `TextInputV1` signalizing protocol callbacks; server `TextInputV1Interface`; data-driven mapping tables for `content_purpose` and `content_hint`.
- **Dependencies:** KWin text-input v1/seat/compositor/surface APIs, KWayland client registry/compositor/seat/surface, generated `qwayland-text-input-unstable-v1`.
- **Integration role:** Regression tests for legacy text-input protocol behavior and server interpretation of client content-type metadata.
- **Risks:** Some sequencing comments indicate ordering quirks (“FIXME triggers BEFORE ... returns”); repeated activate/set patterns rely on async stability.
- **Study notes:** Useful baseline when comparing v1 behavior to v3 commit-gated semantics.

## `sources/desktop/kwin/autotests/wayland/server/test_textinputv3_interface.cpp`
- **Purpose:** Comprehensive text-input v3 tests for commit-gated state application, done-serial semantics, content mappings, and multi-textinput/multi-client interactions.
- **Important symbols/configuration:** Client wrapper `TextInputV3` buffers state until `done`; test matrix over manager versions (`v1`, `v2` binding); `TextInputV3TestClient` helper for overlapped multi-connection scenario.
- **Dependencies:** KWin text-input v3 and compositor stack, KWayland client components, generated `qwayland-text-input-unstable-v3`.
- **Integration role:** Validates modern text-input protocol invariants: explicit `commit()` gating, per-resource serial tracking, and focus-dependent enable state.
- **Risks:** High async complexity (threads, multiple sockets, overlapped commits) raises flake potential; behavior differs by manager version (v2-only panel show/hide path).
- **Study notes:** Most important source for understanding KWin’s v3 transactional model and serial accounting per text-input resource.

## `sources/desktop/kwin/autotests/wayland/server/test_viewporter_interface.cpp`
- **Purpose:** Tests `wp_viewporter` crop/scale semantics reflected in server `SurfaceInterface` size and source box.
- **Important symbols/configuration:** Client wrappers (`Viewporter`, `Viewport`), `GpuManager::s_self` initialization, SHM buffer-backed surface mapping, source/destination updates and viewport destroy reset behavior.
- **Dependencies:** KWin compositor/surface/viewporter + `GpuManager`, KWayland client compositor/shm/surface/registry, generated `qwayland-viewporter`.
- **Integration role:** Ensures compositor applies viewport transforms correctly and restores default mapping after viewport object destruction.
- **Risks:** Depends on SHM and GPU manager global setup; teardown must reset singleton to avoid cross-test contamination.
- **Study notes:** Clear reference for expected conversion from buffer-space crop (`bufferSourceBox`) to logical surface size under scale + viewport rules.

