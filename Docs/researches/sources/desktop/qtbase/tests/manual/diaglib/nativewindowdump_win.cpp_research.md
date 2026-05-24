# Research: sources/desktop/qtbase/tests/manual/diaglib/nativewindowdump_win.cpp

Source group: `group-017087-2aa19771c6d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/diaglib/README.txt`
- **Purpose:** Human-facing overview of `diaglib`, a Qt test/manual debugging helper library for Qt 4/5 apps.
- **Important symbols/config:** `include(.../diaglib.pri)` integration pattern; `QT_DIAG_LIB` define for conditional compilation; all APIs live in `QtDiag`.
- **Dependencies:** qmake project flow (`.pro`/`.pri`), optional Qt modules (`widgets`, `opengl`), Windows-specific native-window dumping support.
- **Integration role:** Entry point for adopters; maps features to headers/classes/functions and expected usage.
- **Risks:** Documentation drift (Qt 4 references, typos like “enlosed/du,p”) can mislead modern Qt users.
- **Study notes:** Use this as capability index, then verify actual behavior in each source file (some items are platform/feature gated).

## `sources/desktop/qtbase/tests/manual/diaglib/debugproxystyle.cpp`
- **Purpose:** Instrumented `QProxyStyle` implementation that logs style calls, inputs, and outputs for rendering/layout diagnostics.
- **Important symbols/config:** `QDebug operator<<(QStyleOption*)`; `QtDiag::DebugProxyStyle` overrides (`draw*`, `sizeFromContents`, `sub*Rect`, `styleHint`, `pixelMetric`, `standardPixmap`, `generatedIconPixmap`); constructor logs Qt/platform/style/DPR.
- **Dependencies:** Qt Widgets style stack (`QProxyStyle`, `QStyleOption*`, `QPainter`), app globals (`qApp`, `QGuiApplication`), `QtDiag::formatQObject` from `eventfilter.h`.
- **Integration role:** Drop-in style wrapper in widget apps to trace style engine behavior without rewriting underlying style.
- **Risks:** Very verbose logging and performance overhead; constructor assumes non-null `style` (`style->objectName()`); potential log sensitivity/noise in production.
- **Study notes:** The output is best for call-sequence and geometry debugging; pair with widget/window dump utilities for context.

## `sources/desktop/qtbase/tests/manual/diaglib/debugproxystyle.h`
- **Purpose:** Public declaration of `QtDiag::DebugProxyStyle`.
- **Important symbols/config:** `Q_OBJECT`; explicit ctor `DebugProxyStyle(QStyle*)`; comprehensive override set for style drawing/metrics/pixmaps/hints.
- **Dependencies:** `QProxyStyle` and related style/painter/types from Qt Widgets.
- **Integration role:** Contract header enabling apps/tests to install the debug style object.
- **Risks:** Header-only API surface is broad; behavior depends entirely on logging implementation in `.cpp`.
- **Study notes:** Compare override list with `QStyle` virtuals when extending instrumentation coverage.

## `sources/desktop/qtbase/tests/manual/diaglib/diaglib.pri`
- **Purpose:** Build recipe to include diaglib sources/headers into a qmake target.
- **Important symbols/config:** Adds `INCLUDEPATH`, `SOURCES`, `HEADERS`; `DEFINES += QT_DIAG_LIB`; conditional blocks for `win32`, `contains(QT, widgets)`, `contains(QT, opengl)`.
- **Dependencies:** qmake feature detection, private Qt modules (`gui-private`, `core-private`, `widgets-private`), Windows `user32`.
- **Integration role:** Central composition point that gates optional components by platform/module availability.
- **Risks:** Private Qt module deps can break across Qt versions; OpenGL/widgets features disappear if module not in `QT` variable; non-CMake workflow.
- **Study notes:** This file explains why some APIs may be unavailable at compile time despite being documented in README.

