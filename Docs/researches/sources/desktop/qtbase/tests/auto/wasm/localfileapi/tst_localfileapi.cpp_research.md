# Research: sources/desktop/qtbase/tests/auto/wasm/localfileapi/tst_localfileapi.cpp

Source group: `group-016668-73b13bda9714`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/wasm/localfileapi/CMakeLists.txt`

**Purpose**
Defines the `tst_localfileapi` Qt auto-test target for WASM local file API behavior.

**Important symbols/configuration**
- Conditional standalone setup:
  - If not building inside full Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it sets:
    - `cmake_minimum_required(VERSION 3.16)`
    - `project(tst_localfileapi LANGUAGES CXX)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
- Test target:
  - `qt_internal_add_test(tst_localfileapi ...)`
  - Source: `tst_localfileapi.cpp`
  - Define: `QT_NO_FOREACH`
  - Linked libs: `Qt::GuiPrivate`, `Qt::Core`, `Qt::Gui`

**Dependencies**
- Qt internal test infrastructure (`Qt6BuildInternals`, `qt_internal_add_test`)
- Private Qt GUI API (`Qt::GuiPrivate`) indicates non-public API testing.

**Integration role**
- Registers and builds the WASM-focused unit test in Qt’s test suite.
- Bridges both in-tree Qt builds and standalone test builds.

**Risks**
- Reliance on `Qt::GuiPrivate` means internal API churn can break this test without public API changes.
- Internal CMake macros (`qt_internal_add_test`) tie this to Qt’s build system conventions.

**Study notes**
- This is a harness-only file; all behavior validation is in `tst_localfileapi.cpp`.

---

### FILE: `sources/desktop/qtbase/tests/auto/wasm/localfileapi/tst_localfileapi.cpp`

**Purpose**
Validates conversion logic between Qt file filter syntax and Web File System Access / file input options used in WASM (`LocalFileApi`), including extension parsing, type shaping, and generated JS option objects.

**Important symbols/configuration**
- Includes:
  - `#include <QtGui/private/qlocalfileapi_p.h>` (private API under test)
  - `#include <QTest>`
  - `#include <emscripten/val.h>`
- Test class: `tst_LocalFileApi : QObject` with QTest data-driven slots.
- Helper builders (expected JS objects):
  - `makeAccept(...)`
  - `makeType(...)`
  - `makeOpenFileOptions(...)`
  - `makeSaveFileOptions(...)`
- Equality helper:
  - `valDeepEquals(...)` compares `emscripten::val` by `JSON.stringify(lhs) == JSON.stringify(rhs)`.
- Main tested API surface (from `LocalFileApi`):
  - `Type::Accept::MimeType::Extension::fromQt`
  - `Type::Accept::fromQt`
  - `Type::fromQt`
  - `makeOpenFileOptions`
  - `makeSaveFileOptions`
  - `makeFileInputAccept`
- Test entrypoint: `QTEST_APPLESS_MAIN(tst_LocalFileApi)`.

**Dependencies**
- Qt Test framework (`QTest`, `QFETCH`, `QCOMPARE_EQ`, `QVERIFY`).
- Emscripten JS interop (`emscripten::val`) for expected web-API object shapes.
- Qt private GUI local file API header (`qlocalfileapi_p.h`).

**Integration role**
- Serves as behavioral contract for Qt-to-web filter transformation in WASM builds.
- Guards compatibility of:
  - file extension parsing rules,
  - accept/type object layout for browser APIs,
  - HTML file input accept string generation.

**Risks**
- Uses private header/API: implementation changes may invalidate tests frequently.
- `valDeepEquals` via JSON stringification can be order-sensitive for object keys; robust only if key insertion order is stable.
- `makeType` creates a local `accept` object then sets `type.accept` using `makeAccept(...)`; the local `accept` variable is unused (minor maintainability smell, not functional failure).
- Coverage focuses on positive/normalization paths; limited malformed input stress beyond basic invalid patterns.

**Study notes**
- Data-driven cases clearly encode expected parsing policy:
  - `*.*` means “accept all” and often maps to no explicit filter.
  - Whitespace normalization is expected.
  - Description extraction from patterns like `"Text files (*.txt)"` is validated.
- Good starting point to understand expected external behavior before changing `qlocalfileapi_p` conversion logic.

