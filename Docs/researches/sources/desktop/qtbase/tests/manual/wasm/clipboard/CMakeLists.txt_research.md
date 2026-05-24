# Research: sources/desktop/qtbase/tests/manual/wasm/clipboard/CMakeLists.txt

Source group: `group-017340-47534c3123a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/qtbase/tests/manual/wasm/clipboard/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/wasm/clipboard/CMakeLists.txt)
- Purpose: Defines the Qt manual test target `clipboard` for the WASM clipboard test app.
- Important symbols/configuration: `qt_internal_add_manual_test(clipboard ...)`, `NO_PCH_SOURCES main.cpp` (needed because `main.cpp`/this target relies on `#undef QT_NO_FOREACH` behavior elsewhere), resource packaging via `qt_internal_add_resource` with `/data/qticon64.png`.
- Dependencies: `Qt::Core`, `Qt::Gui`, `Qt::Widgets`, `uic` autogen.
- Integration role: Primary CMake build entry for this manual test under `tests/manual/wasm/clipboard`.
- Risks: `Qt::Widgets` is linked both in main target and in conditional `qt_internal_extend_target`; likely harmless but redundant.
- Study notes: Coexists with qmake (`clipboard.pro`), indicating dual build-system support during transition.

## [sources/desktop/qtbase/tests/manual/wasm/clipboard/README](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/wasm/clipboard/README)
- Purpose: One-line scope statement for the app.
- Important symbols/configuration: States desktop + browser(WebAssembly) clipboard interoperability testing.
- Dependencies: Conceptual dependency on both Qt desktop clipboard stack and browser clipboard path.
- Integration role: Human orientation for why this manual test exists.
- Risks: Very minimal detail; no run/build instructions.
- Study notes: Confirms this is a cross-environment behavior test, not a unit/integration automated test.

## [sources/desktop/qtbase/tests/manual/wasm/clipboard/clipboard.pro](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/wasm/clipboard/clipboard.pro)
- Purpose: qmake project definition for the same manual test.
- Important symbols/configuration: `QT += core gui`, conditional `QT += widgets` for Qt5+, `CONFIG += c++11`, forms/resources wiring (`mainwindow.ui`, `data.qrc`), platform install paths.
- Dependencies: Qt Core/Gui/Widgets, qmake build flow, uic/rcc via qmake defaults.
- Integration role: Legacy/parallel build path to CMake version.
- Risks: C++11 pin may be outdated versus broader qtbase defaults; dual build files can drift.
- Study notes: Useful for understanding intended sources/resources independent of CMake internals.

## [sources/desktop/qtbase/tests/manual/wasm/clipboard/data.qrc](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/wasm/clipboard/data.qrc)
- Purpose: Registers embedded test asset(s).
- Important symbols/configuration: `<qresource prefix="/">` with `data/qticon64.png`.
- Dependencies: Qt resource system (rcc), consumed by UI HTML (`:/data/qticon64.png`).
- Integration role: Supplies deterministic image content for clipboard/html tests.
- Risks: Missing/renamed PNG would break initial rich-text content rendering.
- Study notes: Resource prefix aligns with UI reference path.

## [sources/desktop/qtbase/tests/manual/wasm/clipboard/main.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/wasm/clipboard/main.cpp)
- Purpose: Standard Qt Widgets app bootstrap.
- Important symbols/configuration: `QApplication`, `MainWindow`, `a.exec()`.
- Dependencies: `mainwindow.h`, Qt Widgets event loop.
- Integration role: Entry point connecting build target to interactive manual UI.
- Risks: None notable; conventional.
- Study notes: No CLI/config parsing; behavior entirely UI-driven.

## [sources/desktop/qtbase/tests/manual/wasm/clipboard/mainwindow.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/wasm/clipboard/mainwindow.cpp)
- Purpose: Implements manual clipboard/drop test behaviors for text, HTML, image, and binary payloads across desktop/WASM.
- Important symbols/configuration: `#undef QT_NO_FOREACH` for legacy `foreach`; `QClipboard::dataChanged` logger; WASM detection via `navigator.clipboard.readText`; slots (`on_setTextButton_clicked`, `on_paste*`, `on_copyBinaryButton_clicked`); drag/drop handlers; Ctrl+V event filter on `imageLabel`.
- Dependencies: Qt Widgets/Gui/Core (`QClipboard`, `QMimeData`, `QImage`, `QPainter`, drag/drop classes, hashing), optional Emscripten headers under `Q_OS_WASM`.
- Integration role: Core behavior engine for the manual test UI, validates MIME-format handling and browser/desktop clipboard interactions.
- Risks: Reads full dropped files into memory to compute SHA1 (`file.readAll()`), which can be heavy for large files; binary/status messages concatenate raw `QByteArray` into UI strings (non-printable data readability issues); includes like `QImageReader`, `QMimeDatabase`, `QFileInfo`, some Emscripten headers appear unused in this snippet (maintenance noise).
- Study notes: `on_comboBox_textActivated` encodes image to selected format in memory but finally calls `setImage(image)` (clipboard receives image object, not encoded bytes), so this mainly probes image-generation path rather than format-specific binary transfer.

## [sources/desktop/qtbase/tests/manual/wasm/clipboard/mainwindow.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/wasm/clipboard/mainwindow.h)
- Purpose: Declares `MainWindow` UI controller and event overrides.
- Important symbols/configuration: Qt auto-connect slot signatures, `eventFilter` override, drag/drop overrides, members `QImage image`, `QClipboard *clipboard`, `Ui::MainWindow *ui`.
- Dependencies: `QMainWindow` and types implied by slot/override usage.
- Integration role: Contract between UI (`.ui`) and implementation (`mainwindow.cpp`).
- Risks: Header relies on transitive includes for some types in practice; usually works in Qt projects but can increase fragility if include order changes.
- Study notes: Slot naming follows Qt Designer auto-connection convention (`on_<object>_<signal>`).

## [sources/desktop/qtbase/tests/manual/wasm/clipboard/mainwindow.ui](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/wasm/clipboard/mainwindow.ui)
- Purpose: Designer-defined interface for manual clipboard exercises.
- Important symbols/configuration: Buttons for set/paste text/html/image/data, format `QComboBox` (`PNG/JPG/BMP/NAN`), `textEdit` with seeded rich HTML and embedded resource image, `textEdit_2` log pane, `imageLabel` drop/paste target, status label.
- Dependencies: Qt Widgets Designer/uic; resource path `:/data/qticon64.png`.
- Integration role: Drives which auto-connected slots are expected in `MainWindow`, and provides controlled sample content for clipboard testing.
- Risks: `NAN` combo option may intentionally provoke unsupported-format behavior but can confuse baseline testing if not documented.
- Study notes: `QTextBrowser` is set `readOnly=false`, enabling both editable and rich-content scenarios in one widget.

