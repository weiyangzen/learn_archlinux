# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qpixelformat/tst_qpixelformat.cpp

Source group: `group-016218-f0570c98f1d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qpixelformat/CMakeLists.txt`

**Purpose**
Defines the `tst_qpixelformat` Qt auto-test target and ensures it can build both inside Qt and as a standalone test project.

**Important symbols/configuration**
- Conditional bootstrap:
  - If not building in full Qt context (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it sets:
    - `cmake_minimum_required(VERSION 3.16)`
    - `project(tst_qpixelformat LANGUAGES CXX)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
- Test target:
  - `qt_internal_add_test(tst_qpixelformat ...)`
  - Source: `tst_qpixelformat.cpp`
  - Link dependency: `Qt::Gui`

**Dependencies**
- CMake 3.16+ (for standalone path)
- Qt build internals (`Qt6BuildInternals`, standalone test component)
- Qt Gui module at link time

**Integration role**
- Registers this test in Qt’s internal test infrastructure so CI/test runners can compile and execute pixel-format behavior checks.

**Risks**
- Uses internal Qt test macros (`qt_internal_add_test`), so portability outside Qt’s intended build environment is limited.
- Standalone path depends on availability/configuration of `Qt6BuildInternals`.

**Study notes**
- This file is purely build wiring; semantic test coverage is fully in `tst_qpixelformat.cpp`.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qpixelformat/tst_qpixelformat.cpp`

**Purpose**
Unit-tests `QPixelFormat` construction, enum/state encoding, equality behavior, and computed `bitsPerPixel()` across RGB/CMYK/HSL/HSV/YUV layouts.

**Important symbols/configuration**
- Test class: `tst_QPixelFormat : QObject` with QtTest private slots.
- Main test areas:
  - `testOperators()` checks `==` / `!=` for equivalent vs differing RGBA settings.
  - `testQVectorOfFormats()` verifies `QPixelFormat` value stability when appended to `QList` with/without reserve, iterating `QImage::Format` values (skips invalid and mono LSB indices 0 and 2).
  - `testRGB()`, `testCMYK()`, `testHSLandHSV()` validate channel sizes and `bitsPerPixel()`.
  - `testYUV_data()` + `testYUV()` data-driven validation of expected bits-per-pixel across many `YUVLayout` values.
  - `testEnums()` validates packed enum fields (`alphaUsage`, `alphaPosition`, `premultiplied`, `typeInterpretation`, `byteOrder`, `subEnum`) for “all-set” and default-like cases.
- QtTest plumbing:
  - `Q_DECLARE_METATYPE(QPixelFormat::YUVLayout)`
  - `QFETCH`, `QTest::addColumn/newRow`
  - `QTEST_MAIN(tst_QPixelFormat)`

**Dependencies**
- `QTest` framework
- `QtGui/qpixelformat.h`
- `QImage` enum and `QImage::toPixelFormat`

**Integration role**
- Regression guard for low-level pixel-format metadata correctness used broadly by image handling/rendering paths.
- Ensures enum packing and helper constructors (`qPixelFormatRgba/Cmyk/Hsl/Hsv/Yuv`) remain behaviorally consistent.

**Risks**
- Coverage is metadata-focused; does not validate real pixel conversion/rendering correctness.
- Hardcoded expected `bitsPerPixel` assumes stable semantics for each YUV layout; if definitions evolve, tests will fail and need synchronized updates.
- Iteration over `QImage::NImageFormats` with index skips depends on enum layout assumptions.

**Study notes**
- Good reference for intended `QPixelFormat` API contracts and constructor semantics.
- `testEnums()` is especially useful for understanding how `QPixelFormat` packs optional sub-enum bits (`subEnum()` behavior).


