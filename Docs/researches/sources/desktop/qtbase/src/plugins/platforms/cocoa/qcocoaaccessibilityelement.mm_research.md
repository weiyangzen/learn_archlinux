# Research: sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaaccessibilityelement.mm

Source group: `group-014555-201dbdb993d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/CMakeLists.txt`
- **Purpose:** Build definition for the macOS Cocoa QPA platform plugin (`qcocoa`).
- **Important symbols/config:** `qt_internal_add_plugin(QCocoaIntegrationPlugin)`, plugin key default on `QT_QPA_PLATFORMS`, `QT_NO_FOREACH`, ObjC++ PCH, optional sources gated by `QT_FEATURE_*` (`opengl`, `vulkan`, `accessibility`, `sessionmanager`).
- **Dependencies:** Apple frameworks (`AppKit`, `Foundation`, `IOSurface`, `Metal`, etc.) + `Qt::Core/Gui` public/private libs.
- **Integration role:** Central composition point wiring all Cocoa platform sources/resources and conditional feature slices.
- **Risks:** Feature-gated files can drift from always-built code; CMake < 3.25 sessionmanager workaround disables PCH and can hide build/perf differences.
- **Study notes:** `qnsview_*` files are marked header-only because they are compiled via `qnsview.mm` aggregation.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/LICENSE.COCOA.txt`
- **Purpose:** BSD-3-Clause-style Apple copyright/license text for Cocoa-derived code.
- **Important symbols/config:** Redistribution conditions + no-endorsement clause + warranty disclaimer.
- **Dependencies:** Legal/compliance metadata only.
- **Integration role:** Governs reuse/distribution for Apple-origin portions in this plugin.
- **Risks:** Mixing with Qt dual/triple-license files requires careful attribution tracking.
- **Study notes:** Matches headers that include `Copyright (c) 2007-2008, Apple`.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/cocoa.json`
- **Purpose:** Plugin metadata key file.
- **Important symbols/config:** `"Keys": ["cocoa"]`.
- **Dependencies:** Loaded by `Q_PLUGIN_METADATA` in `main.mm`.
- **Integration role:** Enables platform lookup/selection by key name.
- **Risks:** Key mismatch would make plugin undiscoverable for requested platform.
- **Study notes:** Minimal file; routing behavior is in `main.mm::create`.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/main.mm`
- **Purpose:** Entry point implementing `QPlatformIntegrationPlugin`.
- **Important symbols/config:** `QCocoaIntegrationPlugin`, `Q_PLUGIN_METADATA(... FILE "cocoa.json")`, `create()` checks `"cocoa"` case-insensitively, `QMacAutoReleasePool`.
- **Dependencies:** AppKit, QPA plugin interfaces, `QCocoaIntegration`, `QCocoaTheme`, private mac core helpers.
- **Integration role:** Factory boundary from Qt plugin loader into `QCocoaIntegration`.
- **Risks:** Only returns integration for exact key match; incorrect key/path breaks startup.
- **Study notes:** Security tag marks it significant/default.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoa_plugin_pch.h`
- **Purpose:** Precompiled header for ObjC++ Cocoa plugin translation units.
- **Important symbols/config:** Includes broad QtCore/QtGui + Carbon/CoreGraphics/CoreVideo/IOKit/IOSurface/QuartzCore/AppKit/MetalKit/UTI.
- **Dependencies:** Heavy Apple and Qt headers.
- **Integration role:** Compile-time acceleration and common include baseline.
- **Risks:** Broad PCH can hide missing explicit includes and create fragile transitive-dependency coupling.
- **Study notes:** Enabled only for ObjC++ via CMake generator expression.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaaccessibility.h`
- **Purpose:** Declares Cocoa accessibility bridge (`QCocoaAccessibility`) and helper namespace API.
- **Important symbols/config:** `QT_CONFIG(accessibility)` guard; helpers for role/subrole/action/value translation and child filtering.
- **Dependencies:** `QPlatformAccessibility`, `QAccessible*`, ObjC types (`NSString`, `NSArray`) when `__OBJC__`.
- **Integration role:** Public internal contract between accessibility plugin class, `QNSView` root accessibility, and element wrappers.
- **Risks:** Cross-language API surface (C++/ObjC) is easy to desync.
- **Study notes:** Inline overview comment is a key roadmap for this subsystem.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaaccessibility.mm`
- **Purpose:** Implements event notification + Qt↔Cocoa accessibility mappings.
- **Important symbols/config:** `notifyAccessibilityUpdate` posts macOS notifications; role map population; `shouldBeIgnored`; action translation; value attribute extraction.
- **Dependencies:** AppKit accessibility constants, `QAccessible` events/interfaces, `QMacAccessibilityElement`.
- **Integration role:** Core adapter translating Qt accessibility tree semantics to VoiceOver/AppKit expectations.
- **Risks:** Incorrect role/action/value mapping affects screen-reader behavior; ignored-node heuristics may hide needed elements.
- **Study notes:** Unknown Qt roles are intentionally mapped to group role to improve child traversal.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaaccessibilityelement.h`
- **Purpose:** Declares ObjC accessibility element wrapper class exposed to Cocoa.
- **Important symbols/config:** `QMacAccessibilityElement` API: construction by `QAccessible::Id`, cache helpers, `updateTableModel`, `qtInterface`.
- **Dependencies:** `qcore_mac_p.h`, `qaccessible.h`, `NSAccessibilityElement`.
- **Integration role:** Object identity/caching bridge between Qt interfaces and AppKit accessibility objects.
- **Risks:** Cache lifecycle and id validity are critical; stale elements can break AX tree.
- **Study notes:** Compiled only when accessibility feature is enabled.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaaccessibilityelement.mm`
- **Purpose:** Full NSAccessibility protocol implementation over Qt `QAccessibleInterface`.
- **Important symbols/config:** `convertLineOffset`, table synthesis (`rows`/`columns` placeholders), cache insert/remove/invalidate, text/selection/range attributes, action dispatch, hit testing.
- **Dependencies:** AppKit, Qt accessibility private cache/bridge utils, window/screen helpers.
- **Integration role:** Runtime AX object behavior layer consumed directly by VoiceOver and AppKit queries.
- **Risks:** Complex state transitions for synthesized table cells/rows/columns; cache coherence and parent resolution bugs can cause crashes or wrong AX navigation.
- **Study notes:** Contains macOS 26 language attribute conditional path; table handling is a major complexity hotspot.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaapplication.h`
- **Purpose:** Internal declarations for NSApplication event-send redirection hooks.
- **Important symbols/config:** `QNSApplication` interface declaration, `qt_redirectNSApplicationSendEvent`, `qt_resetNSApplicationSendEvent`.
- **Dependencies:** Qt global/mac private headers.
- **Integration role:** Hook points for Cocoa event interception pipeline.
- **Risks:** Marked private/non-API; consumers must expect source compatibility breaks.
- **Study notes:** Carries Apple BSD-licensed lineage note.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaapplication.mm`
- **Purpose:** Implements NSApplication `sendEvent:` interception/filtering and restoration.
- **Important symbols/config:** `qt_filterEvent`, `QtCocoaEventSubTypePostMessage` dispatch, key-equivalent key-up workaround, method swizzling via `qt_cocoa_change_implementation`.
- **Dependencies:** AppKit, introspection/helper utilities, `QCocoaApplicationDelegate`, `QGuiApplication`.
- **Integration role:** Low-level event gateway feeding native events into Qt while preserving Cocoa behavior.
- **Risks:** Swizzle chain safety (especially in plugin scenarios), selector invocation paths, and custom event payload decoding.
- **Study notes:** Explicitly avoids chaining hooks under `Qt::AA_PluginApplication`.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaapplicationdelegate.h`
- **Purpose:** Declares Cocoa app delegate wrapper with reflection to existing delegate.
- **Important symbols/config:** singleton `sharedDelegate`, `dockMenu` property, `setReflectionDelegate`, Apple-event handler control, launch-state query.
- **Dependencies:** AppKit delegate protocol, `qcocoansmenu`.
- **Integration role:** Central app lifecycle/menu/open-url mediator between AppKit and Qt.
- **Risks:** Delegate forwarding correctness affects host-app interoperability.
- **Study notes:** Includes MenuAPI category contract (`qt_itemFired:`).

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaapplicationdelegate.mm`
- **Purpose:** Implements app lifecycle, activation, reopen, open-file/url, user activity, and menu validation/dispatch.
- **Important symbols/config:** `applicationShouldTerminate` path with Qt session manager + synchronous termination event; launch activation fixes (including Sonoma window-forward behavior); reflection delegate forwarding.
- **Dependencies:** `QCocoaIntegration`, menu classes, `QWindowSystemInterface`, sandbox/security-scoped URL helpers.
- **Integration role:** High-level policy layer translating macOS app events into Qt platform events/services.
- **Risks:** Termination flow intentionally returns `NSTerminateCancel` to exit via Qt path; subtle misordering can deadlock/abruptly exit. Launch/activation heuristics may differ across macOS versions.
- **Study notes:** Handles both custom URL scheme (`GURL`) and Universal Links (`NSUserActivityTypeBrowsingWeb`).

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoabackingstore.h`
- **Purpose:** Declares Cocoa raster backing store using CALayer + IOSurface buffers.
- **Important symbols/config:** `QCALayerBackingStore`, nested `GraphicsBuffer` with `dirtyRegion`, swap chain list, subwindow backingstore map.
- **Dependencies:** `QPlatformBackingStore`, `QIOSurfaceGraphicsBuffer`, CoreGraphics color space.
- **Integration role:** Software paint path that presents images into layer-backed windows.
- **Risks:** Multi-buffer dirty-state correctness and subwindow composition complexity.
- **Study notes:** Tracks backing property changes (e.g., color space) via notification observer.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoabackingstore.mm`
- **Purpose:** Implements paint/scroll/flush lifecycle, buffer allocation, swap, dirty-region finalization, subwindow blitting.
- **Important symbols/config:** `ensureBackBuffer`, `recreateBackBufferIfNeeded`, `finalizeBackBuffer`, `blitBuffer`, IOSurface use-count handling, single vs multi-buffer behavior.
- **Dependencies:** AppKit/CALayer/IOSurface, `QCocoaWindow`, `QPainter`, Qt backingstore abstractions.
- **Integration role:** Performance-critical compositor bridge from Qt raster rendering to Core Animation.
- **Risks:** Region math and lock/unlock discipline; dpr mismatch fallback warns but can blur; swap-chain growth/shrink policy may impact memory/perf.
- **Study notes:** Supports static-content preservation on resize and explicit subwindow snapshot copy path.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaclipboard.h`
- **Purpose:** Declares Cocoa clipboard backend.
- **Important symbols/config:** `QCocoaClipboard` implements mode lookup/set, state-change slot, two `QMacPasteboard` instances (`Clipboard`, `FindBuffer`).
- **Dependencies:** `QPlatformClipboard`, `qmacclipboard`.
- **Integration role:** Exposes macOS pasteboards to Qt clipboard API.
- **Risks:** Mode support limited by design (`Selection` unsupported).
- **Study notes:** Only compiled when clipboard support is enabled.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaclipboard.mm`
- **Purpose:** Implements clipboard read/write/sync and activation-time refresh.
- **Important symbols/config:** `mimeData`, `setMimeData` with lazy request, `supportsMode`, app-state sync on `Qt::ApplicationActive`.
- **Dependencies:** `QGuiApplication`, `QUtiMimeConverter`, `QMacPasteboard`.
- **Integration role:** Keeps Qt clipboard signals coherent with system pasteboard updates.
- **Risks:** `ownsMode` always false may surprise callers expecting ownership semantics.
- **Study notes:** Emits `changed` on sync deltas for clipboard and find buffer.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoacolordialoghelper.h`
- **Purpose:** Declares native color dialog helper interface.
- **Important symbols/config:** `exec/show/hide`, `setCurrentColor/currentColor`.
- **Dependencies:** `QPlatformColorDialogHelper`.
- **Integration role:** QPA adapter enabling `QColorDialog` to use NSColorPanel.
- **Risks:** Behavior is in `.mm`; header alone indicates no extra state in helper class.
- **Study notes:** Simple ABI surface; most complexity delegated to ObjC helper objects.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoacolordialoghelper.mm`
- **Purpose:** Implements NSColorPanel integration including modal/modeless flow and custom button wrapper.
- **Important symbols/config:** `QNSColorPanelDelegate`, shared singleton panel, `runModalForWindow`, event-dispatcher interrupt handling, color-space-to-`QColor` conversion, `NoButtons`/`ShowAlphaChannel` handling.
- **Dependencies:** AppKit, `QCocoaEventDispatcher`, panel wrapper helpers, Qt signal flow.
- **Integration role:** Bridges Qt dialog signals (`accept/reject/currentColorChanged`) with native color panel lifecycle.
- **Risks:** Modal loop interactions are subtle; recursive close/accept paths guarded by flags.
- **Study notes:** Explicit workaround for Apple panel sizing bug when toggling alpha option repeatedly.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoacursor.h`
- **Purpose:** Declares Cocoa cursor backend.
- **Important symbols/config:** `changeCursor`, `pos/setPos`, `size`, cursor cache map by `Qt::CursorShape`.
- **Dependencies:** `QPlatformCursor`, AppKit `NSCursor`.
- **Integration role:** Maps Qt cursor API to native cursor objects/system pointer control.
- **Risks:** Cached custom cursors need lifecycle correctness.
- **Study notes:** Supports custom bitmap/pixmap cursor creation paths.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoacursor.mm`
- **Purpose:** Implements cursor shape mapping, custom cursor generation, pointer query/move, accessibility size scaling.
- **Important symbols/config:** Built-in NSCursor mapping, private API fallbacks (`_helpCursor`, resize cursors), resource cursors (`:/qt-project.org/mac/cursors/...`), bitmap conversion logic.
- **Dependencies:** AppKit/CoreGraphics events, `QCocoaWindow`, `QCocoaScreen`, Qt image/bitmap utilities.
- **Integration role:** User-visible pointer behavior for all Qt windows on Cocoa.
- **Risks:** Uses private APIs when available; future OS changes may break behavior. Bitmap conversion has a suspicious duplicated condition branch in mask/data mapping.
- **Study notes:** macOS 15 `frameResizeCursorFromPosition` path preferred when available.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoadrag.h`
- **Purpose:** Declares drag-and-drop platform backend and pasteboard-backed drop mime provider.
- **Important symbols/config:** `QCocoaDrag::drag/defaultAction/setLastInputEvent/exitDragLoop`, `QCocoaDropData` retrieval overrides.
- **Dependencies:** `QPlatformDrag`, Qt private drag/mime interfaces, AppKit forward types.
- **Integration role:** Source and data bridge between Qt DnD and Cocoa dragging sessions/pasteboard.
- **Risks:** Requires accurate capture of originating NSEvent/NSView for native drag guarantees.
- **Study notes:** Explicit internal event loop field for multi-item dragging.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoadrag.mm`
- **Purpose:** Implements drag start flow, default action resolution, drag pixmap generation, multi-item session handling, drop data conversion.
- **Important symbols/config:** `QMacPasteboard` with DnD MIME handlers, `maybeDragMultipleItems`, fallback text/image drag pixmap synthesis, `QCocoaDropData` pasteboard queries.
- **Dependencies:** AppKit + UTType, Qt GUI/private DnD utilities, event loop.
- **Integration role:** End-to-end DnD execution path from `QDrag` into AppKit session APIs.
- **Risks:** Multi-item workaround is complex and error-prone (pasteboard item/image mismatch constraints); internal loop exit relies on external callbacks.
- **Study notes:** Adds dummy MIME marker `application/x-qt-mime-type-name` before pasteboard export.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaeventdispatcher.h`
- **Purpose:** Declares Cocoa-specific Qt event dispatcher and private runloop/session machinery.
- **Important symbols/config:** Timer/socket notifier APIs, modal session stack (`QCocoaModalSessionInfo`), interrupt/wakeup, deferred interrupt helper class.
- **Dependencies:** Qt core dispatcher internals, CFRunLoop, Cocoa modal session types.
- **Integration role:** Core event-loop bridge between Qt and Cocoa runloop semantics.
- **Risks:** Highly stateful private class; modal session and interrupt flags can easily regress.
- **Study notes:** Explicitly designed for nested event loops and plugin/host coexistence.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaeventdispatcher.mm`
- **Purpose:** Full implementation of event processing, timer activation, queued user input handling, modal-session orchestration, NSApp initialization, wake/interrupt behavior.
- **Important symbols/config:** `processEvents` dual paths (`[NSApp run]` vs manual pump), deferred source callbacks, `ensureNSAppInitialized`, `temporarilyStopAllModalSessions`, `QtCocoaInterruptDispatcher`.
- **Dependencies:** AppKit, CFRunLoop, Qt GUI/Core internals, `QCocoaWindow`, socket notifier wrapper.
- **Integration role:** Fundamental runtime scheduler for all Cocoa Qt apps.
- **Risks:** Reentrancy and recursion handling are delicate; wrong interrupt propagation can stall or prematurely stop loops; modal cleanup ordering explicitly guards against dropped events.
- **Study notes:** Handles `ExcludeUserInputEvents` by queueing retained NSEvents and replaying later.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoafiledialoghelper.h`
- **Purpose:** Declares native file dialog helper and delegate callbacks.
- **Important symbols/config:** `exec/show/hide`, directory/select/filter APIs, callback entrypoints `panelClosed` and `panelDirectoryDidChange`.
- **Dependencies:** `QPlatformFileDialogHelper`, ObjC delegate type, Qt event loop/window types.
- **Integration role:** Qt API surface for NSOpenPanel/NSSavePanel-backed dialogs.
- **Risks:** Dual ownership between C++ helper and ObjC delegate must be kept consistent.
- **Study notes:** Stores `m_eventLoop` for non-application-modal execution path.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoafiledialoghelper.mm`
- **Purpose:** Implements NSOpen/Save panel delegate behavior, filter UI accessory, panel execution, sandbox entitlement fallback, selection/validation logic.
- **Important symbols/config:** `QNSOpenSavePanelDelegate`, name-filter parsing/cleaning, UTType `allowedContentTypes` computation, custom save validation/error, directory/file mode mapping, window-modal sheet vs app-modal run.
- **Dependencies:** AppKit, UniformTypeIdentifiers, Qt file/dialog/core internals, sandbox/security-scoped helpers.
- **Integration role:** Native file picker policy and UX translation layer for `QFileDialog`.
- **Risks:** Filter semantics are complex (multi-part extensions, wildcard handling, hidden extension behavior); sandbox entitlement checks can force non-native fallback.
- **Study notes:** Contains explicit workarounds for panel extension-reset behavior and command-line/file-open edge behavior.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoafontdialoghelper.h`
- **Purpose:** Declares native font dialog helper interface.
- **Important symbols/config:** `exec/show/hide`, `setCurrentFont/currentFont`.
- **Dependencies:** `QPlatformFontDialogHelper`.
- **Integration role:** Contract for Cocoa-backed `QFontDialog`.
- **Risks:** Implementation details are not in provided chunk; cannot assess lifecycle behavior from header alone.
- **Study notes:** Minimal declaration; follow-up should inspect corresponding `.mm` for modality, signal, and NSFontPanel integration details.

