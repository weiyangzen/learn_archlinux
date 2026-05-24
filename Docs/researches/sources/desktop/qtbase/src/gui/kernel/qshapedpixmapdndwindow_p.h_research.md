# Research: sources/desktop/qtbase/src/gui/kernel/qshapedpixmapdndwindow_p.h

Source group: `group-014356-467935ac21bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/kernel/qsessionmanager.cpp`
- **Purpose:** Implements `QSessionManager` runtime behavior and delegates all session-management operations to `QPlatformSessionManager`.
- **Important symbols/config:** `QSessionManagerPrivate`, `RestartHint`, `allowsInteraction()/release()/cancel()`, `setRestartCommand()`, `requestPhase2()`, `QT_NO_SESSIONMANAGER`, `Qt::AA_DisableSessionManager`.
- **Dependencies:** `QGuiApplication`, `QGuiApplicationPrivate::platformIntegration()`, `QPlatformSessionManager`.
- **Integration role:** Bridge between app-level session signals (`commitDataRequest`, `saveStateRequest`) and platform session manager backend.
- **Risks:** Mostly thin forwarding; behavioral risk is platform/backend-specific semantics (interaction permission, phase2 ordering, restart command correctness).

## `sources/desktop/qtbase/src/gui/kernel/qsessionmanager.h`
- **Purpose:** Public API declaration for session management in QtGui.
- **Important symbols/config:** `QSessionManager` API surface and `RestartHint` enum; constructor/destructor private and friend-gated to `QGuiApplication`.
- **Dependencies:** `QObject`, `QString`, `QStringList`, `QGuiApplication`.
- **Integration role:** Exposes session hooks to app code while constraining creation to Qt internals.
- **Risks:** API available only when session manager feature is enabled (`QT_NO_SESSIONMANAGER` guard).

## `sources/desktop/qtbase/src/gui/kernel/qsessionmanager_p.h`
- **Purpose:** Private d-pointer storage for `QSessionManager`.
- **Important symbols/config:** `QSessionManagerPrivate::platformSessionManager`.
- **Dependencies:** `QObjectPrivate`, forward-declared `QPlatformSessionManager`.
- **Integration role:** Encapsulates backend pointer lifecycle.
- **Risks:** Private header, ABI/behavior can change without notice.

## `sources/desktop/qtbase/src/gui/kernel/qshapedpixmapdndwindow.cpp`
- **Purpose:** Implements shaped drag pixmap feedback window (`QShapedPixmapWindow`) for DnD visuals.
- **Important symbols/config:** `setPixmap()`, `setHotspot()`, `updateGeometry()`, compositing vs mask path (`m_useCompositing`), frameless/transparent input flags.
- **Dependencies:** `QRasterWindow`, `QPainter`, `QPlatformWindow::setMask`, DPR scaling logic.
- **Integration role:** Used by drag subsystem to show moving drag icon.
- **Risks:** High-DPI mask scaling and compositing differences across platforms can cause artifacts/misalignment.

## `sources/desktop/qtbase/src/gui/kernel/qshapedpixmapdndwindow_p.h`
- **Purpose:** Private class declaration for drag pixmap window.
- **Important symbols/config:** `QT_REQUIRE_CONFIG(draganddrop)`, `QShapedPixmapWindow` members (`m_pixmap`, `m_hotSpot`, `m_useCompositing`).
- **Dependencies:** `QRasterWindow`, `QPixmap`.
- **Integration role:** Internal drag feedback primitive.
- **Risks:** Private API; drag feature-gated.

## `sources/desktop/qtbase/src/gui/kernel/qshortcut.cpp`
- **Purpose:** Implements `QShortcut` registration, lifecycle, event handling, and context matching.
- **Important symbols/config:** `QShortcutPrivate::redoGrab()`, `simpleContextMatcher()`, `QAPP_CHECK`, `setKeys()/setContext()/setEnabled()/setAutoRepeat()`, `event()` emits `activated`/`activatedAmbiguously`.
- **Dependencies:** `QGuiApplicationPrivate::shortcutMap`, `QShortcutMap`, `QShortcutEvent`, `QWindow`.
- **Integration role:** User-facing shortcut object layered over global shortcut map.
- **Risks:** Parent must be appropriate window/widget object; ambiguity and context rules are subtle; no-op/warnings if `QGuiApplication` absent.

