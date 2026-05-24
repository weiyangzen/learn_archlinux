# Research: sources/desktop/qtbase/tests/manual/hybridui/CMakeLists.txt

Source group: `group-017196-1f5dea035660`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/hybridui/CMakeLists.txt`

- **Purpose**: Defines a Qt manual test executable `hybridui` for validating hybrid UI behavior (Qt windows + native windows).
- **Important config/symbols**:
  - `qt_internal_add_manual_test(hybridui ...)` builds the test with `main.cpp`.
  - Links `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets` (notably private GUI API usage is expected in test code).
  - `qt_internal_extend_target(... CONDITION WIN32 ... app.manifest)` attaches Windows manifest only on Win32.
  - `if(APPLE) enable_language(OBJCXX)` + force `main.cpp` to `OBJCXX` for Objective-C++ sections.
  - Includes shared helper `../../shared/nativewindow.cmake` and links `nativewindow`.
- **Dependencies**: Qt build internals/macros, Qt Gui/Widgets/private APIs, shared `nativewindow` helper target, platform toolchains (ObjC++ on Apple).
- **Integration role**: Build-system glue that enables platform-specific behavior needed by `main.cpp` (Windows manifest + macOS ObjC++ compilation + native window helper).
- **Risks**:
  - Relative include to shared CMake can break if test tree moves.
  - Dependence on `Qt::GuiPrivate` can be fragile across internal API changes.
  - ObjC++ compile mode on Apple can surface mixed-language build issues.
- **Study notes**: This file is the portability switchboard; most runtime behavior is in `main.cpp`, but successful cross-platform execution depends on these conditional build settings.

## `sources/desktop/qtbase/tests/manual/hybridui/app.manifest`

- **Purpose**: Windows application manifest declaring OS compatibility for the manual test binary.
- **Important config/symbols**:
  - `<supportedOS Id="{8e0f7a12-bfb3-4fe8-b9a5-48fd50a15a9a}" />` indicates Windows 10/11 support.
- **Dependencies**: Consumed by Windows loader when embedded via CMake on Win32.
- **Integration role**: Ensures the test process is recognized with modern Windows compatibility context, reducing legacy compatibility shims during native-window interop testing.
- **Risks**:
  - Manifest is minimal; no DPI-awareness or other execution-level flags are declared here.
  - Only applied on Win32 path; behavior differences vs other platforms are expected.
- **Study notes**: For hybrid UI tests, manifest settings can affect windowing behavior subtly on Windows; this file is a likely first check when platform-specific anomalies appear.

## `sources/desktop/qtbase/tests/manual/hybridui/main.cpp`

- **Purpose**: Interactive/manual harness to test reparenting and visibility behavior of a Qt `QWindow` (`TestWindow`) across Qt and native parent windows.
- **Important symbols/configuration**:
  - Geometry constants: `TEST_WINDOW_SIZE`, `WINDOW_PADDING`, `CHILD_WINDOW_POS`, `CHILD_WINDOW_SIZE`, `PARENT_WINDOW_SIZE`.
  - `ColorWindow : QRasterWindow`: paints solid/gradient background.
  - `TestWindow : ColorWindow`: overlays runtime diagnostics (geometry, embedded state, parent pointer) and updates on move.
  - `TopLevel : ColorWindow`: creates two child windows:
    - Qt child (`ColorWindow`)
    - Native child via `NativeWindow` + `QWindow::fromWinId`.
  - `NativeWindowWithChildren : NativeWindow`: wraps native window as foreign Qt window and attaches a Qt child.
  - `ControlWidget : QWidget`:
    - Creates two Qt top-level parents (`m_qtWindowA/B`) and one native top-level (`m_nativeWindow`).
    - Optional macOS content-view target (`NSWindow contentView` path).
    - UI controls for parent target and reparent mechanism (`fromWinId` vs `winId`/native API path).
    - `onParentChanged()` implements reparenting logic, including macOS ObjC view hierarchy operations.
  - `main()` runs `QApplication` and shows `ControlWidget`.
- **Dependencies**:
  - Qt GUI/Widgets (`QApplication`, `QWindow`, `QRasterWindow`, layouts, button groups, etc.).
  - Qt platform/private window handle access (`qplatformwindow.h`, `handle()->isEmbedded()`).
  - Shared `nativewindow.h` abstraction from test infrastructure.
  - macOS AppKit (`NSView`, `NSWindow`) under `Q_OS_MACOS`.
- **Integration role**: Core manual validation surface for cross-API parent/child window behavior; exercises both Qt-managed and native-managed embedding paths, including platform-specific edge cases.
- **Risks / weak points**:
  - Uses private API (`handle()`/`QPlatformWindow`), so internal Qt changes may break diagnostics.
  - Lifetime/ownership complexity around `QWindow::fromWinId` wrappers and native handles.
  - Multiple inline `FIXME` notes indicate known behavior ambiguity (ordering sensitivity, geometry after reparent, focus stealing on macOS).
  - macOS native reparent branch bypasses Qt parent-change signaling (“no QWSI parent change events”), so state drift is possible.
  - Manual test only; no automated assertions to catch regressions.
- **Study notes**:
  - Best read path: `ControlWidget` ctor -> `setupControls()` -> `onParentChanged()` for behavior flow.
  - The ID mapping in `m_parentGroup` is effectively the test matrix.
  - Compare `setParent()` path vs native API path to understand where Qt abstractions end and platform behavior begins.

