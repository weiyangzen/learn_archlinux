# Research: sources/desktop/qtbase/tests/manual/embeddedwindows/CMakeLists.txt

Source group: `group-017091-94812e802b73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/embeddedwindows/CMakeLists.txt`

**Purpose**
- Declares a Qt manual test target `embeddedwindows` for experimenting with embedded/child windows behavior.

**Important symbols/configuration**
- `qt_internal_add_manual_test(embeddedwindows ...)`: creates manual (non-auto) test executable from `main.cpp`.
- `LIBRARIES Qt::Gui`: links only GUI module, no Qt Widgets.
- `GUI`: marks as GUI app (platform-specific subsystem behavior).
- `qt_internal_extend_target(... CONDITION WIN32 SOURCES app.manifest)`: attaches Windows manifest only on Win32 builds.
- `include(../../shared/nativewindow.cmake)` + `target_link_libraries(... nativewindow)`: injects helper support for native/foreign window interop.

**Dependencies**
- Qt internal CMake APIs (`qt_internal_add_manual_test`, `qt_internal_extend_target`).
- `Qt::Gui`.
- Shared local CMake module `../../shared/nativewindow.cmake` providing `nativewindow` target.

**Integration role**
- Build glue connecting the manual test source with optional Windows manifest metadata and shared native window abstraction used by `main.cpp`.

**Risks**
- Uses internal Qt build macros; portability outside Qt’s own build system is low.
- Relative include path to shared CMake module is fragile if test tree moves.

**Study notes**
- Confirm what `nativewindow.cmake` defines (`HAVE_NATIVE_WINDOW`, platform guards, link artifacts) since runtime branches depend on it.

---

## `sources/desktop/qtbase/tests/manual/embeddedwindows/app.manifest`

**Purpose**
- Windows application manifest declaring OS compatibility support for Windows 10/11.

**Important symbols/configuration**
- `<supportedOS Id="{8e0f7a12-bfb3-4fe8-b9a5-48fd50a15a9a}" />`: compatibility GUID used for modern Windows version awareness.
- Namespaces: `asm.v1` + `compatibility.v1`.

**Dependencies**
- Consumed by Windows loader/toolchain when embedded via CMake on `WIN32`.

**Integration role**
- Prevents legacy compatibility heuristics and ensures expected Windows behavior during manual embedding/windowing tests.

**Risks**
- Manifest only compiled on Win32 path; behavior differences may appear between Windows and non-Windows test runs.
- If GUIDs or manifest structure are altered incorrectly, version-detection/compat behavior can regress.

**Study notes**
- Useful to correlate with any test behavior that differs only on Windows due to subsystem/compat mode changes.

---

## `sources/desktop/qtbase/tests/manual/embeddedwindows/main.cpp`

**Purpose**
- Manual visual/runtime test for embedding combinations of Qt windows and native foreign windows, including masked and translucent cases.

**Important symbols/configuration**
- `TestWindow : QRasterWindow`: custom raster-rendered window class.
- Event overrides:
  - `mousePressEvent` / `mouseReleaseEvent`: toggles pressed state and repaints.
  - `paintEvent`: paints full rect; applies `mask()` clipping when present; uses gradient/brush swap on press.
- Transparency setup:
  - Explicit `QSurfaceFormat::setAlphaBufferSize(8)` for translucent child to avoid platform defaults lacking alpha.
- Foreign window interop:
  - `QWindow::fromWinId(...)` wraps native handles.
  - Guarded by `#if defined(HAVE_NATIVE_WINDOW)` from shared nativewindow support.
- Geometry/mask scenarios:
  - Opaque child Qt window.
  - Elliptically masked Qt child.
  - Transparent Qt child.
  - Foreign/native child and masked foreign child.
  - Foreign parent containing Qt child.

**Dependencies**
- Qt GUI stack: `QGuiApplication`, `QRasterWindow`, `QPainter`, `QWindow`, `QSurfaceFormat`, `QRegion`, gradients/colors.
- `"nativewindow.h"` abstraction (likely platform-specific handle creation).
- Compile-time macro `HAVE_NATIVE_WINDOW`.

**Integration role**
- Exercises compositor/clipping/input behavior across mixed window hierarchies to manually validate platform plugin behavior (especially embedding, masks, alpha, and foreign-window parenting).

**Risks**
- Manual test: no assertions, relies on human observation.
- Memory ownership is mostly parent-driven, but raw `new` pointers could obscure lifecycle during future edits.
- `fromWinId` can fail silently aside from null check; partial scenario execution possible.
- Behavior may vary by platform backend/compositor and alpha support.

**Study notes**
- Focus validation on:
  1. Mask clipping correctness in both Qt and foreign windows.
  2. Alpha blending of translucent child over parent.
  3. Input/repaint transitions on press/release.
  4. Parenting interactions when Qt child is under a foreign parent window.
- If extending, consider lightweight logging around each scenario branch to make partial-failure diagnosis easier.

