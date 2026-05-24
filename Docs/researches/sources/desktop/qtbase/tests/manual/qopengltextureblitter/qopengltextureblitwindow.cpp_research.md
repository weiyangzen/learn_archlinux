# Research: sources/desktop/qtbase/tests/manual/qopengltextureblitter/qopengltextureblitwindow.cpp

Source group: `group-017247-536d597127fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qopengltextureblitter/CMakeLists.txt`
- **Purpose**: Declares a Qt manual test binary `qopengltextureblitter` using CMake (`qt_internal_add_manual_test`).
- **Important symbols/configuration**:
  - Target name: `qopengltextureblitter`
  - Source set: `main.cpp`, `qopengltextureblitwindow.cpp/.h`
  - Modules: `GUI`
  - Linked libs: `Qt::Gui`, `Qt::GuiPrivate`, `Qt::OpenGL`
- **Dependencies**: Qt internal build macros plus GUI/OpenGL/private GUI APIs.
- **Integration role**: Primary build entry for Qt’s CMake path; mirrors the legacy `.pro` file.
- **Risks**:
  - Uses `Qt::GuiPrivate`, so behavior can depend on private API stability.
  - Manual test target is not a normal automated test, so regressions may go undetected in CI unless run explicitly.
- **Study notes**: Compare with `.pro` to verify module parity during qmake-to-CMake transitions.

### `sources/desktop/qtbase/tests/manual/qopengltextureblitter/main.cpp`
- **Purpose**: Minimal app bootstrap for the manual OpenGL texture blitter test.
- **Important symbols/configuration**:
  - `QGuiApplication app(argc, argv);`
  - `QOpenGLTextureBlitWindow window; window.show();`
  - Event loop via `app.exec()`
- **Dependencies**: `QGuiApplication` and local `QOpenGLTextureBlitWindow`.
- **Integration role**: Connects command-line/runtime environment to the rendering window; no rendering logic itself.
- **Risks**: None substantial here; lifetime/order is straightforward.
- **Study notes**: Entry point intentionally thin; real behavior is in `QOpenGLTextureBlitWindow`.

### `sources/desktop/qtbase/tests/manual/qopengltextureblitter/qopengltextureblitter.pro`
- **Purpose**: Legacy qmake build definition for the same manual test app.
- **Important symbols/configuration**:
  - `TEMPLATE = app`, `TARGET = qopengltextureblitter`
  - `QT += gui-private`
  - Lists same headers/sources as CMake file
- **Dependencies**: qmake toolchain and Qt gui-private module.
- **Integration role**: Backward-compatible build path for environments still using qmake.
- **Risks**:
  - Dual build files (`.pro` + `CMakeLists`) can drift if edited independently.
  - Private module dependency can break across Qt internal refactors.
- **Study notes**: Verify one-to-one feature parity with CMake config when diagnosing build discrepancies.

### `sources/desktop/qtbase/tests/manual/qopengltextureblitter/qopengltextureblitwindow.cpp`
- **Purpose**: Implements the manual rendering test for `QOpenGLTextureBlitter`, including origin handling, mirrored textures, swizzle, and external OES bind/release checks.
- **Important symbols/configuration**:
  - Constructor:
    - Creates `QOpenGLContext`, sets `OpenGLSurface`, optional `-coreprofile` -> GL 3.2 core profile.
    - Calls `m_blitter.create()` and logs `supportsExternalOESTarget()`.
  - `render()`:
    - Sets viewport/clear.
    - Creates two runtime textures from `m_image` and mirrored image.
    - Uses `QOpenGLTextureBlitter::targetTransform` / `sourceTransform` with both `OriginTopLeft` and `OriginBottomLeft`.
    - Exercises `setRedBlueSwizzle(true/false)`.
    - Conditionally tests external target bind/release with literal `0x8D65` (`GL_TEXTURE_EXTERNAL_OES`).
  - `resizeEvent()`:
    - Rebuilds test image at device-pixel resolution.
    - Draws coordinate grid and border; produces mirrored copy via `flipped()`.
  - `exposeEvent()` triggers `render()`.
- **Dependencies**:
  - Qt GUI/OpenGL stack: `QWindow`, `QOpenGLContext`, `QOpenGLFunctions`, `QOpenGLTexture`, `QOpenGLTextureBlitter`, `QMatrix`, `QPainter`.
  - Runtime argument parsing via `QCoreApplication::arguments()`.
- **Integration role**: Core manual validation surface for texture blitter behavior across transform/origin/swizzle paths.
- **Risks**:
  - Rendering only on expose/resize; no continuous redraw loop.
  - `QOpenGLTexture` objects are recreated every render call (acceptable for manual test, not production-efficient).
  - External OES check validates program presence only, not visual correctness (explicitly noted in comment).
  - Typo-like member naming (`m_image_mirrord`) may hinder readability/search.
- **Study notes**:
  - Good reference for how Qt maps target/source rectangles to blitter matrices.
  - Device pixel ratio handling (`dWidth/dHeight`) is central to HiDPI correctness in this test.

### `sources/desktop/qtbase/tests/manual/qopengltextureblitter/qopengltextureblitwindow.h`
- **Purpose**: Declares `QOpenGLTextureBlitWindow` and its rendering/event hooks.
- **Important symbols/configuration**:
  - Class derives from `QWindow`, includes `Q_OBJECT`.
  - Public API: constructor, `render()`.
  - Event overrides: `exposeEvent`, `resizeEvent`.
  - Helpers: `dWidth()` / `dHeight()` multiply logical size by `devicePixelRatio()`.
  - State: `QScopedPointer<QOpenGLContext> m_context`, `QOpenGLTextureBlitter m_blitter`, `QImage m_image`, `QImage m_image_mirrord`.
- **Dependencies**: Qt GUI windowing and OpenGL blitter/context types.
- **Integration role**: Interface contract used by `main.cpp`; backing implementation in `.cpp`.
- **Risks**:
  - Uses mutable image/context state with event-driven rendering; correctness depends on event order (resize before meaningful render content).
- **Study notes**: Header is intentionally compact; most behavior is lifecycle/event sequencing in implementation.

