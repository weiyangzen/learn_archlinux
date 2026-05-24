# Research: sources/desktop/kwin/src/scene/opengl/ninepatch.cpp

Source group: `group-011441-97fe5311b1e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/scene/opengl/atlas.cpp`

- **Purpose**: Implements `AtlasOpenGL`, an OpenGL-backed sprite atlas for packing multiple `QImage` assets into one `GLTexture`, with partial updates and edge-clamped padding to avoid sampling artifacts.
- **Important symbols/configuration**:
  - `AtlasOpenGL::create/reset/update/upload/sprite/texture`
  - Packing strategy: vertical stacking, rotate “vertical” sprites (`width < height`), 1px padding on all sides.
  - Texture size alignment: `align(..., 128)`.
  - GL texture settings: `GL_RGBA8`, `OutputTransform::FlipY`, `GL_LINEAR`, `GL_CLAMP_TO_EDGE`.
  - Clamp helpers: `clamp_row`, `clamp_sides`, `clamp` replicate edge pixels into padding.
- **Dependencies**:
  - `GLTexture`, `EglContext`/OpenGL context access via `WorkspaceScene`.
  - Qt image/painter path (`QImage`, `QPainter`, `QMargins`).
  - KWin geometry types (`Rect`).
- **Integration role**: Provides atlas data (`Sprite` metadata + texture handle) for scene rendering paths that need many small reusable images (comment notes decoration-oriented layout).
- **Risks**:
  - Destructor context coupling to `kwinApp()->scene()` (`FIXME`): lifecycle/thread coupling risk.
  - Rotation/damage transform logic is nontrivial; easy place for off-by-one or wrong-axis bugs.
  - `update()` assumes caller provides image compatible with stored sprite semantics.
- **Study notes**:
  - Verify `QPainter::translate(padding.left(), padding.right())` in non-rotated branch (likely intended top vs right usage; worth double-check).
  - Review how `Rect::right()/bottom()` semantics interact with inclusive coordinates in clamp logic.

## `sources/desktop/kwin/src/scene/opengl/atlas.h`

- **Purpose**: Declares `AtlasOpenGL` interface as an `Atlas` implementation using a single `GLTexture` plus per-sprite metadata.
- **Important symbols/configuration**:
  - Factory: `static create(const QList<QImage>&)`.
  - Core API overrides: `sprite()`, `update()`, `reset()`.
  - Internal state: `std::unique_ptr<GLTexture> m_texture`, `QList<Sprite> m_sprites`.
- **Dependencies**:
  - Base class `scene/atlas.h`.
  - Forward-declared `GLTexture`.
- **Integration role**: OpenGL-specific bridge behind generic atlas abstraction used by scene code.
- **Risks**:
  - Raw `GLTexture*` return from `texture()` exposes internal object lifetime assumptions.
- **Study notes**:
  - Check base `Atlas` contract for sprite IDs and damage rectangles to confirm invariant expectations.

## `sources/desktop/kwin/src/scene/opengl/ninepatch.cpp`

- **Purpose**: Implements OpenGL-backed nine-patch texture creation, either from a precomposed image or from 8 patch images (center omitted).
- **Important symbols/configuration**:
  - `NinePatchOpenGL::create(...)` overloads.
  - Composite sizing based on max dimensions of corner/edge strips.
  - Texture settings: `GL_LINEAR`, `GL_CLAMP_TO_EDGE`.
  - Alpha-only optimization (desktop GL + swizzle/RG support): converts to `QImage::Format_Alpha8`; if uploaded as `GL_R8`, applies swizzle `(0,0,0,R)` to map red->alpha.
- **Dependencies**:
  - `GLTexture`, `EglContext` capability checks.
  - `QImage`, `QPainter`.
  - `WorkspaceScene` for destructor context make-current.
- **Integration role**: Supplies scalable border/corner textures for decorations/UI primitives in OpenGL scene rendering.
- **Risks**:
  - Destructor also has scene-context coupling (`FIXME`).
  - Alpha-only scan is full-image CPU pass; cost depends on patch size/frequency.
  - Geometry composition assumes caller-provided patch sizes are coherent.
- **Study notes**:
  - Confirm consumer expectations for missing center region (this constructor only draws border pieces).
  - Validate GLES path behavior where alpha-only conversion is skipped.

## `sources/desktop/kwin/src/scene/opengl/ninepatch.h`

