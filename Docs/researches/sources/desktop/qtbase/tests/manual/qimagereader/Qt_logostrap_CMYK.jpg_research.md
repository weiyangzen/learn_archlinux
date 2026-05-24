# Research: sources/desktop/qtbase/tests/manual/qimagereader/Qt_logostrap_CMYK.jpg

Source group: `group-017238-175fd3dd9ae8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/qimagereader/CMakeLists.txt`
- **Purpose**: Defines the CMake build for a manual GUI test binary `qimagereader` that compares scaled vs unscaled image decoding/rendering.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(qimagereader ...)`: registers a manual test target (not an automated unit test).
  - `LIBRARIES Qt::Gui Qt::Widgets`: required UI/rendering modules.
  - `qt_add_resources(...)` with `PREFIX "/"` and `Qt_logostrap_CMYK.jpg`: embeds the JPEG into the executable resource system (`:/...` path).
- **Dependencies**: Qt internal test infrastructure + Widgets/Gui modules + bundled JPEG resource.
- **Integration role**: CMake-side build entry for this test in `qtbase/tests/manual`, parallel to qmake metadata files.
- **Risks/notes**:
  - Resource prefix/path must stay aligned with `main.cpp` (`:/Qt_logostrap_CMYK.jpg`).
  - Manual test means behavior is visually validated by humans; no CI assertion coverage.

## `sources/desktop/qtbase/tests/manual/qimagereader/Qt_logostrap_CMYK.jpg`
- **Purpose**: Test image asset used to exercise CMYK JPEG decoding and color conversion behavior.
- **Important content signals**:
  - Binary JPEG with EXIF/XMP/Adobe metadata.
  - Includes CMYK-related markers/profile info (e.g., Adobe CM, ICC profile text shown in dump), which is central to color-conversion validation.
- **Dependencies**: Consumed via Qt resource system by `QImageReader`.
- **Integration role**: Ground-truth visual sample for comparing two decode paths (normal read vs scaled read).
- **Risks/notes**:
  - If this asset is replaced with RGB/non-profiled content, the test loses its intended CMYK stress case.
  - Large metadata/profile variations across assets can change observed color behavior and invalidate historical expectations.

## `sources/desktop/qtbase/tests/manual/qimagereader/main.cpp`
- **Purpose**: Minimal manual visual checker for `QImageReader` consistency: left widget reads normally, right widget reads with `setScaledSize`.
- **Important symbols/config**:
  - `class MyWidget : public QWidget` with `paintEvent`.
  - `QImageReader reader(fileName);`
  - Branches:
    - Unscaled: `reader.read()` then `painter.drawImage(rect(), image)`.
    - Scaled decode path: `reader.setScaledSize(QSize(rect().width(), rect().height()));` then `reader.read()`.
  - Main window creates two widgets for the same resource image: one `scale=false`, one `scale=true`.
- **Dependencies**: `QApplication`, `QWidget`, `QHBoxLayout`, `QPainter`, `QImageReader`, Qt resource path `:/Qt_logostrap_CMYK.jpg`.
- **Integration role**: Human-facing regression probe for decoder/color-path differences in Qt image plugins.
- **Risks/notes**:
  - Decodes on every repaint; no caching (`QImageReader` and `read()` each paint event) can distort performance and spam warnings.
  - On `canRead()` failure, repeated `qWarning` on each repaint.
  - Visual comparison is subjective; no numeric color diff/assertion.
  - Uses old-style `qWarning(const char*, ...)` formatting.

## `sources/desktop/qtbase/tests/manual/qimagereader/qimagereader.pro`
- **Purpose**: qmake build definition for the same manual test.
- **Important symbols/config**:
  - `QT += widgets`
  - `SOURCES += main.cpp`
  - `RESOURCES += qimagereader.qrc`
- **Dependencies**: qmake toolchain + Qt Widgets.
- **Integration role**: Legacy/parallel build-system support (qmake) alongside CMake.
- **Risks/notes**:
  - Must stay in sync with CMakeLists to avoid drift between build systems.

## `sources/desktop/qtbase/tests/manual/qimagereader/qimagereader.qrc`
- **Purpose**: Declares runtime resource embedding for the CMYK JPEG.
- **Important symbols/config**:
  - `<qresource prefix="/">`
  - `<file>Qt_logostrap_CMYK.jpg</file>`
- **Dependencies**: Qt resource compiler (`rcc`), referenced by qmake project and runtime `:/...` lookup.
- **Integration role**: Ensures deterministic asset availability without filesystem paths.
- **Risks/notes**:
  - Resource prefix/name must match hardcoded path in `main.cpp`.
  - Any rename/path change requires coordinated updates across `.qrc`, `.pro`, and CMake resource declaration.

