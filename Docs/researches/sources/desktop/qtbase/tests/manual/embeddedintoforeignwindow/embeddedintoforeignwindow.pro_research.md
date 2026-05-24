# Research: sources/desktop/qtbase/tests/manual/embeddedintoforeignwindow/embeddedintoforeignwindow.pro

Source group: `group-017090-3595def3bfee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/embeddedintoforeignwindow/CMakeLists.txt`
- **Purpose:** Defines the `embeddedintoforeignwindow` manual Qt test binary and conditionally extends it per platform/features.
- **Important symbols/config:** `qt_internal_add_manual_test`, `qt_internal_extend_target`, `QT_DIAG_LIB`, `NO_PCH_SOURCES` for `itemwindow.cpp` (needed because it `#undef`s `QT_NO_FOREACH`).
- **Dependencies:** Core sources in this folder plus `../diaglib/*`; links `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`; Windows adds `user32`; optional `Qt::WidgetsPrivate`, `Qt::OpenGL`, `Qt::OpenGLWidgets`.
- **Integration role:** Build-system entry that wires this manual test to shared diagnostic helpers and platform-specific native-window dumping.
- **Risks:** Private Qt modules (`*Private`) increase fragility across Qt internals; feature-gated source sets can diverge in behavior between build configurations.
- **Study notes:** Compare with `diaglib` sources to understand runtime diagnostics and how `QT_FEATURE_widgets/opengl` alter tooling visibility.

### `sources/desktop/qtbase/tests/manual/embeddedintoforeignwindow/embeddedintoforeignwindow.pro`
- **Purpose:** Legacy qmake project definition for the same manual test app.
- **Important symbols/config:** `TEMPLATE = app`, `QT += gui-private`, `CONFIG += cmdline c++11`, includes `../diaglib/diaglib.pri`.
- **Dependencies:** `main.cpp`, `itemwindow.cpp`, `itemwindow.h`, and whatever `diaglib.pri` injects.
- **Integration role:** Backward-compatible build path parallel to CMake for environments still using qmake.
- **Risks:** Potential drift between `.pro` and CMake target contents/options over time.
- **Study notes:** Check `diaglib.pri` vs CMake diaglib inclusion for parity gaps.

### `sources/desktop/qtbase/tests/manual/embeddedintoforeignwindow/itemwindow.cpp`
- **Purpose:** Implements primitive drawing and input behavior for custom `Item` UI elements rendered in `QRasterWindow`.
- **Important symbols/config:** `TextItem::paint`, `ButtonItem::mouseEvent`, `ButtonItem::keyEvent`, `ItemWindow::paintEvent`; uses legacy `foreach`.
- **Dependencies:** `QPainter`, `QPaintEvent`, `QTextOption`, input event classes.
- **Integration role:** Runtime rendering/input core for the embedded test window controls (title text, buttons).
- **Risks:** Hit-testing uses `mouseEvent->pos()` directly against item rects (assumes consistent local coordinates); legacy `Q_FOREACH` path requires compile-time compatibility handling.
- **Study notes:** Event propagation behavior depends on `itemwindow.h` macro-generated handlers; verify accepted-event semantics across multiple items.

### `sources/desktop/qtbase/tests/manual/embeddedintoforeignwindow/itemwindow.h`
- **Purpose:** Declares a minimal item system (`Item`, `TextItem`, `ButtonItem`) plus `ItemWindow` container on `QRasterWindow`.
- **Important symbols/config:** `PROPAGATE_EVENT` macro (forwards mouse/key events to all items), `addItem`, `setBackground`, `ButtonItem::clicked`, `setShortcut(int)`.
- **Dependencies:** `QObject`, `QRasterWindow`, `QKeySequence`, event/painter forward usage from implementation.
- **Integration role:** Defines lightweight non-Widgets UI abstraction used by `main.cpp` test harness.
- **Risks:** `addItem` stores raw `Item*` with no explicit ownership policy; items without QObject parent can leak. Event fan-out sends each event to all items, so overlapping/ordering conflicts are possible.
- **Study notes:** The `const auto copy = m_items;` in macro hints mutation-safety concerns during dispatch; worth validating whether handlers can alter `m_items`.

### `sources/desktop/qtbase/tests/manual/embeddedintoforeignwindow/main.cpp`
- **Purpose:** Manual test app that embeds a Qt `QWindow` into a foreign/native window ID and provides diagnostic UI/actions.
- **Important symbols/config:**
  - CLI: positional `[windows]`, options `--mouse-events`, `--keyboard-events`, `--state-events`, `-s`.
  - Windows helpers: `registerWindowClass`, `createNativeWindow`, `show/setFocus/destroy`.
  - Test UI: `EmbeddedTestWindow` with buttons (`Map to global`, `Dump Wins`, `Quit`).
  - Diagnostics: `QtDiag::EventFilter`, `QtDiag::dumpAllWindows`.
- **Dependencies:** Qt GUI/Core + private QPA API on Windows, `diaglib` (`eventfilter.h`, `qwindowdump.h`), native Win32 APIs.
- **Integration role:** Orchestrates foreign-window acquisition (`QWindow::fromWinId`), child embedding, optional event tracing, and lifecycle cleanup.
- **Risks:** Non-Windows path is partially unimplemented for auto-created test window; `-s` option is parsed but not acted on here; ownership of first `TextItem` lacks explicit parent and may leak.
- **Study notes:** Key behavior to verify is input/focus routing when embedded (`SetFocus` call, `mapToGlobal` output, event filter traces) across platforms/window managers.