## `sources/desktop/qtbase/tests/manual/diaglib/eventfilter.cpp`
- **Purpose:** Event logging filter with category-based event-type selection and object-type filtering.
- **Important symbols/config:** `EventFilter::init()` maps `EventCategory` flags to `QEvent::Type` list; `matchesType`; `formatObject`; `operator<<(QDebug, formatQObject)`; `eventFilter()` logging switch with focus/mouse contextual extras.
- **Dependencies:** QtCore event/object/debug APIs, optional Qt Widgets (`QApplication`, `QWidget`) and Qt GUI (`QGuiApplication`, `QWindow`) via compile-time guards.
- **Integration role:** Installable on app/object trees to observe runtime input/focus/paint/state traffic.
- **Risks:** High event volume impacts performance/log readability; static counter `n` not synchronized; default ctor uses wide bitmask (`0xFFFFFFF`) beyond declared `AllEvents`.
- **Study notes:** Returns `false` unconditionally, so it observes events but does not consume them.

## `sources/desktop/qtbase/tests/manual/diaglib/eventfilter.h`
- **Purpose:** API for event/object filtering and object formatter helper.
- **Important symbols/config:** `EventCategory`/`EventCategories` flags, `ObjectType`/`ObjectTypes` flags, constructors, `setObjectTypes`, static `formatObject`, `formatQObject` wrapper struct, `Q_DECLARE_OPERATORS_FOR_FLAGS`.
- **Dependencies:** QtCore (`QObject`, `QEvent`, `QList`, flags macros), forward-declared `QDebug`.
- **Integration role:** Defines tunable filter surface used by tests/apps and by other diaglib pieces (`formatQObject` reuse).
- **Risks:** Flag values and `AllEvents` are manual constants; maintenance needed when Qt adds new event types.
- **Study notes:** `formatQObject` is a lightweight adapter for stream logging across the library.

## `sources/desktop/qtbase/tests/manual/diaglib/glinfo.cpp`
- **Purpose:** Retrieve OpenGL vendor/renderer info from a Qt OpenGL-backed object.
- **Important symbols/config:** `getGlString`, internal `glInfo(QOpenGLContext*)`, exported `glInfo(const QObject*)` handling `QOpenGLWindow` and `QOpenGLWidget`.
- **Dependencies:** Qt OpenGL context/functions, OpenGL enums (`GL_VENDOR`, `GL_RENDERER`), QObject type checks/casts.
- **Integration role:** Quick capability probe for graphics backend diagnostics.
- **Risks:** Requires valid/current context behavior for meaningful `glGetString`; returns empty for unsupported object types or unavailable context.
- **Study notes:** Output is intentionally minimal (vendor + renderer), not a full GL capability dump.

## `sources/desktop/qtbase/tests/manual/diaglib/glinfo.h`
- **Purpose:** Declaration of OpenGL info helper.
- **Important symbols/config:** `QString glInfo(const QObject *o);` in `QtDiag`.
- **Dependencies:** QtCore forward declarations only.
- **Integration role:** Small API boundary; compiled only when OpenGL support is enabled in `diaglib.pri`.
- **Risks:** Call-site must pass compatible object types (`QOpenGLWidget`/`QOpenGLWindow`) for non-empty output.
- **Study notes:** Keep usage guarded by OpenGL module availability.

## `sources/desktop/qtbase/tests/manual/diaglib/logwidget.cpp`
- **Purpose:** `QPlainTextEdit`-backed global Qt message sink with formatting (line numbers, type labels, indentation) and stderr mirroring.
- **Important symbols/config:** static globals (`m_instance`, `m_indent`, toggles), `startupMessage()`, `install()/uninstall()` via `qInstallMessageHandler`, internal `messageHandler`.
- **Dependencies:** QtCore logging/application metadata, QtGui/QApplication for platform/style names, C++ iostreams for console output.
- **Integration role:** Centralizes runtime logs in UI during manual diagnostics; supports function-scope indentation via `LogFunctionGuard`.
- **Risks:** Global message handler is process-wide and can conflict with other handlers; static state is not thread-safe; `messageTypes().at(type)` assumes expected enum indexing.
- **Study notes:** `install()` emits startup context via `qInfo`, useful as session header in captured logs.

