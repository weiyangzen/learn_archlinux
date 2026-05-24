# Research: sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbconnection_screens.cpp

Source group: `group-014636-bd5c64034a61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/xcb/CMakeLists.txt`
- **Purpose:** Defines the XCB platform plugin build graph: internal module `XcbQpaPrivate` plus plugin `QXcbIntegrationPlugin` (`qxcb`).
- **Important symbols/config:** `qt_internal_add_module(XcbQpaPrivate)`, `qt_internal_add_plugin(QXcbIntegrationPlugin)`, `QT_BUILD_XCB_PLUGIN`, `QT_NO_FOREACH`, `NO_UNITY_BUILD` (explicitly avoids X11 macro clashes), feature-gated source inclusion (`QT_FEATURE_*`), GCC/Clang compile workarounds.
- **Dependencies:** Strong linkage to XCB components (`XCB::XCB`, `XCB::SHM`, `XCB::XKB`, `XCB::RANDR`, etc.), XKB libs, Qt private GUI/Core APIs, optional GLib/Xlib/SM/ICE/Vulkan/`dlopen`.
- **Integration role:** Central assembly point for the whole XCB QPA backend; controls optional behavior by Qt feature flags and system-vs-bundled XInput path.
- **Risks:** Build-time feature mismatch can silently change runtime capabilities; bundled `xinput.c` fallback introduces divergence from system lib behavior; `NO_UNITY_BUILD` indicates fragile macro namespace interactions.
- **Study notes:** Track which features are enabled in your target build; this file is the fastest map from runtime behavior back to compile-time switches.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/xcb/README`
- **Purpose:** States minimum required `libxcb` version.
- **Important symbols/config:** `libxcb >= 1.9.1`.
- **Dependencies:** Establishes baseline ABI/API assumptions for plugin code.
- **Integration role:** Minimal but authoritative compatibility guard.
- **Risks:** Version floor may be outdated relative to newer optional paths used elsewhere (e.g., SHM FD behavior is gated dynamically).
- **Study notes:** Keep this in sync with real feature usage and CI/runtime expectations.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/xcb/qt_xlib_wrapper.c`
- **Purpose:** C shim wrapping `XFlush` for C++ side without pulling Xlib headers deeply into C++ translation units.
- **Important symbols/config:** `qt_XFlush(Display *dpy)`.
- **Dependencies:** `<X11/Xlib.h>`.
- **Integration role:** Used from XCB connection processing when `QT_CONFIG(xcb_xlib)` is enabled.
- **Risks:** Tiny surface, but ties to Xlib presence/ABI.
- **Study notes:** This is a deliberate interop seam to keep mixed Xlib/XCB usage controlled.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/xcb/qt_xlib_wrapper.h`
- **Purpose:** C-compatible declaration for the Xlib flush wrapper.
- **Important symbols/config:** Forward-declared `Display` (`struct _XDisplay`), `extern "C"` guard, `qt_XFlush`.
- **Dependencies:** No direct Xlib include here; header stays light.
- **Integration role:** Lets C++ code call flush without hard Xlib header coupling.
- **Risks:** Requires type compatibility with real Xlib `Display`.
- **Study notes:** Pattern is useful for containing third-party C headers in mixed-language codebases.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbatom.cpp`
- **Purpose:** Initializes and resolves a fixed atom table used across XCB backend subsystems.
- **Important symbols/config:** `xcb_atomnames` packed NUL-separated string table, `initializeAllAtoms`, `qatom`, `Q_ASSERT(i == QXcbAtom::NAtoms)`.
- **Dependencies:** XCB atom intern/reply APIs, `QXcbAtom::NAtoms` enum count from header.
- **Integration role:** Shared atom registry for clipboard, WM/EWMH, XDND, XInput labels, appmenu, settings, etc.
- **Risks:** **Order coupling hazard**: string table order must exactly match enum order; mismatch breaks atom lookups globally.
- **Study notes:** Any atom add/remove must be edited in lockstep with `qxcbatom.h`; this is high-impact core plumbing.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbatom.h`
- **Purpose:** Declares `QXcbAtom` enum and API for atom storage/lookup.
- **Important symbols/config:** Large `enum Atom` ending in `NAtoms`, `atom()` accessor, reverse lookup `qatom(xcb_atom_t)`.
- **Dependencies:** `<xcb/xcb.h>`.
- **Integration role:** Type-safe canonical atom identifiers used everywhere in XCB plugin.
- **Risks:** Enum growth/ordering errors propagate to runtime protocol failures; reverse lookup is linear (`std::find`) in implementation.
- **Study notes:** Treat enum ordering as protocol contract with `qxcbatom.cpp` data table.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbbackingstore.cpp`
- **Purpose:** Implements software backing store, shared-memory transport, scrolling optimization, and system-tray-specific compositing behavior.
- **Important symbols/config:** `QXcbBackingStoreImage`, SHM creation paths (`xcb_shm_create_segment` FD vs System V `shmget/shmat`), `flushPixmap` chunking by max request bytes, `m_dirtyShm/m_pendingFlush/m_scrolledRegion`, `QXcbSystemTrayBackingStore` XRender fallback logic.
- **Dependencies:** XCB core + `shm`, `image`, `render`, `renderutil`; Unix IPC/mmap APIs; Qt painting and QPA APIs; high-DPI utilities.
- **Integration role:** Core CPU-rendered path for QWidget/QBackingStore rendering into X11 windows/pixmaps; bridges client memory and server-side drawables.
- **Risks:** Complex lifetime/resource management (SHM detach/unmap, GC/pixmap cleanup), race-sensitive SHM dirty region synchronization, large-request fragmentation edge cases, format/endianness/alpha handling pitfalls.
- **Study notes:** Key performance-critical path; understand SHM-enabled vs non-SHM flow and tray mode’s 3 rendering strategies before modifications.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbbackingstore.h`
- **Purpose:** Declares backing store classes and override points.
- **Important symbols/config:** `QXcbBackingStore` overrides (`flush`, `rhiFlush`, `resize`, `scroll`, paint hooks), static SHM helper, `QXcbSystemTrayBackingStore` specialized rendering members.
- **Dependencies:** QPA backing store API, XCB types, `qxcbobject`.
- **Integration role:** Public internal interface boundary used by other XCB components (windows/tray).
- **Risks:** Virtual behavior split (`render`, `recreateImage`) means subtle regressions if subclass invariants change.
- **Study notes:** Header clearly marks extension points and state carriers (`m_image`, paint region stack).

## FILE: `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbclipboard.cpp`
- **Purpose:** Implements X11 clipboard/primary selection ownership, data conversion, request/notify handling, and INCR transfer protocol.
- **Important symbols/config:** `QXcbClipboardMime`, `QXcbClipboardTransaction` (incremental send with timeout), `clipboard_timeout=5000`, `waitForClipboardEvent`, `sendSelection/sendTargetsSelection`, manager handoff on shutdown via `SAVE_TARGETS`.
- **Dependencies:** XCB selection/property APIs, XFixes selection notifications, Qt MIME conversion helpers (`QXcbMime`, `QInternalMimeData`), event queue integration.
- **Integration role:** Central clipboard backend for Qt on X11, wired into connection event dispatch and selection ownership window machinery.
- **Risks:** Timeout-sensitive asynchronous protocol, requestor window lifecycle edge cases, large-data INCR correctness, potential stalls if external clients misbehave, ownership races around timestamps.
- **Study notes:** ICCCM/X11 selection semantics dominate logic; trace paths for `SelectionRequest`, `SelectionNotify`, `PropertyNotify` together, not in isolation.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbclipboard.h`
- **Purpose:** Declares clipboard backend classes and transaction mechanism.
- **Important symbols/config:** `QXcbClipboardTransaction`, `QXcbClipboard` APIs for mode ownership, event handlers, property reads, incremental reads, selection retrieval.
- **Dependencies:** QPA clipboard API, XCB/XFixes, Qt timers/maps/object model.
- **Integration role:** Interface consumed by `QXcbConnection` event loop and clipboard clients.
- **Risks:** Raw pointers for client mime data and transaction map require disciplined ownership (implemented in `.cpp`).
- **Study notes:** Header maps protocol responsibilities cleanly; use it to orient before stepping through event code.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbconnection.cpp`
- **Purpose:** Implements high-level XCB connection runtime: event dispatch, input state, clipboard/drag routing, screen/property reactions, GL integration selection, and lifecycle management.
- **Important symbols/config:** Logging categories, `handleXcbEvent`, `processXcbEvents`, event compression (`AA_CompressHighFrequencyEvents`), timestamp retrieval via dummy property, `qtSelectionOwner`, `clientLeader`, optional `qt_XFlush`.
- **Dependencies:** Nearly all XCB plugin subsystems (keyboard/window/clipboard/drag/screen/system tray/GL/event queue), XInput2/XFixes/XRandR/XKB protocol types.
- **Integration role:** Main orchestrator connecting raw X events to Qt window-system interface and subsystem handlers.
- **Risks:** Large switch-based dispatcher is regression-prone; subtle ordering/timestamp/state updates affect input correctness; mixed core vs XI2 event preference paths can drift.
- **Study notes:** Start with `processXcbEvents -> handleXcbEvent`; then follow per-event branches and post-switch extension handlers.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbconnection.h`
- **Purpose:** Declares connection API, event listener interface, input/screen/device state, and extension interaction points.
- **Important symbols/config:** `QXcbWindowEventListener` callbacks, `QXcbConnection` public protocol helpers (`atom`, timestamps, selection owner, XI2 APIs, GL integration), `q_padded_xcb_event` safety helper.
- **Dependencies:** XCB core + RandR, Qt GUI/private APIs, event queue/basic connection base.
- **Integration role:** Contract surface between low-level connection handling and all higher-level XCB platform components.
- **Risks:** Broad mutable state in one class increases coupling; many friend/peer relationships imply high change blast radius.
- **Study notes:** Use this as subsystem map; member grouping reveals concerns: screens, input devices, clipboard/drag, GL, window mapping.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbconnection_basic.cpp`
- **Purpose:** Sets up base XCB/Xlib connection and probes extensions/capabilities.
- **Important symbols/config:** ctor extension prefetch/init sequence, `initializeShm/XRender/XFixes/XRandR/XInput2/XShape/XKB/XSync`, `maxRequestDataBytes`, atom helper methods, XI event type helpers.
- **Dependencies:** XCB extension APIs; optional Xlib/Xlib-xcb interop (`XOpenDisplay`, queue ownership, X error handlers); backingstore SHM self-test call.
- **Integration role:** Capability foundation for `QXcbConnection`; exposes feature flags used throughout runtime paths.
- **Risks:** Environment-variable feature disables (`QT_XCB_NO_*`) can mask capability issues; SHM probe can disable optimization globally; Xlib interop error handling is critical.
- **Study notes:** This file determines what code paths are even reachable later; inspect it first when behavior differs across environments.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbconnection_basic.h`
- **Purpose:** Declares base connection abstraction, feature probes, atom API, and XCB reply helper macros.
- **Important symbols/config:** `has*()` capability methods, XI/XRandR version checks, `Q_XCB_REPLY` / `Q_XCB_REPLY_UNCHECKED` RAII wrappers, stored extension event/opcode fields.
- **Dependencies:** `QXcbAtom`, Qt core/object/logging, XCB.
- **Integration role:** Shared low-level utility layer inherited by full connection class.
- **Risks:** Macro-based reply wrappers are convenient but hide unchecked-request error semantics; typo-prone flag names (e.g., `m_hasXhape`) are historical and can mislead.
- **Study notes:** Learn these helpers to read the rest of the code efficiently; many files rely on this reply idiom.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbconnection_screens.cpp`
- **Purpose:** Manages screen/monitor discovery and hotplug updates via RandR (1.2 and 1.5 monitor model), plus fake-screen fallback.
- **Important symbols/config:** `initializeScreens*` variants, `updateScreens`, `createScreen/destroyScreen/updateScreen`, primary-screen reshuffling, XFixes subscription after init.
- **Dependencies:** RandR APIs (`get_screen_resources*`, `get_output_info`, `get_monitors`), `QXcbScreen`, `QXcbVirtualDesktop`, `QWindowSystemInterface`.
- **Integration role:** Converts X11/RandR topology into Qt `QScreen` objects and keeps them synchronized at runtime.
- **Risks:** Hotplug/mode-switch transitions are stateful and branchy; fake-screen transformation logic can hide transient hardware states; primary-screen ordering impacts app behavior.
- **Study notes:** Distinguish “xcb screen” (virtual desktop/root) vs Qt screen (output/monitor). RandR version determines entirely different initialization path.