## `sources/desktop/qtbase/src/gui/kernel/qshortcut.h`
- **Purpose:** Public `QShortcut` API, properties, signals, and convenience constructors.
- **Important symbols/config:** `Q_PROPERTY` (`key`, `enabled`, `autoRepeat`, `context`), template ctor overloads, deprecated `id()` and `parentWidget()`.
- **Dependencies:** `QKeySequence`, `QObject`.
- **Integration role:** Primary GUI shortcut interface for apps.
- **Risks:** Constructor overload complexity; deprecated APIs still present for compatibility.

## `sources/desktop/qtbase/src/gui/kernel/qshortcut_p.h`
- **Purpose:** Private data and helper hooks for shortcut behavior.
- **Important symbols/config:** `QShortcutPrivate` fields (`sc_sequences`, `sc_context`, `sc_ids`, flags), `contextMatcher()`, `handleWhatsThis()`.
- **Dependencies:** `QObjectPrivate`, `QShortcutMap`.
- **Integration role:** Encapsulates registration state and extensibility for subclasses/internal variants.
- **Risks:** Internal contract with `QShortcutMap`; private API instability.

## `sources/desktop/qtbase/src/gui/kernel/qshortcutmap.cpp`
- **Purpose:** Implements global shortcut matching state machine and dispatch.
- **Important symbols/config:** `QShortcutEntry`, sorted insertion (`std::upper_bound`), matching pipeline (`tryShortcut` → `nextState` → `find`), ambiguity cycling (`ambigCount`), context filtering, auto-repeat filtering.
- **Dependencies:** `QKeyMapper::possibleKeys`, `QCoreApplication::sendEvent`, `QKeySequence::matches`.
- **Integration role:** Central engine used by `QGuiApplicationPrivate` to resolve key events to shortcuts.
- **Risks:** Complex matching/partial-state logic; subtle platform-key differences (keypad, backtab); reentrancy and ambiguous shortcut behavior are correctness hotspots.

## `sources/desktop/qtbase/src/gui/kernel/qshortcutmap_p.h`
- **Purpose:** Private declaration of `QShortcutMap`.
- **Important symbols/config:** `ContextMatcher` callback type; CRUD + matching API.
- **Dependencies:** `QKeySequence`, `QScopedPointer`.
- **Integration role:** Internal service interface for shortcut owners (`QShortcut` and others).
- **Risks:** Internal-only header; behavior tightly coupled to key event pipeline.

## `sources/desktop/qtbase/src/gui/kernel/qsimpledrag.cpp`
- **Purpose:** Implements basic in-process drag-and-drop backend (`QBasicDrag`, `QSimpleDrag`).
- **Important symbols/config:** Local event loop drag execution, global event filter, escape cancel handling, cursor update by `Qt::DropAction`, shaped drag window management, native/device-independent coordinate transforms.
- **Dependencies:** `QPlatformDrag`, `QWindowSystemInterface`, `QHighDpiScaling`, `QShapedPixmapWindow`.
- **Integration role:** Fallback/simple drag implementation for Qt windows (not cross-process aware in `QSimpleDrag`).
- **Risks:** Event-filter heavy path can interfere with normal input flow; high-DPI coordinate conversion correctness is critical; drag-release reposting logic is intricate.

## `sources/desktop/qtbase/src/gui/kernel/qsimpledrag_p.h`
- **Purpose:** Private declarations for `QBasicDrag` and `QSimpleDrag`.
- **Important symbols/config:** `QT_REQUIRE_CONFIG(draganddrop)`, abstract `move/drop`, internal drag state fields.
- **Dependencies:** `QPlatformDrag`, `QObject`, `QWindow`.
- **Integration role:** Defines platform drag implementation skeleton used by GUI kernel.
- **Risks:** Internal lifecycle/state machine must stay consistent (event filter, override cursor, event loop).

