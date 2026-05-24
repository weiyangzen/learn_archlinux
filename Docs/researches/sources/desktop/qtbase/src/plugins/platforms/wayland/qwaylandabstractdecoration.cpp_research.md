# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandabstractdecoration.cpp

Source group: `group-014602-df336be3ba57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/CMakeLists.txt`
- **Purpose:** Declares and wires the Qt Wayland client platform module (`WaylandClient`) plus the `qwayland` QPA plugin.
- **Important symbols/config:** `qt_internal_add_module(WaylandClient)`, `qt_internal_add_plugin(QWaylandIntegrationPlugin)`, many `qt_internal_extend_target(... CONDITION QT_FEATURE_...)` feature gates, and `qt6_generate_wayland_protocol_client_sources(...)` for protocol codegen.
- **Dependencies:** Qt private modules (`CorePrivate`, `GuiPrivate`, `WaylandGlobalPrivate`), public `Wayland::Client` and optional `Wayland::Cursor`.
- **Integration role:** Build-time composition root for nearly all files in this folder; controls optional source inclusion and protocol XML ingestion.
- **Risks:** Feature-conditional source inclusion can create subtle ABI/behavior differences across builds; protocol list drift can break runtime interop.
- **Study notes:** Start here to map capabilities (`clipboard`, `draganddrop`, `vulkan`, `cursor`, `sessionmanager`) to concrete source files.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/configure.cmake`
- **Purpose:** Empty in provided snapshot.
- **Important symbols/config:** None.
- **Integration role:** Likely reserved for feature detection/configure-time options.
- **Risks:** Easy to assume configuration exists here when it is actually in higher-level Qt config files.
- **Study notes:** Treat as placeholder; rely on `CMakeLists.txt` + Qt feature system for current behavior.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/main.cpp`
- **Purpose:** Defines the platform integration plugin entrypoint class `QWaylandIntegrationPlugin`.
- **Important symbols/config:** `Q_PLUGIN_METADATA(... FILE "qwayland.json")`, `create(system, paramList)`, compile-time checks for `wayland-egl` and `wayland-brcm`.
- **Dependencies:** `QPlatformIntegrationPlugin`, private `QWaylandIntegration`.
- **Integration role:** Runtime factory bridging Qt plugin loader to `QWaylandIntegration`.
- **Risks:** `init()` failure path returns null; plugin-key/config mismatches can make platform selection silently fail.
- **Study notes:** Pair with `qwayland.json` and CMake plugin target for full load path.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qt_cmdline.cmake`
- **Purpose:** Empty in provided snapshot.
- **Important symbols/config:** None.
- **Integration role:** Placeholder for module-specific CLI/config arguments.
- **Risks:** None in current content.
- **Study notes:** No actionable logic here.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qtwaylandclientglobal.h`
- **Purpose:** Public global include hub for Wayland client module.
- **Important symbols/config:** Includes `qtwaylandclient-config.h` and `qtwaylandclientexports.h`.
- **Dependencies:** QtGui globals + generated config/export headers.
- **Integration role:** Centralizes compile-time feature/export visibility for public-facing client headers.
- **Risks:** Low; mostly macro plumbing.
- **Study notes:** Useful anchor when tracing exported API visibility.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qtwaylandclientglobal_p.h`
- **Purpose:** Private global include hub for internal Wayland client code.
- **Important symbols/config:** Pulls private config from WaylandGlobal, QtGui, and WaylandClient.
- **Dependencies:** Private Qt headers (`*_p.h`), internal config.
- **Integration role:** Ensures consistent private feature macro environment across internal files.
- **Risks:** Private header churn across Qt versions.
- **Study notes:** Confirms internal-only contract; not stable API.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwayland.json`
- **Purpose:** Declares plugin keys accepted by this platform plugin.
- **Important symbols/config:** `["wayland","wayland-egl","wayland-brcm"]`.
- **Dependencies:** Consumed by Qt plugin metadata loader.
- **Integration role:** Maps `-platform` values to this plugin.
- **Risks:** Keys present even when compile-time support is disabled; runtime `create()` must guard.
- **Study notes:** Key list and `main.cpp` guards together define effective support.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandabstractdecoration.cpp`
- **Purpose:** Implements shared logic for client-side window decorations.
- **Important symbols/config:** Dirty-image caching (`m_isDirty`), `contentImage()` repaint+damage, click transition helpers (`isLeftClicked`, etc.), shell operations (`startMove`, `startResize`, `showWindowMenu`).
- **Dependencies:** `QWaylandWindow`, `QWaylandShellSurface`, `QWaylandInputDevice`.
- **Integration role:** Base behavior used by concrete decoration plugins.
- **Risks:** Lifetime assumptions (`setWaylandWindow` asserts single init); input state edge cases; damage region math correctness.
- **Study notes:** Understand this before reviewing specific decoration style plugins.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandabstractdecoration_p.h`
- **Purpose:** Abstract interface for decoration implementations.
- **Important symbols/config:** Pure virtuals `margins`, `paint`, `handleMouse`, `handleTouch`; helper move/resize/menu methods.
- **Dependencies:** Qt GUI/input types, internal Wayland types.
- **Integration role:** Contract between decoration factory/plugin and window/input pipeline.
- **Risks:** Mis-implemented subclasses can break event routing or repaint behavior.
- **Study notes:** `MarginsType` semantics are key for hit-testing and frame geometry.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandappmenu.cpp`
- **Purpose:** Thin wrappers for KDE appmenu Wayland protocol objects.
- **Important symbols/config:** `QWaylandAppMenu`, `QWaylandAppMenuManager` destructors handle protocol teardown.
- **Dependencies:** Generated appmenu protocol C++ wrappers.
- **Integration role:** Enables compositor-managed app menu integration when global exists.
- **Risks:** Destruction order correctness; direct destroy/release use.
- **Study notes:** Mostly lifecycle glue; behavior lives where these objects are consumed.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandappmenu_p.h`
- **Purpose:** Declares appmenu protocol wrapper classes.
- **Important symbols/config:** Inheritance from `QtWayland::org_kde_kwin_appmenu(_manager)`.
- **Dependencies:** Generated `qwayland-appmenu.h`.
- **Integration role:** Type bridge for registry binding in display.
- **Risks:** Private API instability.
- **Study notes:** Used from `QWaylandDisplay` global handling.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandbuffer.cpp`
- **Purpose:** Base Wayland buffer lifecycle handling.
- **Important symbols/config:** `init()` installs `wl_buffer_listener`; `release` callback clears busy/committed and optional self-delete.
- **Dependencies:** `wl_buffer` protocol.
- **Integration role:** Shared state/control primitive for SHM/EGL/etc buffer implementations.
- **Risks:** `deleteOnRelease` can create tricky ownership if misused.
- **Study notes:** Critical for avoiding buffer reuse races.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandbuffer_p.h`
- **Purpose:** Declares abstract buffer interface.
- **Important symbols/config:** Pure virtual `size()`, optional `scale()`, `busy/committed` flags.
- **Dependencies:** Wayland client protocol types.
- **Integration role:** Unifies cursor/window backing buffer handling.
- **Risks:** Caller must honor busy/committed semantics.
- **Study notes:** Track subclasses to see concrete memory strategy.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandcallback_p.h`
- **Purpose:** RAII helper for `wl_callback`.
- **Important symbols/config:** `WlCallback` stores lambda and destroys callback object in destructor.
- **Dependencies:** Generated `qwayland-wayland.h`.
- **Integration role:** Simplifies frame/done callback handling in cursor/surface code.
- **Risks:** Lambda captures must outlive callback invocation context.
- **Study notes:** Small utility but appears in animation/frame paths.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandclipboard.cpp`
- **Purpose:** Implements `QPlatformClipboard` for Wayland, supporting clipboard and primary selection.
- **Important symbols/config:** `mimeData`, `setMimeData`, mode ownership/support checks; preference for data-control v1 over classic data device; utf8 normalization for `text/plain`.
- **Dependencies:** `QWaylandDisplay`, input device, data-control/data-device/primary-selection objects.
- **Integration role:** Clipboard frontend used by Qt GUI layer.
- **Risks:** Seat-dependent behavior (`currentInputDevice()`), shared pointer deletion logic across modes, protocol availability differences.
- **Study notes:** Important interop point for copy/paste reliability across compositors.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandclipboard_p.h`
- **Purpose:** Clipboard class declaration.
- **Important symbols/config:** `QT_REQUIRE_CONFIG(clipboard)`, per-mode client data slots.
- **Dependencies:** QPA clipboard base.
- **Integration role:** Type contract for platform integration.
- **Risks:** None beyond implementation behavior.
- **Study notes:** Confirms only two mode slots (`Clipboard`, `Selection`).

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandcolormanagement.cpp`
- **Purpose:** Implements color-management protocol wrappers (manager, image description, feedback, surface binding).
- **Important symbols/config:** Feature discovery callbacks; `createImageDescription(QColorSpace)` maps Qt primaries/transfer functions to protocol enums or parametric values; async ready/done signals.
- **Dependencies:** `wp_color_manager_v1` family, `QColorSpace`, Wayland display logging.
- **Integration role:** Enables compositor-aware color space negotiation/per-surface metadata.
- **Risks:** Partial protocol feature support and fallbacks; async lifecycle complexity; TODO path on `failed` currently only logs.
- **Study notes:** High-value for HDR/wide-gamut support analysis.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandcolormanagement_p.h`
- **Purpose:** Declares color-management classes and feature flags.
- **Important symbols/config:** `ColorManager::Feature` bitflags, `ImageDescriptionInfo` data fields, `preferredChanged` signaling.
- **Dependencies:** Generated color-management protocol wrapper header.
- **Integration role:** Internal API for display/window components to consume color capability data.
- **Risks:** Public fields in `ImageDescriptionInfo` expose mutable state pattern.
- **Study notes:** Read with cpp to understand event-to-state mapping.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandcursor.cpp`
- **Purpose:** Cursor theme lookup, shape protocol mapping, bitmap cursor upload, pointer warp integration.
- **Important symbols/config:** Large Qt-shape to theme-name mapping table; `QWaylandCursorTheme`, `QWaylandCursorShape`, `QWaylandCursor::changeCursor`, `setPos` using `wp_pointer_warp_v1`.
- **Dependencies:** wayland-cursor library, display/input/surface classes, cursor-shape and pointer-warp protocols.
- **Integration role:** Core cursor rendering/control path for pointer devices.
- **Risks:** Theme fallback gaps, bitmap format conversion cost, pointer warp protocol optionality.
- **Study notes:** Performance and UX-sensitive; inspect with `qwaylandinputdevice.cpp` cursor update flow.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandcursor_p.h`
- **Purpose:** Cursor-related class declarations.
- **Important symbols/config:** `WaylandCursor` enum extension for non-Qt names, cursor theme cache interface, platform cursor overrides.
- **Dependencies:** QPA cursor base + generated cursor-shape protocol.
- **Integration role:** Public-private seam for cursor subsystem internals.
- **Risks:** Enum mapping assumptions and theme indexing correctness.
- **Study notes:** Useful index for cursor responsibilities split.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandcursorsurface_p.h`
- **Purpose:** Templated cursor surface helper for pointer/tablet-like devices.
- **Important symbols/config:** `update()` performs `set_cursor`, buffer attach/damage/commit, optional animated frame callback; tracks serial/hotspot.
- **Dependencies:** `QWaylandSurface`, `WlCallback`.
- **Integration role:** Reusable surface-commit engine behind cursor updates.
- **Risks:** Serial/hotspot synchronization bugs can cause stale cursor updates.
- **Study notes:** Central for understanding animated cursor frame pacing.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddatacontrolv1.cpp`
- **Purpose:** Implements zwlr data-control v1 manager/device/offer/source for clipboard paths.
- **Important symbols/config:** Offer MIME accumulation, source send via fd with SIGPIPE ignore, selection/primary selection change signaling.
- **Dependencies:** wlr data-control protocol wrappers, display/input, `QPlatformClipboard`.
- **Integration role:** Alternative/modern clipboard channel, optionally preferred by env var.
- **Risks:** Signal handling scope (`SIGPIPE`) and fd lifecycle; init-time platformIntegration null checks indicate startup race potential.
- **Study notes:** Compare with classic `wl_data_device` path for compositor compatibility.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddatacontrolv1_p.h`
- **Purpose:** Declarations for data-control v1 classes.
- **Important symbols/config:** `QWaylandDataControlDeviceV1` keeps unique_ptr state for offers/sources and emits cancellation-driven clipboard updates.
- **Dependencies:** Generated wlr protocol and data-offer abstractions.
- **Integration role:** Internal API consumed by clipboard and input-device classes.
- **Risks:** Ownership transitions must remain consistent with compositor events.
- **Study notes:** Constructor privacy + friend manager enforces controlled creation.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddatadevice.cpp`
- **Purpose:** Implements classic Wayland data device for selection + drag-and-drop.
- **Important symbols/config:** `startDrag`, enter/motion/drop handlers, response mapping to Wayland actions, optional xdg toplevel drag integration.
- **Dependencies:** `wl_data_device`, data offer/source classes, QPA drag/clipboard, window system interface.
- **Integration role:** Primary DnD/selection runtime path (especially when data-control not used).
- **Risks:** Complex state transitions between internal drag and external offers; protocol-version branching for action semantics.
- **Study notes:** Key file for DnD correctness bugs.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddatadevice_p.h`
- **Purpose:** Declaration of data-device behavior and state.
- **Important symbols/config:** Conditional drag methods under `QT_CONFIG(draganddrop)`, selection source slot handling.
- **Dependencies:** Wayland protocol wrapper + Qt drag types.
- **Integration role:** Defines data-device API used by input/display subsystems.
- **Risks:** Many optional compile paths; test matrix needs feature coverage.
- **Study notes:** Review with cpp for state members (`m_dragOffer`, `m_selectionOffer`, etc.).

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddatadevicemanager.cpp`
- **Purpose:** Binds `wl_data_device_manager` and creates per-seat devices.
- **Important symbols/config:** Caps manager version to 3; eagerly creates data devices for existing input devices.
- **Dependencies:** display/input/data-device.
- **Integration role:** Factory and owner for classic data transfer stack.
- **Risks:** Comment notes hotplug/global ordering limitations.
- **Study notes:** Known architectural caveat worth verifying in dynamic-seat scenarios.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddatadevicemanager_p.h`
- **Purpose:** Data-device manager declaration.
- **Important symbols/config:** `QT_REQUIRE_CONFIG(wayland_datadevice)`.
- **Dependencies:** Private global + wayland wrapper headers.
- **Integration role:** Type contract for manager creation/use.
- **Risks:** Minimal; behavior risk is in cpp.
- **Study notes:** Confirms explicit per-input-device factory API.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddataoffer.cpp`
- **Purpose:** Implements incoming offer handling and lazy MIME retrieval through pipes.
- **Important symbols/config:** MIME aliasing (`text/plain`/UTF-8, `text/x-moz-url` conversion), 1s poll timeout in `readData`, supported action mapping.
- **Dependencies:** wayland data offer protocol, unix I/O helpers, platform clipboard.
- **Integration role:** Bridge from compositor offer to Qt `QMimeData`.
- **Risks:** Timeout/pipe failures lead to empty data; conversion logic for legacy MIME formats is fragile.
- **Study notes:** Critical for paste reliability and cross-app MIME compatibility.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddataoffer_p.h`
- **Purpose:** Declarations for offer abstractions and `QWaylandMimeData`.
- **Important symbols/config:** `QWaylandAbstractDataOffer` interface shared by wl_data_offer and data-control offer.
- **Dependencies:** internal mime data base + wayland wrappers.
- **Integration role:** Unifies retrieval API across protocol variants.
- **Risks:** Caching strategy (`m_data`) can stale if compositor changes while object lives.
- **Study notes:** Good entry point for MIME flow architecture.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddatasource.cpp`
- **Purpose:** Implements outgoing data source (clipboard/DnD source side).
- **Important symbols/config:** Offers all MIME formats; `data_source_send` writes via timeout-safe helper; signals for cancel/response/drop/finish.
- **Dependencies:** data-device manager, mime helper, pipe write helper.
- **Integration role:** Producer side counterpart to data offers.
- **Risks:** Slow/closed pipe paths; action interpretation limited to move/copy.
- **Study notes:** Observe `dndResponseUpdated` usage in drag controller.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddatasource_p.h`
- **Purpose:** Data source class declaration.
- **Important symbols/config:** Signals expose DnD negotiation lifecycle.
- **Dependencies:** wl_data_source wrapper.
- **Integration role:** API consumed by data-device and clipboard implementations.
- **Risks:** None beyond cpp behavior.
- **Study notes:** Useful for tracing who reacts to cancel/finish.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddecorationfactory.cpp`
- **Purpose:** Runtime plugin loader for client-side decoration implementations.
- **Important symbols/config:** `QFactoryLoader` with IID and plugin path `/wayland-decoration-client`; `keys()` and `create()`.
- **Dependencies:** Qt plugin/factory infrastructure.
- **Integration role:** Discovers and instantiates decoration plugins by name.
- **Risks:** Plugin lookup/path/key mismatches produce missing decorations.
- **Study notes:** Pair with decoration plugin IID header and downstream plugin dirs.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddecorationfactory_p.h`
- **Purpose:** Declares static factory API.
- **Important symbols/config:** `keys`, `create`.
- **Dependencies:** decoration base type.
- **Integration role:** Lightweight access point for higher-level integration/window code.
- **Risks:** Private API.
- **Study notes:** No logic here; see cpp for loader details.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddecorationplugin.cpp`
- **Purpose:** Minimal base plugin class ctor/dtor implementation.
- **Important symbols/config:** `QWaylandDecorationPlugin` lifecycle.
- **Dependencies:** Qt object model.
- **Integration role:** Common base for concrete decoration plugin modules.
- **Risks:** None significant.
- **Study notes:** Mostly boilerplate.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddecorationplugin_p.h`
- **Purpose:** Defines decoration plugin interface and IID.
- **Important symbols/config:** `QWaylandDecorationFactoryInterface_iid`, pure virtual `create(key,paramList)`.
- **Dependencies:** Qt plugin interfaces.
- **Integration role:** Contract used by factory loader.
- **Risks:** IID/version mismatch breaks plugin loading.
- **Study notes:** Important when adding custom decoration plugins.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddisplay.cpp`
- **Purpose:** Central Wayland connection/registry/event-thread/orchestration class implementation.
- **Important symbols/config:** `EventThread` dual-mode dispatcher, registry global bind/remove handling, reconnect logic (`QT_WAYLAND_RECONNECT`), text-input protocol selection (`QT_WAYLAND_TEXT_INPUT_PROTOCOL`), interface blacklist env, focus/activation sync callback, placeholder screen handling.
- **Dependencies:** Nearly all subsystem classes (screens, input, clipboard, data control/device, text input, cursor, color mgmt, protocols).
- **Integration role:** Core integration hub that discovers compositor capabilities and wires all runtime components.
- **Risks:** High complexity and concurrency sensitivity; reconnect path and global hot-unplug paths are especially risk-prone; many env-dependent branches.
- **Study notes:** Highest-priority file for architecture understanding and failure-mode analysis.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddisplay_p.h`
- **Purpose:** Declaration of `QWaylandDisplay` and global holder state.
- **Important symbols/config:** Accessors for protocol globals, registry listener API, input/focus tracking state, cursor theme cache structure.
- **Dependencies:** broad private headers and protocol forward declarations.
- **Integration role:** Defines ownership graph and external interface for platform subsystems.
- **Risks:** Large mutable state surface; ordering/lifetime assumptions across globals.
- **Study notes:** Read alongside cpp to map each `mGlobals` field lifecycle.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddnd.cpp`
- **Purpose:** Implements platform drag controller (`QWaylandDrag`) on top of Qt basic drag.
- **Important symbols/config:** `startDrag`, `setResponse`, `setDropResponse`, `finishDrag`; compositor consistency workaround (manual leave on drag start).
- **Dependencies:** data-device path, platform drag integration, shaped drag pixmap window.
- **Integration role:** UI-facing drag state manager that coordinates with Wayland data device.
- **Risks:** Event-loop timing (queued cancel), cleanup ordering with drag source/device.
- **Study notes:** Useful when debugging cursor/acceptance feedback during DnD.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylanddnd_p.h`
- **Purpose:** Drag controller declaration.
- **Important symbols/config:** Conditional compile under `QT_CONFIG(draganddrop)`.
- **Dependencies:** QPA drag interfaces.
- **Integration role:** Declares platform drag overrides used by integration.
- **Risks:** None beyond implementation.
- **Study notes:** Compact API surface.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandfractionalscale.cpp`
- **Purpose:** Wrapper for `wp_fractional_scale_v1` preferred scale events.
- **Important symbols/config:** Converts fixed denominator protocol value (`/120.0`) and emits `preferredScaleChanged`.
- **Dependencies:** generated fractional-scale protocol wrapper.
- **Integration role:** Supplies per-surface fractional scale preference to window/render paths.
- **Risks:** Assumes protocol denominator constant from spec.
- **Study notes:** Tiny but important for HiDPI fidelity.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandfractionalscale_p.h`
- **Purpose:** Declaration for fractional-scale wrapper with optional preferred scale storage.
- **Important symbols/config:** `std::optional<qreal> mPreferredScale`.
- **Dependencies:** QObject + protocol wrapper.
- **Integration role:** Type consumed by surface/window components.
- **Risks:** None major.
- **Study notes:** Confirms value can be absent until compositor sends event.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandinputcontext.cpp`
- **Purpose:** Implements Wayland input method context (`QPlatformInputContext`) and compose handling.
- **Important symbols/config:** validity checks for text-input manager versions; focus-surface enable/disable; state updates; optional xkb compose pipeline (`filterEvent`) with lazy init.
- **Dependencies:** display/input device/window/text-input interface, optional xkbcommon.
- **Integration role:** Bridges Qt IME APIs to Wayland text-input protocols.
- **Risks:** Focus transitions and accepted-state toggling can desync IM enablement; compose initialization failures degrade behavior.
- **Study notes:** Study with text-input v1/v2/v3 implementations for protocol-specific behavior.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandinputcontext_p.h`
- **Purpose:** Declaration for input context class.
- **Important symbols/config:** `setXkbContext` invokable hook, compose state members under xkbcommon.
- **Dependencies:** platform input context and text-input interface headers.
- **Integration role:** Interface consumed by integration and keyboard processing.
- **Risks:** Lifetime of raw xkb pointers handled manually.
- **Study notes:** Helpful for IME and compose debugging entry points.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/qwaylandinputdevice.cpp`
- **Purpose:** Implements Wayland seat/input device handling: keyboard, pointer, touch, gestures, cursor updates, event compression, focus tracking, keymap processing.
- **Important symbols/config:** Nested `Keyboard/Pointer/Touch` classes; pointer frame aggregation and wheel conversion; cursor theme/shape/bitmap paths; seat capability hotpath; text-input/data-device/data-control/primary-selection/tablet attachments.
- **Dependencies:** display/window/surface/cursor/dnd/data/text-input/gesture subsystems, xkbcommon, QWindowSystemInterface.
- **Integration role:** Core event ingestion/translation layer from Wayland protocol events into Qt input events.
- **Risks:** Very high complexity and many protocol-version branches; event ordering/race handling, focus invalidation, scroll phase synthesis, repeat-key logic, and cursor animation synchronization are key risk areas.
- **Study notes:** Second highest-priority file after `qwaylanddisplay.cpp` for runtime behavior understanding.

