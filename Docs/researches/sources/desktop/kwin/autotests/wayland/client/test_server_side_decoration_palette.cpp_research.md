# Research: sources/desktop/kwin/autotests/wayland/client/test_server_side_decoration_palette.cpp

Source group: `group-010913-ea994bf6916b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/autotests/wayland/client/CMakeLists.txt`
- Purpose: Defines Wayland client-side autotest executables and registers them with CTest (`add_test`, `ecm_mark_as_test`).
- Important symbols/config: Per-test `*_SRCS`, `add_executable`, `target_link_libraries`; protocol codegen via `qt6_generate_wayland_protocol_client_sources` for pointer gestures and server-decoration-palette XML.
- Dependencies: `Qt::Test`, `Qt::Gui`, `Plasma::KWaylandClient`, `kwin`, plus selective `Wayland::Client` / `Wayland::Server`.
- Integration role: Build-time wiring for protocol/feature coverage across compositor, shell, seat, output, text-input, virtual desktop, etc.
- Risks: Link dependency drift between tests; protocol XML path variables (`WaylandProtocols_DATADIR`, `PLASMA_WAYLAND_PROTOCOLS_DIR`) can break portability.
- Study notes: This file is the index of test surface area; fastest way to map test names to source files and protocol requirements.

## `sources/desktop/kwin/autotests/wayland/client/test_error.cpp`
- Purpose: Verifies protocol error handling when creating multiple plasma shell surfaces for one `wl_surface`.
- Important symbols/config: `ErrorTest`, `testMultiplePlasmaShellSurfacesForSurface`, `ConnectionThread::errorOccurred`, `errorCode()==EPROTO`.
- Dependencies: KWin server `Display/CompositorInterface/PlasmaShellInterface`; KWayland client `Compositor/PlasmaShell/Registry`; low-level `wl_compositor_create_surface`.
- Integration role: Guards compositor-side protocol validation and client error propagation path.
- Risks: Relies on async error delivery timing (`QSignalSpy.wait()`), potential flake under slow CI.
- Study notes: Uses raw Wayland surface creation to bypass client-side guard rails and force invalid protocol sequence.

## `sources/desktop/kwin/autotests/wayland/client/test_plasma_activities.cpp`
- Purpose: Tests activity enter/leave request flow between `PlasmaWindow` client and server `PlasmaWindowInterface`.
- Important symbols/config: `requestEnterActivity`, `requestLeaveActivity`, server signals `enterPlasmaActivityRequested` / `leavePlasmaActivityRequested`, client signals `plasmaActivityEntered` / `plasmaActivityLeft`.
- Dependencies: KWin `PlasmaWindowManagementInterface`; KWayland client window management objects.
- Integration role: Validates round-trip semantics for Plasma activities metadata on windows.
- Risks: Test assumes deterministic signal order and immediate server “approval” actions.
- Study notes: Good reference for request-vs-authoritative-state pattern in KWin protocols.

## `sources/desktop/kwin/autotests/wayland/client/test_plasma_virtual_desktop.cpp`
- Purpose: Comprehensive protocol tests for virtual desktop management and per-window desktop membership.
- Important symbols/config: `PlasmaVirtualDesktopManagementInterface`, `createDesktop/removeDesktop/scheduleDone`, `requestCreateVirtualDesktop`, `requestRemoveVirtualDesktop`, `setOnAllDesktops`.
- Dependencies: KWin virtual desktop + window management server interfaces; KWayland client management/window objects.
- Integration role: Ensures desktop list ordering, active state, output mapping, create/remove requests, and window membership transitions stay consistent client/server.
- Risks: Large stateful suite with test-to-test coupling (`testCreate()` reused in other tests) increases brittleness.
- Study notes: Covers both manager lifecycle semantics (`done`, ordering) and policy semantics (invalid desktop IDs ignored, removal triggers leave events).

## `sources/desktop/kwin/autotests/wayland/client/test_plasmashell.cpp`
- Purpose: Validates PlasmaShell surface properties and behavior propagation.
- Important symbols/config: Role mapping (`testRole_data`), position updates on `commit`, skip taskbar/switcher flags, panel behavior modes, autohide request/response, `panelTakesFocus`, disconnect cleanup.
- Dependencies: KWin `PlasmaShellInterface/PlasmaShellSurfaceInterface`; KWayland client `PlasmaShellSurface`.
- Integration role: Core contract tests for shell metadata that influence compositor policy/UI behavior.
- Risks: Several timing-sensitive waits; contains `QEXPECT_FAIL` on duplicate-state emissions indicating known behavior mismatch/legacy expectation.
- Study notes: `testWhileDestroying` stress-loops for ID reuse race class; useful for lifecycle edge cases.

## `sources/desktop/kwin/autotests/wayland/client/test_server_side_decoration_palette.cpp`
- Purpose: Tests KDE server-decoration-palette extension binding and palette string updates.
- Important symbols/config: Local QtWayland wrappers (`ServerSideDecorationPaletteManager`, `ServerSideDecorationPalette`), `paletteCreated`, `paletteChanged`, manager lookup `paletteForSurface`.
- Dependencies: Generated protocol header `qwayland-server-decoration-palette.h`; KWin `ServerSideDecorationPaletteManagerInterface`.
- Integration role: Confirms non-core KDE protocol plumbing from registry announce to object lifecycle.
- Risks: Manual interface discovery lambda; breakage likely if interface name/version contract changes.
- Study notes: Demonstrates mixed use of KWayland abstractions with raw QtWayland protocol classes.