## `sources/desktop/qtbase/src/gui/kernel/qstylehints.cpp`
- **Purpose:** Implements platform/theme style hint access and app-level overrides (`QStyleHints`).
- **Important symbols/config:** `themeableHint()` fallback chain, many getters/setters with `-1` sentinel override model, `setColorScheme()`, accessibility hints wiring, change signals.
- **Dependencies:** `QPlatformIntegration`, `QPlatformTheme`, `QGuiApplicationPrivate`, `QAccessibilityHintsPrivate`.
- **Integration role:** Central read/write façade for global UI behavior hints consumed by widgets/Qt Quick and app logic.
- **Risks:** Requires `QGuiApplication` initialization; mixed platform-theme precedence can surprise; override values may diverge from system expectations.

## `sources/desktop/qtbase/src/gui/kernel/qstylehints.h`
- **Purpose:** Public API and property surface for style/environment hints.
- **Important symbols/config:** Extensive `Q_PROPERTY` list (timings, drag thresholds, color scheme, context menu trigger, accessibility, tooltip delay), notifier signals.
- **Dependencies:** `QObject`, Qt enums.
- **Integration role:** Exposes platform UX defaults and limited override controls.
- **Risks:** Some properties are constant/platform-driven while others are mutable; consumers must respect notifier availability/versioning.

## `sources/desktop/qtbase/src/gui/kernel/qstylehints_p.h`
- **Purpose:** Private storage and update helpers for `QStyleHints`.
- **Important symbols/config:** Cached override fields initialized to `-1`, `updateColorScheme()`, `update(const QPlatformTheme*)`, lazy `QAccessibilityHints`.
- **Dependencies:** `QObjectPrivate`, platform/theme internals.
- **Integration role:** Implements caching and theme-change propagation internals.
- **Risks:** Sentinel-based caching model is easy to misuse if extended; private API.

## `sources/desktop/qtbase/src/gui/kernel/qsurface.cpp`
- **Purpose:** Implements base `QSurface` behavior.
- **Important symbols/config:** `supportsOpenGL()` capability check (`OpenGLOnRasterSurface`), destructor unbinds current OpenGL context if bound to this surface.
- **Dependencies:** `QOpenGLContext`, `QGuiApplicationPrivate::platformIntegration()`.
- **Integration role:** Abstract root for renderable surfaces (`QWindow`, `QOffscreenSurface`) with shared lifecycle semantics.
- **Risks:** Destructor side effect (`doneCurrent`) can affect rendering state if surface destroyed while current.

## `sources/desktop/qtbase/src/gui/kernel/qsurface.h`
- **Purpose:** Public abstract interface for renderable surfaces.
- **Important symbols/config:** `SurfaceClass`, `SurfaceType`, pure virtuals (`format`, `surfaceHandle`, `surfaceType`, `size`), `supportsOpenGL()`.
- **Dependencies:** `QSurfaceFormat`, `QSize`, metatype declaration for `QSurface*`.
- **Integration role:** Common contract for rendering/context systems.
- **Risks:** Deprecated `RasterGLSurface` compatibility path under removal guards.

## `sources/desktop/qtbase/src/gui/kernel/qsurfaceformat.cpp`
- **Purpose:** Implements implicitly-shared `QSurfaceFormat` value type for surface/context configuration.
- **Important symbols/config:** `QSurfaceFormatPrivate` + COW `detach()`, buffer sizes/options/version/profile/swap interval/color space, global default format (`Q_GLOBAL_STATIC`), warning when changing default after global shared context exists.
- **Dependencies:** `QAtomicInt`, `QOpenGLContext`, optional GL private APIs, `QColorSpace`.
- **Integration role:** Core format negotiation object used by windows, contexts, and GL-capable classes.
- **Risks:** Requested format may not be honored by platform; equality omits `colorSpace` in `equals()` in this snapshot (notably potential semantic mismatch to callers expecting full-field equality).

