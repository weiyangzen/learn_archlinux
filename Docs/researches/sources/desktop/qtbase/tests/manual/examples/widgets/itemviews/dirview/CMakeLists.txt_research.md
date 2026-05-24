# Research: sources/desktop/qtbase/tests/manual/examples/widgets/itemviews/dirview/CMakeLists.txt

Source group: `group-017118-3c01d7c42262`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/examples/widgets/itemviews/dirview/CMakeLists.txt`

**Purpose**
- Defines the CMake build/install for the `dirview` manual example in Qt Widgets itemviews.

**Important symbols / configuration**
- `cmake_minimum_required(VERSION 3.16)`, `project(dirview LANGUAGES CXX)`.
- `INSTALL_EXAMPLESDIR` default fallback to `"examples"` if not pre-defined.
- `INSTALL_EXAMPLEDIR` set to `.../widgets/itemviews/dirview`.
- `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`.
- `qt_standard_project_setup()` applies standard Qt CMake defaults.
- `qt_add_executable(dirview main.cpp)`.
- Target properties:
  - `WIN32_EXECUTABLE TRUE`
  - `MACOSX_BUNDLE TRUE`
- Links `Qt6::Core`, `Qt6::Gui`, `Qt6::Widgets`.
- Installs runtime/bundle/library artifacts into example install dir.

**Dependencies**
- CMake + Qt6 CMake API.
- Qt modules: Core, Gui, Widgets.

**Integration role**
- Modern Qt6 build path for this example; coexists with qmake `.pro` for legacy/alternate build systems.

**Risks / caveats**
- If `INSTALL_EXAMPLESDIR` is overridden incorrectly, install layout diverges from expected Qt examples tree.
- Example assumes Qt6 package discovery works in environment.

**Study notes**
- Good reference for minimal Qt Widgets example packaging in CMake, including cross-platform executable/bundle handling.

---

### `sources/desktop/qtbase/tests/manual/examples/widgets/itemviews/dirview/dirview.pro`

**Purpose**
- qmake project definition for the same `dirview` example (legacy/non-CMake flow).

**Important symbols / configuration**
- `QT += widgets` enables Widgets module.
- `requires(qtConfig(treeview))` gates build on `treeview` feature availability.
- `SOURCES = main.cpp`.
- Install target path: `$$[QT_INSTALL_EXAMPLES]/widgets/itemviews/dirview`.

**Dependencies**
- qmake toolchain.
- Qt Widgets, plus feature config that satisfies `treeview`.

**Integration role**
- Backward-compatible build metadata alongside CMake; keeps example usable in qmake-based Qt build/test environments.

**Risks / caveats**
- Feature gate may skip build silently in constrained configs.
- Dual build-system files can drift if not maintained together.

**Study notes**
- Useful to compare with CMake variant for mapping qmake concepts (`QT +=`, `INSTALLS`) to modern Qt6 CMake.

---

### `sources/desktop/qtbase/tests/manual/examples/widgets/itemviews/dirview/main.cpp`

**Purpose**
- Manual Qt Widgets example showing directory browsing via `QTreeView` + `QFileSystemModel`, with CLI toggles for model behavior.

**Important symbols / configuration**
- App bootstrap: `QApplication app(argc, argv)`.
- CLI:
  - `QCommandLineParser` with help/version.
  - `-c`: `QFileSystemModel::DontUseCustomDirectoryIcons`.
  - `-w`: `QFileSystemModel::DontWatchForChanges`.
  - positional `directory` as initial root.
- Model/view wiring:
  - `QFileSystemModel model;`
  - `QFileIconProvider iconProvider; model.setIconProvider(&iconProvider);`
  - `model.setRootPath("")` initializes model at filesystem root baseline.
  - Optional `tree.setRootIndex(...)` when provided directory resolves.
- View tuning:
  - animation off, indentation 20, sorting enabled.
  - initial size = half available screen geometry.
  - first column width = one-third of tree width.
- Touch UX:
  - `QScroller::grabGesture(&tree, QScroller::TouchGesture)`.
- Event loop: `app.exec()`.

**Dependencies**
- Qt classes from Core/Gui/Widgets stack: `QApplication`, `QFileSystemModel`, `QTreeView`, `QScroller`, `QCommandLineParser`, etc.
- Runtime filesystem access and platform icon/theme behavior.

**Integration role**
- Serves as manual exploratory test/demo for item view + filesystem model behavior, including performance/UX-affecting options (`DontWatchForChanges`, custom icon suppression).

**Risks / caveats**
- `setRootPath("")` plus large filesystems can trigger expensive population depending on platform.
- `DontWatchForChanges` disables live updates; view can become stale.
- Root path argument validity depends on filesystem and permissions; invalid path is silently ignored (no explicit user feedback).
- Touch gesture grabbing may alter default scroll behavior on some platforms.

**Study notes**
- This is a compact example of Qt model/view filesystem usage plus command-line configurability.
- Flags `-c` and `-w` are key for observing icon-provider and file-watching performance tradeoffs during manual testing.

