# Research: sources/desktop/qtbase/tests/auto/wayland/shared/fullscreenshellv1.cpp

Source group: `group-016690-cd38175ea3f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/wayland/shared/CMakeLists.txt`
- **Purpose:** Builds `SharedClientTest` object library used by Wayland auto-tests.
- **Important symbols/config:** `qt_manual_moc(...)`, `add_library(... OBJECT ...)`, `qt6_generate_wayland_protocol_server_sources(...)`, conditional `QT_FEATURE_opengl`.
- **Dependencies:** `Qt::Gui`, optional `Qt::OpenGL`, `Qt::WaylandClientPrivate`, `Wayland::Server`, `Threads::Threads`.
- **Integration role:** Central build glue for all mock compositor protocol helpers and generated server protocol stubs.
- **Risks:** Protocol XML list is long/manual; drift between XML set and source classes can break tests subtly.
- **Study notes:** Include dirs expose both source+binary dirs, so generated protocol headers are part of API surface.

## `sources/desktop/qtbase/tests/auto/wayland/shared/corecompositor.cpp`
- **Purpose:** Runtime core for mock Wayland compositor display/event loop and global lifecycle.
- **Important symbols/config:** `CoreCompositor`, background `m_dispatchThread`, `dispatch()`, `isClean()/dirtyMessage()`, lock-check warnings.
- **Dependencies:** `wayland-server-core`, Qt env helpers (`qputenv`), threading (`std::thread`, `QMutex`).
- **Integration role:** Owns `wl_display`, exposes serial/time/client utilities used by all protocol globals.
- **Risks:** Polling dispatch thread (`sleep_for(20ms)`) can hide races/timing flakiness; shared mutable state relies on caller locking discipline.
- **Study notes:** Socket setup supports auto name or provided fd, enabling isolated test transport control.

## `sources/desktop/qtbase/tests/auto/wayland/shared/corecompositor.h`
- **Purpose:** Declares compositor core, global base type, lock helper, and utility templates.
- **Important symbols/config:** `Global`, `CoreCompositor::Lock`, `exec/call`, typed `add/get/getAll/removeAll`, `toByteArray`, `fromResource`.
- **Dependencies:** QtTest/QtCore, `wayland-server-core`, C++ threading.
- **Integration role:** Core API used by all mock protocol modules to register/query globals and safely run compositor-thread actions.
- **Risks:** “Unsafe section” methods are callable without compile-time enforcement; misuse causes racy behavior.
- **Study notes:** `fromResource<T>` assumes `T::Resource::fromResource` pattern from generated QtWayland server bindings.

## `sources/desktop/qtbase/tests/auto/wayland/shared/coreprotocol.cpp`
- **Purpose:** Implements major Wayland core protocol mocks (surface/compositor/output/seat/input/shm/wl_shell/subcompositor).
- **Important symbols/config:** `Surface` commit path (legacy vs modern), `WlCompositor::isClean`, `Seat::setCapabilities`, pointer/touch/keyboard send helpers, `WlShellSurface`.
- **Dependencies:** Generated `QtWaylandServer::*` classes, Wayland shm/callback APIs, Qt image/types/signals.
- **Integration role:** Main behavior model for client interaction in tests (buffer lifecycle, roles, enter/leave, input events).
- **Risks:** Multiple TODOs around version checks and memory ownership; legacy path and modern path diverge significantly.
- **Study notes:** Many protocol correctness checks are via `QVERIFY/QCOMPARE`, making this both mock and assertion layer.

## `sources/desktop/qtbase/tests/auto/wayland/shared/coreprotocol.h`
- **Purpose:** Declares core protocol object model and wrappers around generated Wayland server interfaces.
- **Important symbols/config:** `Surface` double-buffer state structs, role classes (`SurfaceRole`, `CursorRole`, xdg/wl roles), `Seat/Pointer/Touch/Keyboard`, `Shm/ShmPool/ShmBuffer`, `OutputData`.
- **Dependencies:** `corecompositor.h`, generated `qwayland-server-wayland.h`, Qt containers/signals.
- **Integration role:** Shared type contract for all tests and protocol-specific modules.
- **Risks:** Some objects are intentionally not freed immediately (e.g., `Buffer`), so leak-like behavior may be acceptable but hard to reason about.
- **Study notes:** Deleted base send methods force use of state-tracking wrappers, preventing accidental protocol misuse in tests.

