# Research: sources/desktop/qtbase/tests/auto/gui/text/qtextimagehandler/tst_qtextimagehandler.cpp

Source group: `group-016295-5c3caaacf4ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtextimagehandler/CMakeLists.txt`

**Purpose**
Builds and packages the `tst_qtextimagehandler` Qt auto-test, including image assets used both as filesystem test data and compiled resource data.

**Important symbols / configuration**
- Standalone gate:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets local `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test assets:
  - `test_data` includes `data/image.png` and `data/image@2x.png` (normal + high-DPI variant).
- Test target:
  - `qt_internal_add_test(tst_qtextimagehandler ...)`
  - Sources: `tst_qtextimagehandler.cpp`
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`
  - `TESTDATA ${test_data}` enables runtime data lookup (e.g., via `QFINDTESTDATA`).
- Resource embedding:
  - `qt_internal_add_resource(... PREFIX "/" FILES ${test_data})` makes files available as `:/data/...` and `qrc:/data/...`.

**Dependencies**
- Qt internal test infrastructure (`Qt6BuildInternals`, `qt_internal_add_test`, `qt_internal_add_resource`).
- Private Qt modules (`CorePrivate`, `GuiPrivate`) indicate internal API reliance.

**Integration role**
Connects test code with both external testdata paths and in-binary resource paths, enabling coverage of different image URL schemes in `QTextImageHandler` behavior.

**Risks**
- Private-library linkage can break with Qt internal refactors.
- Resource prefix/path assumptions (`/data/...`) must stay aligned with test code string literals.

**Study notes**
- This file is primarily test wiring; behavior verification logic lives in the `.cpp`.
- Dual provisioning (filesystem + qrc) is intentional to validate URL/scheme handling.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtextimagehandler/tst_qtextimagehandler.cpp`

**Purpose**
Validates `QTextImageHandler` behavior in three areas:
1. `@2x` device-pixel-ratio image selection during draw.
2. Resource URL scheme propagation into document resource loading.
3. `max-width` handling for HTML `<img>` with different page constraints.

**Important symbols / configuration**
- Test class: `tst_QTextImageHandler` with Qt Test slots.
- `MyTextDocument : QTextDocument` overrides `loadResource(int, const QUrl&)` to capture `name.scheme()` into `retrievedScheme`.
- `using namespace Qt::StringLiterals;` enables `_L1` literals in style string assembly.
- Conditional compilation:
  - `loadAtNImages()`/`customResourceSchema()`/`maxWidth()` are excluded when `QT_NO_TEXTHTMLPARSER` is defined.
  - Data function `loadAtNImages_data()` remains outside the guard.
- `QTEST_MAIN(...)` provides test entry point.

**Dependencies**
- Qt Test (`QTest`, data-driven APIs, macros).
- Qt GUI/text stack (`QTextDocument`, `QTextCursor`, `QTextImageFormat`, `QTextImageHandler`, `QPainter`, `QImage`).
- Private header: `<private/qtextimagehandler_p.h>` (internal API test coupling).

**Integration role**
Acts as a regression/behavior lock for Qt rich-text image rendering pipeline:
- HTML parsing of `<img src=...>`
- format extraction via `doc.allFormats()`
- image drawing and intrinsic-size computation via `QTextImageHandler`
- document resource dispatch behavior via `loadResource`.

**Risks**
- Brittle assumptions on specific pixel colors at `(0,0)` (`Qt::red` vs `Qt::green`) tightly couple test to exact fixture contents.
- Expected `maxWidth` sizing depends on layout math (page size + margin), potentially sensitive to rendering/layout changes.
- Reliance on `doc.allFormats()` + first `ImageObject` format can fail if format handling changes.
- Private API usage (`qtextimagehandler_p.h`) may require frequent test maintenance across Qt internals.

**Study notes**
- `loadAtNImages_data()` covers four URI forms: filesystem path, `file:` URL, `:/...`, and `qrc:/...`.
- `loadAtNImages()` checks DPR-aware resource selection by rendering twice with DPR `{1,2}`.
- `customResourceSchema()` verifies that the URL scheme seen by `loadResource()` matches input expectations (`file`, `qrc`, `custom`).
- `maxWidth()` exercises CSS max-width interpretation:
  - percentage and fixed px behavior under constrained/unconstrained page sizes
  - default/variable case preserving natural image size.