## `sources/desktop/qtbase/tests/manual/diaglib/logwidget.h`
- **Purpose:** Declares `LogWidget` and inline RAII tracer `LogFunctionGuard`.
- **Important symbols/config:** Singleton access (`instance()`), handler lifecycle (`install`/`uninstall`), formatting controls (indent, line numbering, message type), slot `appendText`; inline guard logs `>`/`<` and adjusts indent.
- **Dependencies:** Qt Widgets (`QPlainTextEdit`) and Qt debug logging (`qDebug` usage in inline guard).
- **Integration role:** UI logging component plus scoped call-trace utility for manual debugging sessions.
- **Risks:** Singleton pointer lifetime discipline required; indent can become inconsistent if used across threads or mismatched scope behavior.
- **Study notes:** Guard is cheap and intended for temporary instrumentation in hot code paths.

## `sources/desktop/qtbase/tests/manual/diaglib/nativewindowdump.cpp`
- **Purpose:** Non-Windows fallback/native-interface bridge for dumping native window hierarchy.
- **Important symbols/config:** `dumpNativeWindows(WId)` invokes `"dumpNativeWindows"` on `QPlatformNativeInterface` via `QMetaObject::invokeMethod`; `dumpNativeQtTopLevels()` currently empty.
- **Dependencies:** Qt GUI app/platform-native interface (`qpa`), meta-object invocation, debug logging.
- **Integration role:** Provides platform abstraction point where backend may expose a native dump implementation.
- **Risks:** String-based reflective call can silently fail (missing method/backend support); top-level Qt dump function is a no-op outside Windows implementation.
- **Study notes:** Behavior is backend-dependent; validate output presence per platform plugin.

## `sources/desktop/qtbase/tests/manual/diaglib/nativewindowdump.h`
- **Purpose:** Declaration of native-window dump helpers.
- **Important symbols/config:** `dumpNativeWindows(WId root = 0)` and `dumpNativeQtTopLevels()`.
- **Dependencies:** Qt window ID type (`WId`).
- **Integration role:** Shared API implemented differently on Windows vs other platforms.
- **Risks:** Same API name, very different capability by platform; callers should not assume parity.
- **Study notes:** Default `root=0` means “use desktop/root window” in implementations.

## `sources/desktop/qtbase/tests/manual/diaglib/nativewindowdump_win.cpp`
- **Purpose:** Windows-specific exhaustive native window tree dumper with geometry/style/class/module details.
- **Important symbols/config:** `DumpContext`; geometry helpers from `RECT`; `formatNativeWindow`; recursive enumeration via `EnumChildWindows`; `findQtTopLevels`; exported `dumpNativeWindows`/`dumpNativeQtTopLevels`.
- **Dependencies:** Win32 APIs (`GetWindowRect`, `GetClassName`, `GetWindowLongPtr`, etc.), QtCore streams/containers, shared helpers (`indentStream` from `qwindowdump.h`).
- **Integration role:** Deep native-side visibility when Qt abstractions are insufficient, especially z-order/style diagnostics on Windows.
- **Risks:** Platform-locked and verbose; expensive on large window trees; class-name heuristic (`wcsstr(..., L"Qt")`) may over/under-match Qt windows.
- **Study notes:** Includes both hierarchical and z-order recursion strategies (one active, one reference implementation).

## `sources/desktop/qtbase/tests/manual/diaglib/qwidgetdump.cpp`
- **Purpose:** Dumps QWidget hierarchy with visibility, mapping/native IDs, window state/flags, geometry, DPI/DPR, and optional size constraints.
- **Important symbols/config:** `qtWidgetClasses` baseline list; `isQtWidget`/`formatWidgetClass`; recursive `dumpWidgetRecursion`; exported `dumpAllWidgets(FormatWindowOptions, root)`.
- **Dependencies:** Qt Widgets (`QApplication`, `QWidget`), Qt GUI (`QWindow`, `QScreen`), helpers from `qwindowdump` (`indentStream`, `formatRect`, `formatWindow`, `formatWindowFlags`).
- **Integration role:** Widget-layer structural introspection complementing `dumpAllWindows`.
- **Risks:** Hardcoded Qt class list may lag framework evolution; recursion over all child widgets can generate very large logs; relies on runtime object hierarchy consistency.
- **Study notes:** If widget has a `windowHandle()`, it emits paired `QWindow` details for cross-layer correlation.