## `sources/desktop/qtbase/src/gui/kernel/qsurfaceformat.h`
- **Purpose:** Public declaration for `QSurfaceFormat`.
- **Important symbols/config:** enums (`FormatOption`, `SwapBehavior`, `RenderableType`, profile), setters/getters, global default API, deprecated color-space enum overload.
- **Dependencies:** Qt meta/object defs; forward decl `QColorSpace`.
- **Integration role:** App-facing configuration object for rendering surfaces/contexts.
- **Risks:** API breadth can hide platform constraints; some options are hints only.

## `sources/desktop/qtbase/src/gui/kernel/qt_gui_pch.h`
- **Purpose:** Optional precompiled-header aggregation for QtGui build acceleration.
- **Important symbols/config:** Includes core/global pch and common QtGui headers.
- **Dependencies:** Build-system/compiler PCH support.
- **Integration role:** Build-time optimization only, no runtime behavior.
- **Risks:** Marked unsupported for external use; stale/include-order issues possible in custom setups.

## `sources/desktop/qtbase/src/gui/kernel/qtestsupport_gui.cpp`
- **Purpose:** Implements GUI test support helpers for waiting on window state and synthesizing input/events.
- **Important symbols/config:** `QTest::qWaitForWindowActive/Focused/Exposed`, `QTouchEventSequence`, `QtGuiTest::*` synthesis helpers (`handleKeyEvent`, `handleMouseEvent`, `handleWheelEvent`), platform capability checks.
- **Dependencies:** `QGuiApplicationPrivate`, `QWindowSystemInterface`, `QInputDeviceManager`, `QHighDpiScaling`.
- **Integration role:** Internal/test-only utilities enabling deterministic GUI tests and synthetic interaction.
- **Risks:** Timing-sensitive behavior; fake/system-level event injection may differ by platform backend; APIs under `QT_CONFIG(test_gui)` and internal warnings.

## `sources/desktop/qtbase/src/gui/kernel/qtestsupport_gui.h`
- **Purpose:** Public/internal declarations for GUI test support functions and `QTouchEventSequence`.
- **Important symbols/config:** overloaded wait helpers, touch helpers (`qt_handleTouchEvent*`), `QtGuiTest` internal namespace functions gated by `QT_CONFIG(test_gui)`.
- **Dependencies:** `QEventPoint`, `QDeadlineTimer`, `QPointingDevice`, `QWindow`.
- **Integration role:** Contract for test utilities used by Qt test framework and internals.
- **Risks:** Mixed exported and internal APIs; some facilities are intentionally non-stable.

## `sources/desktop/qtbase/src/gui/kernel/qtguiglobal.h`
- **Purpose:** Public QtGui global include aggregator.
- **Important symbols/config:** includes `qglobal.h`, `qtgui-config.h`, `qtguiexports.h`.
- **Dependencies:** QtCore global layer.
- **Integration role:** Canonical top-level global definitions for QtGui module consumers.
- **Risks:** Minimal; mostly compile-time linkage/config macros.

## `sources/desktop/qtbase/src/gui/kernel/qtguiglobal_p.h`
- **Purpose:** Private QtGui global include layer for internal code.
- **Important symbols/config:** includes private `qglobal_p.h` and `qtgui-config_p.h`.
- **Dependencies:** Qt private global infrastructure.
- **Integration role:** Shared internal macro/config surface for QtGui private implementation.
- **Risks:** Private header, no source/binary compatibility guarantees.

**Cross-file study notes**
- Session management, shortcuts, drag-and-drop, and style hints are all thin public facades over QPA/private backends; understanding `QGuiApplicationPrivate` and QPA interfaces is essential.
- Many files are private (`*_p.h`) and feature-gated (`QT_REQUIRE_CONFIG`, `QT_NO_*`); track compile-time configuration before tracing runtime behavior.
- Input and shortcut paths are stateful and event-loop driven; tests (`qtestsupport_gui`) are useful references for expected sequencing and edge handling.