## `sources/desktop/kwin/autotests/wayland/client/test_shadow.cpp`
- Purpose: Verifies shadow object attachment/removal and per-edge buffer payload transfer.
- Important symbols/config: `ShadowManagerInterface`, `Shadow::attachTopLeft/...`, `setOffsets`, `bufferToImage(GraphicsBufferView)`.
- Dependencies: KWin GPU/buffer stack (`GpuManager`, `GraphicsBufferView`), server `ShadowInterface`, client `ShmPool`.
- Integration role: Ensures decoration shadow data committed by clients is represented accurately on server surfaces.
- Risks: GPU/buffer dependencies can be environment-sensitive; image equality assumes stable pixel formats.
- Study notes: Explicitly tests deferred application semantics (shadow changes only take effect after surface commit).

## `sources/desktop/kwin/autotests/wayland/client/test_text_input_v2.cpp`
- Purpose: Large behavioral suite for unstable text-input-v2 protocol (focus, panel, content type, language, key/preedit/commit flows).
- Important symbols/config: `TextInputManagerV2Interface`, `SeatInterface::focusedTextInputSurfaceChanged`, `TextInputV2Interface` state/events, data-driven tests for hints/purpose/direction.
- Dependencies: KWin seat/compositor/textinput v2 server interfaces; KWayland client `TextInput`, `Seat`, `Keyboard`.
- Integration role: Validates IME-facing contract between application text input objects and compositor input method state machine.
- Risks: Heavy async orchestration with flush/dispatch/wait; potential CI flakes if event ordering/timing shifts.
- Study notes: Good protocol map for what is client-authored (`setSurroundingText`, hints) vs server-authored (`language`, preedit, commit events).

## `sources/desktop/kwin/autotests/wayland/client/test_wayland_appmenu.cpp`
- Purpose: Tests appmenu object creation per surface and DBus address propagation.
- Important symbols/config: `AppMenuManagerInterface::appMenuCreated`, `AppMenuInterface::InterfaceAddress`, `setAddress(service,path)`.
- Dependencies: KWin appmenu server interfaces; KWayland client appmenu manager/object.
- Integration role: Ensures appmenu metadata bridge used by shell integrations is consistent.
- Risks: Minimal coverage (single happy path) may miss invalid/duplicate update behavior.
- Study notes: Includes metatype registration for structured signal payload assertions.

## `sources/desktop/kwin/autotests/wayland/client/test_wayland_filter.cpp`
- Purpose: Tests interface filtering in `FilteredDisplay` by client identity.
- Important symbols/config: Custom `TestDisplay::allowInterface`, whitelist `m_allowedClients`, asserts that `slideAnnounced` appears only when allowed.
- Dependencies: KWin `FilteredDisplay`, `ClientConnection`; low-level Wayland server client iteration (`wl_client_for_each`).
- Integration role: Security/policy regression test ensuring selective protocol exposure works.
- Risks: Uses non-realistic whitelist model and low-level client list timing; could be fragile if connection lifecycle changes.
- Study notes: Demonstrates per-interface gating without blocking baseline compositor availability.

## `sources/desktop/kwin/autotests/wayland/client/test_wayland_output.cpp`
- Purpose: Tests output announcement and dynamic property synchronization.
- Important symbols/config: `FakeBackendOutput`, `LogicalOutput::copyInfoFrom`, client `Output` signals (`changed`, `modeAdded`), data-driven subpixel/transform mapping.
- Dependencies: KWin output server objects + test fake backend output; KWayland client output/registry.
- Integration role: Validates conversion/mapping from backend output model to Wayland client-visible output semantics.
- Risks: Relies on `wl_display_flush` and waits for updates; race-prone if update dispatch timing changes.
- Study notes: Useful reference for enum mapping assertions (`BackendOutput::SubPixel` and `OutputTransform::Kind` to client enums).

## `sources/desktop/kwin/autotests/wayland/client/test_wayland_seat.cpp`
- Purpose: Exhaustive seat protocol coverage: capabilities, pointer/relative pointer, gestures (swipe/pinch/hold), keyboard, selection/data device, touch, keymap, cursor.
- Important symbols/config: `WaylandSyncPoint` helper (`wl_display_sync`), protocol-generated pointer gestures v1 client class usage, extensive signal/serial/timestamp assertions.
- Dependencies: Broad KWin stack (`SeatInterface`, `PointerGesturesV1Interface`, `RelativePointerManagerV1Interface`, data device, keyboard, touch, subcompositor); KWayland client counterparts; Linux input key codes.
- Integration role: Central integration regression suite for input subsystem correctness and protocol compliance.
- Risks: Very high complexity and async density; state leaks across subtests or ordering assumptions can cause nondeterministic failures.
- Study notes: Best starting point for understanding end-to-end seat semantics, especially serial management and frame-based event batching.

## `sources/desktop/kwin/autotests/wayland/client/test_wayland_slide.cpp`
- Purpose: Tests slide-on-show-hide metadata creation, commit, and lifecycle cleanup.
- Important symbols/config: `SlideManagerInterface`, client `Slide::setLocation/setOffset/commit`, server `SurfaceInterface::slideOnShowHideChanged`.
- Dependencies: KWin slide/compositor interfaces; KWayland client slide/compositor.
- Integration role: Verifies compositor receives and destroys per-surface slide behavior objects correctly.
- Risks: Narrow scope; does not cover invalid values or multiple updates before commit.
- Study notes: Mirrors shadow/appmenu test structure and highlights the “attach metadata then surface commit applies it” pattern.

