# Research: sources/desktop/qtbase/tests/manual/filetest/CMakeLists.txt

Source group: `group-017183-2b1833aa3d3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/filetest/CMakeLists.txt`
- **Purpose**: Registers `filetest` as a Qt manual test binary in the CMake build.
- **Important symbols/config**: `qt_internal_add_manual_test(filetest SOURCES main.cpp)`.
- **Dependencies**: Qt internal CMake test macros (`qt_internal_add_manual_test`), `main.cpp`.
- **Integration role**: Enables this tool in Qt’s CMake-based test tree under `tests/manual`; this is not an automated unit test target.
- **Risks**: Uses Qt-internal macro API, so behavior can track internal build-system changes rather than public stable CMake APIs.
- **Study notes**: Compare with nearby manual tests to confirm common conventions for install/run behavior and target visibility.

### `sources/desktop/qtbase/tests/manual/filetest/filetest.pro`
- **Purpose**: qmake project file for building the same `filetest` utility.
- **Important symbols/config**: `TEMPLATE = app`, `QT = core`, `CONFIG += cmdline`, `SOURCES += main.cpp`.
- **Dependencies**: qmake toolchain and Qt Core module only.
- **Integration role**: Legacy/parallel build-system support so the manual test can be built in qmake flows as well as CMake.
- **Risks**: Potential drift from `CMakeLists.txt` if one build description is updated without the other.
- **Study notes**: Verify both build files stay aligned on source list and required Qt modules.

### `sources/desktop/qtbase/tests/manual/filetest/main.cpp`
- **Purpose**: CLI utility to manually exercise Qt file APIs (`QFile`, `QFileInfo`, `QDir`) for listing, metadata inspection, and file operations.
- **Important symbols/config**:
  - CLI commands: `ls`, `find`, `stat`, `mv`, `cp`, `rm`, `rmr`, `trash`.
  - Helpers: `permissions(QFile::Permissions)`, `permissions(const QFileInfo&)`, `operator<<` overloads for `QString` and `QDateTime`.
  - Recursive traversal: `ls(..., depth, maxDepth)` with `find` using `std::numeric_limits<int>::max()`.
  - App bootstrap: `QCoreApplication` in `main` (event loop not used).
- **Dependencies**:
  - Qt Core classes: `QCoreApplication`, `QFileInfo`, `QFile`, `QDir`, `QDateTime`, `QDebug`.
  - C++ stdlib: iostream/string and numeric limits.
  - Platform behavior through Qt abstractions (permissions, timestamps, trash support).
- **Integration role**: Manual diagnostics tool for developers validating filesystem behavior and edge cases across platforms/filesystems.
- **Risks**:
  - Destructive commands (`mv`, `cp`, `rm`, `rmr`, `trash`) have no safety prompts.
  - `ls/find` recursion does not track visited directories; symlink-heavy trees may cause deep/large traversals.
  - Metadata semantics (`birthTime`, owners, permissions, trash support) vary by OS/filesystem and can produce inconsistent outputs.
  - Returns `0` on usage error, so scripts cannot distinguish help-path from success.
- **Study notes**:
  - Good reference for Qt-native path encoding/decoding (`fromLocal8Bit`, `encodeName`, `decodeName`) and separators (`toNativeSeparators`).
  - Useful for comparing `QFileInfo` type/existence flags, especially broken symlink handling in `stat`.
  - Check whether command docs (“trash FILES”) match actual argument parsing (`argc == 3`, single path).

