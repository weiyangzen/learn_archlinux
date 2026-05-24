# Research: sources/desktop/kwin/src/scene/qpainter/texture.cpp

Source group: `group-011443-ff500361ffbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/scene/qpainter/atlas.cpp`
**Purpose**
Implements a minimal `Atlas` backend for the QPainter rendering path. It behaves as a simple sprite list over independent `QImage`s rather than a packed GPU-like atlas.

**Important symbols / behavior**
- `AtlasQPainter::create(const QList<QImage>&)`: factory that allocates and calls `reset()`.
- `sprite(uint)`: returns sprite metadata from `m_sprites` (via `QList::value`, so out-of-range yields default `Sprite`).
- `image(uint)`: returns stored image by ID (`QList::value` fallback semantics).
- `update(uint, const QImage&, const Rect&)`: validates id, replaces whole image, ignores `damage`.
- `reset(const QList<QImage>&)`: replaces image list and rebuilds sprite list with:
  - `geometry = image.rect()`
  - `rotated = false`

**Dependencies**
- Qt containers and painting types (`QList`, `QImage`, `QPainter` include present though not used directly here).
- Base type `Atlas` and `Atlas::Sprite` from `scene/atlas.h`.

**Integration role**
Acts as the software-renderer atlas abstraction used by QPainter scene code, providing uniform `Atlas` API compatibility without texture packing complexity.

**Risks / caveats**
- `damage` is ignored in `update()`, so no partial-update optimization.
- No packing/compaction: memory scales with raw image count/size.
- Out-of-range `sprite()`/`image()` silently return default values (may hide logic bugs).

**Study notes**
This is intentionally “dumb” atlas logic for CPU rendering; compare with OpenGL/Vulkan atlas backends to understand missing optimization layers.

---

## `sources/desktop/kwin/src/scene/qpainter/atlas.h`
**Purpose**
Declares QPainter-specific `Atlas` implementation storing per-sprite images and metadata.

**Important symbols / configuration**
- Class `AtlasQPainter : public Atlas`
- API surface:
  - `create(...)`
  - `image(uint)` (QPainter-specific accessor)
  - overrides: `sprite(...)`, `update(...)`, `reset(...)`
- State:
  - `QList<QImage> m_images`
  - `QList<Sprite> m_sprites`

**Dependencies**
- Inherits protocol/contract from `scene/atlas.h`.
- Qt image/container types.

**Integration role**
Bridge between generic scene-atlas interfaces and software-image-based storage used by QPainter path.

**Risks / caveats**
- Public `image()` exposes full copies/values of `QImage` by value (Qt implicit sharing mitigates but semantics still matter).
- Class assumes 1:1 sprite-to-image mapping; no explicit validation for geometry consistency beyond `reset()` creation.

**Study notes**
Header reveals design intent clearly: keep QPainter path simple and compatible with shared scene abstractions.

---

## `sources/desktop/kwin/src/scene/qpainter/texture.cpp`
**Purpose**
Implements QPainter texture classes for two data sources:
1. direct image uploads (`ImageTextureQPainter`)
2. wl_shm/graphics-buffer attachments (`BufferTextureQPainter`)

**Important symbols / behavior**
- `TextureQPainter::nativeImage()`: exposes backing `QImage`.
- `ImageTextureQPainter`
  - `create(image)`: factory + `upload`.
  - `attach(...)`: `Q_UNREACHABLE()` (image textures are not buffer-attached).
  - `upload(image)` and `upload(image, rect)`: both currently replace full `m_image`; `rect` ignored.
- `BufferTextureQPainter`
  - `create(buffer)`: calls `attach(buffer, nullptr)` and returns `nullptr` on failure.
  - `attach(buffer, releasePoint) -> bool`:
    - maps via `GraphicsBufferView`
    - copies image data (`view.image()->copy()`) to own storage
    - updates `m_size`
  - `attach(buffer, region, releasePoint)`:
    - partial update path: paints only damaged rects from source view into existing `m_image` using `QPainter::CompositionMode_Source`.
  - `upload(image, rect)`: `Q_UNREACHABLE()` (buffer textures should come from buffers, not uploads).

**Dependencies**
- `scene/qpainter/texture.h`
- `core/graphicsbufferview.h` for buffer-to-`QImage` view
- `core/region.h` for damage iteration
- Qt `QPainter`, `QImage`
- Base class contracts from `scene/texture.h` (including `m_size`, `SyncReleasePoint` usage in signatures)

**Integration role**
Core CPU-rendering texture ingestion path in KWin’s QPainter scene backend, adapting Wayland/shared-memory buffers and image inputs into a unified `Texture` representation.

**Risks / caveats**
- Several parameters unused (`releasePoint`, `rect` in some methods), suggesting incomplete sync/fine-grained update semantics.
- Heavy copying (`copy()` on attach) avoids lifetime issues but increases CPU/memory cost.
- Partial attach assumes `m_image` is already sized/initialized correctly.
- `Q_UNREACHABLE()` paths enforce usage discipline but crash on misuse in debug/UB scenarios depending build config.

**Study notes**
Key design tradeoff: safety of detached `QImage` ownership over zero-copy performance. The comments explicitly justify this due to non-owning buffer view memory.

---

## `sources/desktop/kwin/src/scene/qpainter/texture.h`
**Purpose**
Declares QPainter texture hierarchy used by software scene rendering.

**Important symbols / structure**
- `TextureQPainter : Texture`
  - shared storage: `QImage m_image`
  - accessor: `nativeImage()`
- `ImageTextureQPainter`
  - factory: `create(const QImage&)`
  - overrides `attach(...)` (unsupported path)
  - image upload APIs
- `BufferTextureQPainter`
  - factory: `create(GraphicsBuffer*)`
  - two attach forms:
    - bool attach for initial full import
    - override attach with `Region` for damage updates
  - overrides upload (unsupported path)

**Dependencies**
- Base abstraction `scene/texture.h`
- forward declarations: `GraphicsBuffer`, `Rect`, `Region`
- Qt `QImage`

**Integration role**
Provides concrete QPainter-side implementations of the generic texture interface, separating image-owned textures from buffer-backed textures while keeping a common `Texture` contract.

**Risks / caveats**
- API allows conceptually invalid calls (e.g., image-texture attach, buffer-texture upload), handled only at runtime via `Q_UNREACHABLE()`.
- Dual `attach` overloads in `BufferTextureQPainter` require call-site discipline to choose correct initialization vs incremental update path.

**Study notes**
Useful file for understanding backend polymorphism boundaries: what is shared (`Texture` contract) versus backend-specific (`nativeImage`, QImage lifecycle, buffer copy policy).