## `sources/desktop/qtbase/tests/manual/diaglib/qwidgetdump.h`
- **Purpose:** Declaration for QWidget hierarchy dump API.
- **Important symbols/config:** `dumpAllWidgets(FormatWindowOptions options = {}, const QWidget *root = nullptr)`.
- **Dependencies:** Reuses `FormatWindowOptions` from `qwindowdump.h`.
- **Integration role:** Bridges widget dumping to shared window-format options.
- **Risks:** Option semantics are inherited from window dump code; not all flags may be equally meaningful for widgets.
- **Study notes:** `root == nullptr` means dump all top-level widgets.

## `sources/desktop/qtbase/tests/manual/diaglib/qwindowdump.cpp`
- **Purpose:** Core formatter/dumper for `QWindow` trees and shared formatting helpers used by other diaglib components.
- **Important symbols/config:** `indentStream`, `formatObject`, `formatRect`, `formatWindowFlags`, `formatWindow`, recursive `dumpWindowRecursion`, exported `dumpAllWindows`.
- **Dependencies:** Qt GUI window/screen APIs, QtCore streams/debug/metaobject, Qt private headers (`qwindow_p.h`, `qhighdpiscaling_p.h`, `qplatformwindow.h`).
- **Integration role:** Canonical window-state text serialization for diagnostics; reused by widget/native dump modules.
- **Risks:** Private header usage is ABI/source-fragile across Qt versions; output format is diagnostic, not stable machine contract.
- **Study notes:** High-DPI reporting is conditional on `QHighDpiScaling::isActive()`.

## `sources/desktop/qtbase/tests/manual/diaglib/qwindowdump.h`
- **Purpose:** Public declarations for window formatting/dumping and option flags.
- **Important symbols/config:** `FormatWindowOption` enum (`DontPrintWindowFlags`, `PrintSizeConstraints`), `Q_DECLARE_FLAGS`, helper function declarations, `dumpAllWindows`.
- **Dependencies:** Qt namespace/window flag types and forward declarations.
- **Integration role:** Shared utility API surface consumed by widget/native dump code.
- **Risks:** Option enum is small/manual; future format knobs require coordinated updates in all dump callers.
- **Study notes:** This header is the common “formatting contract” across diaglib dump utilities.

## `sources/desktop/qtbase/tests/manual/diaglib/textdump.cpp`
- **Purpose:** Unicode text introspection utility that prints per-character metadata and generates ASCII-safe reconstruction code.
- **Important symbols/config:** Large `EnumLookup` tables (special chars, category, script, direction, decomposition, joining type, unicode version); `FormattingContext` change-tracking; `formatCharacter`; exported `dumpText` and `dumpTextAsCode`.
- **Dependencies:** QtCore `QChar`, `QString`, `QTextStream`; enum values from Qt Unicode metadata APIs.
- **Integration role:** Diagnoses complex/non-Latin text issues in rendering/input pipelines and helps reproduce strings in source code.
- **Risks:** Iterates UTF-16 code units (`QChar`) rather than Unicode scalar values, so surrogate pairs are split across lines; enum tables can become incomplete as Unicode/Qt evolve (`<unknown>` fallback).
- **Study notes:** Context-diff output intentionally suppresses repeated fields, making transitions in script/category/direction easier to spot.

## `sources/desktop/qtbase/tests/manual/diaglib/textdump.h`
- **Purpose:** Declarations for text diagnostic helpers.
- **Important symbols/config:** `QString dumpText(const QString&)`; `QString dumpTextAsCode(const QString&)`.
- **Dependencies:** QtCore forward declaration of `QString`.
- **Integration role:** Minimal API for pulling text-analysis and reproduction snippets into tests/manual tools.
- **Risks:** Callers may misinterpret per-`QChar` output as per-codepoint semantics.
- **Study notes:** Use `dumpTextAsCode` when reproducing problematic strings in ASCII-only source contexts.

