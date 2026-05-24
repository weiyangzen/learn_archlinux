# Research: sources/desktop/qtbase/tests/manual/wasm/localfiles/CMakeLists.txt

Source group: `group-017352-51713c260973`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/wasm/localfiles/CMakeLists.txt`
- **Purpose:** Defines the Qt CMake build target for the manual WebAssembly local-files test app `localfiles`.
- **Important symbols/config:** `qt_internal_add_manual_test(localfiles ...)` marks it as a manual test; links `Qt::Core`, `Qt::Gui`, `Qt::Widgets`; single source `main.cpp`.
- **Dependencies:** Qt internal CMake API (`qt_internal_add_manual_test`) and Widgets stack.
- **Integration role:** CMake-side entry for building/running this manual test in Qt’s wasm manual test suite.
- **Risks:** Uses Qt-internal CMake macro, so portability outside Qt’s own build environment is limited.
- **Study notes:** Compare with `.pro` file for build-system parity; behavior is implemented entirely in `main.cpp`.

### `sources/desktop/qtbase/tests/manual/wasm/localfiles/localfiles.pro`
- **Purpose:** qmake project definition for the same manual test app (`localfiles`).
- **Important symbols/config:** `TEMPLATE = app`, `TARGET = localfiles`, `QT += core gui widgets`, `SOURCES += main.cpp`, custom `OBJECTS_DIR`/`MOC_DIR`.
- **Dependencies:** qmake toolchain plus Qt Core/Gui/Widgets modules.
- **Integration role:** Legacy/alternative build path mirroring the CMake target for environments still using qmake.
- **Risks:** Potential drift versus CMake config over time (module list, sources, flags) if one side is edited without the other.
- **Study notes:** Directory overrides (`.obj`, `.moc`) are useful when checking generated artifacts and moc behavior.

### `sources/desktop/qtbase/tests/manual/wasm/localfiles/main.cpp`
- **Purpose:** Manual GUI test for wasm local file workflows: drag-and-drop, open/save via `QFileDialog`, and fallback content APIs.
- **Important symbols/config:**
  - `DropZone : QLabel` with drag/drop handlers (`dragEnterEvent`, `dragLeaveEvent`, `dropEvent`) and `filesDropped` signal.
  - `AppWindow : QObject` orchestrates UI and file operations.
  - Emscripten bridge: `emscripten::val::global("window")`, cached `showOpenFilePicker` / `showSaveFilePicker`.
  - Mode toggles: local file APIs checkbox, standard `QFileDialog` checkbox, `exec()` vs `open()` checkbox.
  - File ops: `QFileDialog::getOpenFileContent`, `QFileDialog::saveFileContent`, plus direct `QFile` read/write.
  - Post-load hash path: `QCryptographicHash::Sha256` computed after `QTimer::singleShot(100, ...)`.
  - MOC integration: `Q_OBJECT` in two classes and `#include "main.moc"`.
- **Dependencies:** Qt Widgets, Qt Core I/O and hashing, emscripten headers/APIs, browser File System Access API availability.
- **Integration role:** Behavior probe for wasm file handling paths and browser API interplay; useful for manual regression checks of Qt wasm file dialogs and dropped file URL handling.
- **Risks:**
  - Toggle coupling is non-obvious: `onUseStandardFileDialogCheckboxToggled` sets local-file-API checkbox to the same value, which can confuse test intent.
  - Non-local dropped URLs are passed directly to `QFile`; unsupported schemes can fail with generic errors.
  - `exec()` usage in wasm may behave differently than desktop event-loop assumptions.
  - Save via `saveFileContent` has limited completion feedback (`onFileSaved` exists but is not wired to that path).
- **Study notes:**
  - Good matrix to test manually: standard dialog on/off × exec/open × local file APIs available/unavailable × dropped `file://` vs non-`file://`.
  - Debug logging is extensive around URL decomposition and file metadata, making this file useful for diagnosing wasm URL/path translation issues.