- **Purpose**: Declares `NinePatchOpenGL`, concrete OpenGL implementation of `NinePatch`.
- **Important symbols/configuration**:
  - Factory overloads for single image and 8-piece composition.
  - Constructor taking owned `GLTexture`.
  - `texture()` accessor for renderer consumption.
- **Dependencies**:
  - Base `scene/ninepatch.h`, forward-declared `GLTexture`, `QImage`.
- **Integration role**: Type-safe OpenGL resource wrapper behind generic nine-patch abstraction.
- **Risks**:
  - Ownership/lifetime exposed via raw pointer getter.
- **Study notes**:
  - Review base `NinePatch` interface to see where scaling logic lives vs pure texture storage here.

## `sources/desktop/kwin/src/scene/opengl/texture.cpp`

- **Purpose**: Implements OpenGL texture abstractions for two sources:
  - `ImageTextureOpenGL` for direct `QImage` uploads.
  - `BufferTextureOpenGL` for `GraphicsBuffer` (SHM, dma-buf, single-pixel, and imported SHM-as-EGLImage “UDmaBuf” path).
- **Important symbols/configuration**:
  - `TextureOpenGL` owns `m_planes` (`QVarLengthArray<GLTexture*,4>`), deleted in destructor/reset.
  - `createTexture(EGLImageKHR, size, isExternalOnly)` picks target `GL_TEXTURE_EXTERNAL_OES` vs `GL_TEXTURE_2D`, sets `FlipY`.
  - SHM path:
    - Full upload on load; partial updates via `simplifyDamage()` (bounding box if >=3 rects).
  - dma-buf path:
    - Multi-plane mapping via `FormatInfo::s_drmConversions` (plane format + divisors).
    - Rebinds EGLImage on update.
    - Tracks `m_releasePoint` from caller.
  - UDmaBuf path:
    - Imports SHM buffer as EGLImage; uses `UDmabufReleasePoint` + `ShmReferencer` to keep SHM alive until release fences signal via `QSocketNotifier`.
  - Single pixel path currently allocates real texture (`TODO` notes shader-color alternative).
- **Dependencies**:
  - Compositor backend (`EglBackend`), EGL image import APIs.
  - Buffer metadata (`GraphicsBuffer`, `GraphicsBufferView`, `FormatInfo`/DRM formats).
  - Sync/fence machinery (`SyncReleasePoint`, `SyncObjTimeline`, `mergeSyncFds`, `FileDescriptor`).
  - OpenGL/EGL interop (`glEGLImageTargetTexture2DOES`).
- **Integration role**: Core ingestion layer from client buffers into renderer-usable GL textures; central for Wayland surface content upload/update and synchronization.
- **Risks**:
  - Raw pointer plane ownership is manual; relies on strict reset/destructor discipline.
  - Buffer type transitions trigger `reset()+attach`; misuse may cause transient realloc churn.
  - `updateDmabufTexture()` uses `GL_TEXTURE_2D` target in update path even when external-only may have been used at creation; worth validating target consistency assumptions.
  - Sync correctness in UDmaBuf path is subtle; fence merge/trigger timing bugs can become use-after-free or stalls.
- **Study notes**:
  - Trace call sites that consume `m_releasePoint` to confirm explicit fence signaling flow.
  - Compare format conversion table behavior with actual multi-plane DRM formats used in deployment.

## `sources/desktop/kwin/src/scene/opengl/texture.h`

- **Purpose**: Declares OpenGL texture class hierarchy used by scene code for image and buffer-backed content.
- **Important symbols/configuration**:
  - `TextureOpenGL`: base with `planes()`.
  - `ImageTextureOpenGL`: `create`, `upload`, and `attach()` override marked unreachable.
  - `BufferTextureOpenGL`: `create`, polymorphic `attach()`/`upload()` override, private loaders/updaters per buffer type.
  - `BufferType` enum: `None`, `Shm`, `DmaBuf`, `SinglePixel`, `UDmaBuf`.
- **Dependencies**:
  - Base `scene/texture.h`.
  - Forward declarations for backend/buffer/geometry; `QImage`, `QVarLengthArray`.
- **Integration role**: Defines OpenGL-side texture contract and specialization points used by compositor scene backend.
- **Risks**:
  - API exposes mutable behavior with runtime buffer-type switching; invariants are enforced at runtime, not compile time.
- **Study notes**:
  - Review base `Texture` virtual contract for expected semantics of `attach()` vs `upload()` to avoid misuse in callers.