## `sources/desktop/qtbase/tests/auto/wayland/shared/datadevice.cpp`
- **Purpose:** Implements data device manager/device/offer (selection and drag/drop signaling).
- **Important symbols/config:** `DataDeviceManager::isClean`, `deviceFor(seat)`, `sendDataOffer/sendSelection`, `data_offer_receive`.
- **Dependencies:** `datadevice.h`, `Seat/Surface` via `fromResource`.
- **Integration role:** Enables clipboard/selection and drag start behavior in tests.
- **Risks:** `sendMotion` uses `nextSerial()` as time source (not compositor time); could mask time-sensitive client behavior.
- **Study notes:** Cleanliness check specifically targets leaked selection offers (`data_offer.destroy` missing).

## `sources/desktop/qtbase/tests/auto/wayland/shared/datadevice.h`
- **Purpose:** Declares wl_data_device_manager/device/offer mock classes and API wrappers.
- **Important symbols/config:** `DataDeviceManager::m_dataDevices`, `DataDevice::m_sentSelectionOffers`, `data_device_release` removal semantics.
- **Dependencies:** `coreprotocol.h`, generated `wl_data_*` interfaces.
- **Integration role:** Bridge between seat-specific data device instances and per-client offers.
- **Risks:** Seat→device mapping lifetime is manual; stale mappings are possible if release/destruction ordering changes.
- **Study notes:** `DataOffer` constructor uses server-allocated id (`0`) path from generated base class pattern.

## `sources/desktop/qtbase/tests/auto/wayland/shared/fractionalscalev1.cpp`
- **Purpose:** Implements `wp_fractional_scale_manager_v1` and per-surface fractional scale objects.
- **Important symbols/config:** `wp_fractional_scale_manager_v1_get_fractional_scale`, destroyed-connection cleanup of `m_fractionalScales`.
- **Dependencies:** `fractionalscalev1.h`, `Surface` conversion via `fromResource`.
- **Integration role:** Provides fractional-scale protocol presence and object tracking for tests.
- **Risks:** No validation around duplicate requests per surface; test behavior depends on client correctness.
- **Study notes:** Direct connection on destroy keeps list cleanup synchronous.

## `sources/desktop/qtbase/tests/auto/wayland/shared/fractionalscalev1.h`
- **Purpose:** Declares fractional scale manager and per-surface object wrappers.
- **Important symbols/config:** `FractionalScaleManager::m_fractionalScales`, `FractionalScale::m_surface`.
- **Dependencies:** `coreprotocol.h`, generated `qwayland-server-fractional-scale-v1.h`.
- **Integration role:** Type/API surface used by compositor and tests to inspect created fractional-scale objects.
- **Risks:** `m_surface` raw pointer assumes surface lifetime correctness.
- **Study notes:** Minimal protocol surface; mostly lifecycle plumbing.

## `sources/desktop/qtbase/tests/auto/wayland/shared/fullscreenshellv1.cpp`
- **Purpose:** Implements minimal fullscreen-shell v1 present-surface handling.
- **Important symbols/config:** `zwp_fullscreen_shell_v1_present_surface` appends converted `Surface*`.
- **Dependencies:** `fullscreenshellv1.h`, `fromResource<Surface>`.
- **Integration role:** Lets tests verify fullscreen-shell clients submit surfaces.
- **Risks:** Ignores method/output args entirely; not a full behavioral mock.
- **Study notes:** `init(display, 1)` indicates manual-init pattern rather than ctor base init.

## `sources/desktop/qtbase/tests/auto/wayland/shared/fullscreenshellv1.h`
- **Purpose:** Declares fullscreen-shell v1 global wrapper.
- **Important symbols/config:** stored `m_surfaces`, accessor `surfaces()`.
- **Dependencies:** `coreprotocol.h`, generated fullscreen-shell protocol header.
- **Integration role:** Test-visible registry of surfaces presented through fullscreen-shell.
- **Risks:** No cleanup strategy for dead surfaces in list shown here.
- **Study notes:** Interface is intentionally narrow for assertion use.

## `sources/desktop/qtbase/tests/auto/wayland/shared/mockcompositor.cpp`
- **Purpose:** Builds a “default” mock compositor composition and convenience behavior.
- **Important symbols/config:** `DefaultCompositor` global setup, `m_config` auto behaviors (`autoRelease`, `autoFrameCallback`, `autoEnter`, `autoConfigure`), `sendXdgShellPing`, `surface()/wlSurface()`.
- **Dependencies:** All shared protocol globals (`WlCompositor`, `Seat`, `XdgWmBase`, etc.).
- **Integration role:** Primary test harness object used by client tests instead of wiring globals manually.
- **Risks:** Auto behaviors may hide protocol ordering bugs unless disabled per test.
- **Study notes:** Legacy mode uses `wl_display_init_shm` instead of `Shm` global object.

## `sources/desktop/qtbase/tests/auto/wayland/shared/mockcompositor.h`
- **Purpose:** Declares high-level compositor harness, convenience accessors, test macros, and test main macro.
- **Important symbols/config:** `DefaultCompositor`, `WlShellCompositor`, `QCOMPOSITOR_*` assertion macros, `QCOMPOSITOR_TEST_MAIN`.
- **Dependencies:** Aggregates most shared headers; Qt GUI app/test runtime.
- **Integration role:** Standardized entrypoint and helper API for Wayland tests in this tree.
- **Risks:** Macros hide threading/locking detail; misuse can still race if non-`exec` paths are taken.
- **Study notes:** Main macro sets `XDG_RUNTIME_DIR`, `QT_QPA_PLATFORM=wayland`, and desktop env for deterministic test runtime.

## `sources/desktop/qtbase/tests/auto/wayland/shared/qttextinput.cpp`
- **Purpose:** Stub implementation of Qt-specific text-input-method manager global.
- **Important symbols/config:** `text_input_method_manager_v1_get_text_input_method` currently no-op.
- **Dependencies:** `qttextinput.h`.
- **Integration role:** Advertises protocol global for tests that only need binding presence.
- **Risks:** No created object/state means tests expecting behavior beyond bind will fail or require extension.
- **Study notes:** Useful as capability flag rather than functional IME mock.

## `sources/desktop/qtbase/tests/auto/wayland/shared/qttextinput.h`
- **Purpose:** Declares Qt text input method manager wrapper.
- **Important symbols/config:** subclass of `qt_text_input_method_manager_v1`.
- **Dependencies:** `coreprotocol.h`, generated Qt extension protocol header.
- **Integration role:** Header-level contract for optional Qt IM protocol in compositor setup.
- **Risks:** Includes `qplatformnativeinterface` but no visible usage here.
- **Study notes:** Minimal API; behavior intentionally deferred.

## `sources/desktop/qtbase/tests/auto/wayland/shared/textinput.cpp`
- **Purpose:** Implements unstable `zwp_text_input_manager_v2` minimal object creation.
- **Important symbols/config:** `zwp_text_input_manager_v2_get_text_input` calls `add(client,id,version)`.
- **Dependencies:** `textinput.h`.
- **Integration role:** Allows clients to obtain `zwp_text_input_v2` resources for protocol-level tests.
- **Risks:** No additional behavior/state handling for text input events.
- **Study notes:** Similar to qttextinput, but does create per-client resource.

## `sources/desktop/qtbase/tests/auto/wayland/shared/textinput.h`
- **Purpose:** Declares text input manager v2 global wrapper.
- **Important symbols/config:** overridden `get_text_input` entrypoint only.
- **Dependencies:** `coreprotocol.h`, generated unstable-v2 text-input header.
- **Integration role:** Enables protocol availability in default mock composition when added.
- **Risks:** Limited implementation scope may underrepresent real compositor behavior.
- **Study notes:** Good extension point for richer IME tests.

## `sources/desktop/qtbase/tests/auto/wayland/shared/viewport.cpp`
- **Purpose:** Implements `wp_viewporter` and per-surface `wp_viewport` state handling.
- **Important symbols/config:** tracks `m_source` (`QRectF`) and `m_destination` (`QSize`), emits `sourceChanged/destinationChanged`.
- **Dependencies:** `viewport.h`, `fromResource<Surface>`, fixed-point conversion helpers.
- **Integration role:** Lets tests verify client-issued crop/scale viewport state.
- **Risks:** No protocol validity checks on dimensions/source rectangle semantics.
- **Study notes:** Manager keeps live list with direct-connection cleanup on object destruction.

## `sources/desktop/qtbase/tests/auto/wayland/shared/viewport.h`
- **Purpose:** Declares viewporter global and viewport object wrappers.
- **Important symbols/config:** `Viewporter::m_viewports`, `Viewport::m_source/m_destination/m_surface`.
- **Dependencies:** `coreprotocol.h`, generated viewporter header.
- **Integration role:** Shared inspection points for viewport protocol tests.
- **Risks:** Raw `Surface*` in viewport object depends on external lifetime discipline.
- **Study notes:** Signal emission makes async assertions straightforward.

## `sources/desktop/qtbase/tests/auto/wayland/shared/xdgdialog.cpp`
- **Purpose:** Implements xdg-dialog-v1 support (modal/unmodal flag per toplevel).
- **Important symbols/config:** `XdgDialog::modal`, `XdgWmDialog::m_dialogs`, destroy paths remove from list.
- **Dependencies:** `xdgdialog.h`, `xdgshell.h` (`XdgToplevel`).
- **Integration role:** Adds optional dialog modality protocol on top of xdg-shell test stack.
- **Risks:** No validation that passed toplevel is non-null or belongs to correct client.
- **Study notes:** State model is intentionally simple: only modal boolean tracked.

## `sources/desktop/qtbase/tests/auto/wayland/shared/xdgdialog.h`
- **Purpose:** Declares xdg dialog object and dialog manager global.
- **Important symbols/config:** `XdgDialog { toplevel, modal }`, `XdgWmDialog::m_dialogs`.
- **Dependencies:** `corecompositor.h`, generated xdg-dialog-v1 header.
- **Integration role:** Header contract for dialog protocol integration in default compositor.
- **Risks:** Global owns list but no explicit bulk cleanup shown in interface.
- **Study notes:** Not `QObject`-based for `XdgDialog`; relies on protocol resource lifecycle.

## `sources/desktop/qtbase/tests/auto/wayland/shared/xdgoutputv1.cpp`
- **Purpose:** Implements xdg-output per-output advertising and update sending.
- **Important symbols/config:** `XdgOutputV1::s_nextId`, `sendLogicalSize`, `addResource` with version-dependent done handling.
- **Dependencies:** `xdgoutputv1.h`, wl_output done forwarding for protocol v3+.
- **Integration role:** Bridges wl_output data to xdg-output clients in tests.
- **Risks:** Static id counter may leak cross-test identity assumptions if process-shared across suites.
- **Study notes:** Correctly handles deprecation of `zxdg_output_v1.done` in version 3.

## `sources/desktop/qtbase/tests/auto/wayland/shared/xdgoutputv1.h`
- **Purpose:** Declares xdg-output objects and manager mapping outputs to xdg-output wrappers.
- **Important symbols/config:** `m_xdgOutputs` cache, `getXdgOutput(output)`, default manager version 3.
- **Dependencies:** `coreprotocol.h`, generated xdg-output protocol header.
- **Integration role:** On manager request, creates/binds output-specific xdg-output state.
- **Risks:** TODO notes memory not freed for created `XdgOutputV1` objects.
- **Study notes:** Logical geometry defaults from output resolution/scale at construction time.

## `sources/desktop/qtbase/tests/auto/wayland/shared/xdgshell.cpp`
- **Purpose:** Implements xdg-shell core behavior (surface creation, configure/ack tracking, toplevel/popup/grab flow).
- **Important symbols/config:** `XdgWmBase`, `XdgSurface::m_pendingConfigureSerials`, `verifyConfigured()`, `XdgToplevel::sendCompleteConfigure`, `XdgPopup::xdg_popup_grab`.
- **Dependencies:** `xdgshell.h`, `Surface` signals, `CoreCompositor` serial/time helpers.
- **Integration role:** Primary modern shell protocol model for most Wayland client tests.
- **Risks:** Assertion-heavy behavior can terminate tests on protocol misuse; some paths (popup destroy) rely on external sequencing.
- **Study notes:** Mapping/unmapping is tied to committed buffer plus existing xdg role, matching practical compositor expectations.

## `sources/desktop/qtbase/tests/auto/wayland/shared/xdgshell.h`
- **Purpose:** Declares xdg-shell global/surface/toplevel/popup wrappers and state.
- **Important symbols/config:** `XdgWmBase::m_xdgSurfaces`, `m_topmostGrabbingPopup`, `XdgSurface` double-buffered window geometry + configure serial bookkeeping.
- **Dependencies:** `coreprotocol.h`, generated xdg-shell header.
- **Integration role:** Shared API for tests to inspect shell object graph and drive configure events.
- **Risks:** Popups/roles are enforced at runtime via asserts rather than compile-time constraints.
- **Study notes:** Deleting raw `send_*` overloads pushes callers toward state-aware helpers (`sendConfigure`, etc.).

