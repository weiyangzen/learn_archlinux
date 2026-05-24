# Research: sources/desktop/kwin/src/scene/itemrenderer_qpainter.cpp

Source group: `group-011440-0c071f75c982`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/scene/atlas.cpp`
- **Purpose:** Minimal implementation file for `Atlas` abstract base.
- **Important symbols/config:** Defines ctor/dtor only.
- **Dependencies:** `scene/atlas.h`.
- **Integration role:** Base polymorphic type used by decoration rendering and backend-specific atlas implementations.
- **Risks / study notes:** No logic here; behavior lives in derived classes (OpenGL/QPainter atlas backends).

## `sources/desktop/kwin/src/scene/atlas.h`
- **Purpose:** Backend-agnostic sprite atlas interface.
- **Important symbols/config:** `Atlas::Sprite { Rect geometry; bool rotated; }`, `sprite()`, `update()`, `reset()`.
- **Dependencies:** `core/rect.h`, Qt `QImage`, `QList`.
- **Integration role:** `DecorationRenderer` packs 4 decoration parts into atlas sprites and backend renderers sample atlas texture/image.
- **Risks / study notes:** `rotated` handling must match quad UV mapping (`DecorationItem::buildQuads`); partial updates require correct damage rect space.

## `sources/desktop/kwin/src/scene/backgroundeffectitem.cpp`
- **Purpose:** Item helper for background effects (e.g. blur) that influences repaint expansion.
- **Important symbols/config:** `setZ(-1'000'000)`, effect count increment via `addEffect()`, `m_pixelsToExpandRepaintsBelowOpaqueRegions`.
- **Dependencies:** `WindowItem`, `Item`.
- **Integration role:** Geometry is clamped to window container bounds; contributes to damage logic in scene accumulation.
- **Risks / study notes:** TODO says not generic yet; stale `m_effectBounds` or wrong expansion can over/under-invalidate.

## `sources/desktop/kwin/src/scene/backgroundeffectitem.h`
- **Purpose:** Declares helper item API for non-rendering background effects.
- **Important symbols/config:** `setEffectBoundingRect()`, pixel expansion getter/setter.
- **Dependencies:** `item.h`; forward decl `WindowItem`.
- **Integration role:** Used by scene damage accumulation path (`BackgroundEffectItem` special case).
- **Risks / study notes:** No own rendering path; correctness depends on geometry updates and repaint expansion consumers.

## `sources/desktop/kwin/src/scene/borderoutline.cpp`
- **Purpose:** Value-object operations for border thickness/color/radius.
- **Important symbols/config:** `scaled()`, `rounded()`, `inflate()/deflate()`, `from(KDecoration3::BorderOutline)`.
- **Dependencies:** `KDecoration3::Decoration`, `BorderRadius`.
- **Integration role:** Consumed by `OutlinedBorderItem` and decoration outline updates.
- **Risks / study notes:** Rounding/scaling consistency is important for pixel-snapped border shaders.

## `sources/desktop/kwin/src/scene/borderoutline.h`
- **Purpose:** Declares immutable-like border outline data type.
- **Important symbols/config:** Equality operators defaulted; fields `m_thickness`, `m_color`, `m_radius`.
- **Dependencies:** `scene/borderradius.h`, `QColor`.
- **Integration role:** Bridges KDecoration border metadata into scene rendering primitives.
- **Risks / study notes:** `isNull()` only checks thickness; color/radius can be non-default but ignored when thickness is 0.

## `sources/desktop/kwin/src/scene/borderradius.cpp`
- **Purpose:** Per-corner radius utility and clipping helpers.
- **Important symbols/config:** `clips(rect,bounds)`, `clip(region,bounds)`, `toVector()` for shaders.
- **Dependencies:** `KDecoration3::Decoration`, math (`std::hypot`, `std::round`).
- **Integration role:** Used for rounded-corner clipping logic and shader uniforms in OpenGL renderer.
- **Risks / study notes:** `clip()` subtracts corner squares (coarse), while shader path does smooth corner masking; behavior can differ across backends.

## `sources/desktop/kwin/src/scene/borderradius.h`
- **Purpose:** Declares per-corner radius model.
- **Important symbols/config:** ctor overloads (uniform/per-corner), spaceship operator, clip API.
- **Dependencies:** `core/rect.h`, `core/region.h`, `QVector4D`.
- **Integration role:** Shared geometry primitive across items, scene culling, and render pipeline.
- **Risks / study notes:** Coordinate-space assumptions (logical vs device) must be respected when scaling/rounding.

## `sources/desktop/kwin/src/scene/cursoritem.cpp`
- **Purpose:** Scene item representing cursor image/surface.
- **Important symbols/config:** `refresh()` switches between `SurfaceCursorSource` and `ShapeCursorSource`; hotspot stored as negative child position.
- **Dependencies:** cursor subsystem (`Cursors`, `CursorSource`), `ImageItem`, `SurfaceItemWayland`.
- **Integration role:** `WorkspaceScene` places this on overlay root; `ItemView::hotspot()` reads it for dedicated cursor layers.
- **Risks / study notes:** Source changes must keep child ownership transitions clean (surface/image reset symmetry).

## `sources/desktop/kwin/src/scene/cursoritem.h`
- **Purpose:** Cursor item declaration.
- **Important symbols/config:** `hotspot()`, private `setSurface()/setImage()`.
- **Dependencies:** `scene/item.h`, forward decls of surface/image item types.
- **Integration role:** Provides cursor-specific item abstraction for rendering/layering decisions.
- **Risks / study notes:** No explicit null-surface/image fallback visuals; invisible when source absent.

## `sources/desktop/kwin/src/scene/decorationitem.cpp`
- **Purpose:** Server-side decoration rendering and atlas update pipeline; decoration scene item.
- **Important symbols/config:** `DecorationRenderer` damage tracking, DPR handling (`effectiveDevicePixelRatio >= 1`), per-side images, `Atlas` creation/reset/update, outline management.
- **Dependencies:** KDecoration3 (`Decoration`, `DecoratedWindow`), `ItemRenderer`, `Atlas`, `OutlinedBorderItem`, `Window`.
- **Integration role:** `WindowItem` owns `DecorationItem`; renderers consume `DecorationItem::atlas()` and quads.
- **Risks / study notes:** Correct native/logical snapping and dirty-rect transforms are critical; partial atlas updates can artifact if damage mapping is wrong.

## `sources/desktop/kwin/src/scene/decorationitem.h`
- **Purpose:** Declares `DecorationRenderer` and `DecorationItem`.
- **Important symbols/config:** `DecorationPart` enum, renderer damage API (`addDamage/resetDamage`), item `shape()/opaque()/buildQuads()`.
- **Dependencies:** `scene/item.h`, forward decls for renderer/window/atlas.
- **Integration role:** Middle layer between decoration engine and backend renderers.
- **Risks / study notes:** TODO indicates damage tracking may move into `DecorationItem`; current split increases state coordination burden.

## `sources/desktop/kwin/src/scene/dndiconitem.cpp`
- **Purpose:** Drag-and-drop icon item wrapper around Wayland surface.
- **Important symbols/config:** Tracks `DragAndDropIcon::changed` and `destroyed`; updates child surface position.
- **Dependencies:** `SurfaceItemWayland`, Wayland data device types.
- **Integration role:** Created/destroyed by `WorkspaceScene` during drag lifecycle.
- **Risks / study notes:** `setOutput()` only acts when both surface item and output exist; no handling for output loss/reset path.

## `sources/desktop/kwin/src/scene/dndiconitem.h`
- **Purpose:** DnD icon item declaration.
- **Important symbols/config:** `surface()`, `setOutput(LogicalOutput*)`.
- **Dependencies:** `core/output.h`, `scene/item.h`.
- **Integration role:** Overlay item used during Wayland drag operations.
- **Risks / study notes:** Holds raw `LogicalOutput*`; lifetime safety relies on external scene/output management.

## `sources/desktop/kwin/src/scene/imageitem.cpp`
- **Purpose:** Simple item that uploads and draws a `QImage` as texture.
- **Important symbols/config:** `setImage()` invalidates quads + schedules repaint; `preprocess()` creates/uploads texture keyed by `QImage::cacheKey()`.
- **Dependencies:** `ItemRenderer`, `Texture`, `Scene`.
- **Integration role:** Used by cursor shape path and generic image-backed rendering.
- **Risks / study notes:** Cache-key equality is central for update path; null image clears texture.

## `sources/desktop/kwin/src/scene/imageitem.h`
- **Purpose:** Declares image-backed render item.
- **Important symbols/config:** `texture()`, `setImage()`, protected members (`m_image`, `m_texture`, `m_textureKey`).
- **Dependencies:** `scene/item.h`, `QImage`.
- **Integration role:** Backend renderers special-case `ImageItem` for texture draw.
- **Risks / study notes:** Texture lifetime tied to preprocess/releaseResources; callers must ensure scene exists before updates.

## `sources/desktop/kwin/src/scene/item.cpp`
- **Purpose:** Core scene-graph node implementation (hierarchy, transforms, visibility, damage/repaint, quads cache, effects count).
- **Important symbols/config:** `ItemEffect` RAII; mapping (`mapToView/mapToScene`); repaint scheduling per `RenderView`; stacking (`z`, `stackBefore/After`); visibility propagation; border radius state.
- **Dependencies:** `Scene`, `RenderView`, pixel-grid helpers, workspace/output lookup.
- **Integration role:** Foundation for all scene entities (`WindowItem`, `SurfaceItem`, cursor, overlays, etc.).
- **Risks / study notes:** Repaint correctness depends on transform + snap math; move repaint optimization interacts with view-specific `canSkipMoveRepaint`; child/scene lifetime coupling is delicate.

## `sources/desktop/kwin/src/scene/item.h`
- **Purpose:** Public/virtual API for scene graph items.
- **Important symbols/config:** Geometry, transforms, visibility, repaint APIs, quad generation hooks, color/render intent/presentation hints, effect counter methods.
- **Dependencies:** color space, rect/region, border radius, item geometry, Qt object/signals.
- **Integration role:** Contracts used by renderers, scene scheduling, effects system.
- **Risks / study notes:** Many semantics are implicit (coordinate spaces, repaint regions, visibility model); extending subclasses requires strict adherence.

## `sources/desktop/kwin/src/scene/itemgeometry.cpp`
- **Purpose:** Geometry utilities for window quads and GL vertex generation.
- **Important symbols/config:** Quad splitting (`splitAtX/Y`, grids), bilinear texcoord interpolation, `RenderGeometry` append/postprocess operations.
- **Dependencies:** `QMatrix4x4`, GL vertex definitions.
- **Integration role:** Feeds renderer vertex buffers and clip/sub-quad generation.
- **Risks / study notes:** Division by width/height assumes non-degenerate quads (guarded in most paths); precision/rounding differences affect texture seams.

## `sources/desktop/kwin/src/scene/itemgeometry.h`
- **Purpose:** Declares `WindowVertex`, `WindowQuad`, `WindowQuadList`, `RenderGeometry`.
- **Important symbols/config:** Vertex order contract (clockwise from top-left), `VertexSnappingMode` (`None` vs `Round`).
- **Dependencies:** `opengl/glvertexbuffer.h`.
- **Integration role:** Shared geometry data model across scene and render backends.
- **Risks / study notes:** Vertex order invariants are critical; violating them breaks interpolation and clipping assumptions.

## `sources/desktop/kwin/src/scene/itemrenderer.cpp`
- **Purpose:** Base renderer default no-op implementations.
- **Important symbols/config:** `painter()` returns `nullptr`; frame methods empty.
- **Dependencies:** `scene/itemrenderer.h`.
- **Integration role:** Abstract superclass for OpenGL and QPainter renderers.
- **Risks / study notes:** Any direct use without backend override yields no rendering.

## `sources/desktop/kwin/src/scene/itemrenderer.h`
- **Purpose:** Rendering backend interface for textures, atlases, frame lifecycle, and item rendering.
- **Important symbols/config:** pure virtual `createTexture`, `createNinePatch`, `createAtlas`, `renderBackground`, `renderItem`.
- **Dependencies:** scene/core render types, `QMatrix4x4`, function callbacks for filter/hole filtering.
- **Integration role:** Scene delegates concrete drawing work through this API.
- **Risks / study notes:** Cross-backend feature parity is nontrivial (e.g., rounded corners, shadows, debug layers).

## `sources/desktop/kwin/src/scene/itemrenderer_opengl.cpp`
- **Purpose:** OpenGL renderer implementation with batched render nodes, shader trait selection, clipping, color transforms, rounded corners/border shader paths, and release-fence handling.
- **Important symbols/config:** `KWIN_SCENE_VISUALIZE=fractional`; render-node creation by item type; `ShaderTrait` composition; scissor/hardware clipping; layer debug overlay.
- **Dependencies:** GL stack, shaders, textures/atlas/ninepatch OpenGL classes, color pipeline, scene item subclasses.
- **Integration role:** Primary accelerated renderer for workspace scene and item views.
- **Risks / study notes:** Complex trait/state machine (blend func, shader swaps) can regress subtly; clipping and transform stacks must stay in sync; hole painting path changes blending semantics.

## `sources/desktop/kwin/src/scene/itemrenderer_opengl.h`
- **Purpose:** Declares OpenGL renderer internals and render context structures.
- **Important symbols/config:** `RenderNode`, `RenderCorner`, `RenderContext`, debug state (`fractional`, `layerEnabled`).
- **Dependencies:** GL utils, `ItemRenderer`, `SurfaceItem`.
- **Integration role:** Encapsulates per-frame traversal and batched draw metadata.
- **Risks / study notes:** Struct growth affects per-frame allocations/copies; careful with shared_ptr release-point tracking set.

## `sources/desktop/kwin/src/scene/itemrenderer_qpainter.cpp`
- **Purpose:** Software/QPainter renderer implementation.
- **Important symbols/config:** QPainter lifecycle (`begin/end`), clipping, recursive render traversal by z-order, per-item handlers (`SurfaceItem`, `DecorationItem`, `ImageItem`).
- **Dependencies:** `QPainter`, QPainter texture/atlas backends.
- **Integration role:** Fallback/non-OpenGL rendering path.
- **Risks / study notes:** `NinePatch` intentionally noop here (shadow behavior gap); feature parity vs OpenGL (rounded corners, advanced color pipeline) may diverge.

## `sources/desktop/kwin/src/scene/itemrenderer_qpainter.h`
- **Purpose:** Declares QPainter renderer backend.
- **Important symbols/config:** Overrides factory/render methods; keeps `std::unique_ptr<QPainter>`.
- **Dependencies:** `scene/itemrenderer.h`.
- **Integration role:** Plug-in backend for scene rendering when software path is used.
- **Risks / study notes:** Private recursion helper is central; any new item type needs explicit handling or it won’t render.

## `sources/desktop/kwin/src/scene/ninepatch.cpp`
- **Purpose:** Minimal implementation of `NinePatch` abstract base.
- **Important symbols/config:** ctor/dtor only.
- **Dependencies:** `scene/ninepatch.h`.
- **Integration role:** Base class for shadow nine-patch backend implementations.
- **Risks / study notes:** Real behavior entirely backend-specific.

## `sources/desktop/kwin/src/scene/ninepatch.h`
- **Purpose:** Abstract marker/base for nine-patch resources.
- **Important symbols/config:** Protected ctor, virtual dtor.
- **Dependencies:** none beyond namespace.
- **Integration role:** Used by `ShadowItem` and renderer factories.
- **Risks / study notes:** Intentionally minimal; API surface likely to expand with backend needs.

## `sources/desktop/kwin/src/scene/outlinedborderitem.cpp`
- **Purpose:** Item that produces quads for drawing an outlined border around an inner rect, including rounded corners.
- **Important symbols/config:** `setInnerRect`, `setOutline`, geometry = `outline.inflate(innerRect)`, quad generation for corners/sides.
- **Dependencies:** `BorderOutline`, `Item`.
- **Integration role:** Used by `DecorationItem` to render decoration border outlines via OpenGL border shader path.
- **Risks / study notes:** Quad decomposition assumes positive thickness/radii; small extents can create thin/degenerate pieces.

## `sources/desktop/kwin/src/scene/outlinedborderitem.h`
- **Purpose:** Declares outlined border scene item.
- **Important symbols/config:** getters/setters for `innerRect` and `outline`, overrides `buildQuads`.
- **Dependencies:** `scene/borderoutline.h`, `scene/item.h`.
- **Integration role:** Geometry provider for border rendering specialization.
- **Risks / study notes:** No explicit `shape()/opaque()` override; rendering/culling relies on generic item behavior + quads.

## `sources/desktop/kwin/src/scene/rootitem.cpp`
- **Purpose:** Root item constructor binding a scene to an `Item`.
- **Important symbols/config:** Calls `setScene(scene)`.
- **Dependencies:** `scene/rootitem.h`.
- **Integration role:** Used for workspace container and overlay roots.
- **Risks / study notes:** Minimal wrapper; ownership and scene lifecycle managed externally.

## `sources/desktop/kwin/src/scene/rootitem.h`
- **Purpose:** Declares root item type.
- **Important symbols/config:** ctor requires `Scene*`.
- **Dependencies:** `scene/item.h`.
- **Integration role:** Semantic root marker for scene tree.
- **Risks / study notes:** No extra invariants beyond base `Item`.

## `sources/desktop/kwin/src/scene/scene.cpp`
- **Purpose:** Implements `RenderView`, `SceneView`, `ItemView`, `ItemTreeView`, and base `Scene` mechanics for coordinate mapping, repaint flow, exclusive views, and resource release recursion.
- **Important symbols/config:** viewport/scale mapping functions; exclusive/underlay routing; `ItemTreeView::collectDamage()` currently forces infinite damage (FIXME).
- **Dependencies:** output/layer abstractions, `Item`, `ItemRenderer`, `CursorItem`, `SurfaceItem`.
- **Integration role:** Infrastructure layer between scene graph and output layers; used heavily by `WorkspaceScene`.
- **Risks / study notes:** Damage tracking for `ItemTreeView` is intentionally degraded; exclusive view transitions move pending repaint state and can be fragile.

## `sources/desktop/kwin/src/scene/scene.h`
- **Purpose:** Declares scene/view abstractions and painting contract.
- **Important symbols/config:** paint mask flags (`PAINT_WINDOW_*`, `PAINT_SCREEN_*`), abstract scene lifecycle hooks.
- **Dependencies:** render target types, QObject, core forward declarations.
- **Integration role:** Central API used by compositor/workspace scene/effects.
- **Risks / study notes:** Contract breadth is high; implementations must keep mask semantics and repaint spaces consistent.

## `sources/desktop/kwin/src/scene/shadowitem.cpp`
- **Purpose:** Server-side shadow item with nine-patch rendering and shared decoration shadow cache.
- **Important symbols/config:** `DecorationShadowTextureCache`, `buildQuads()` tile layout/overlap redistribution, `m_textureDirty` preprocessing.
- **Dependencies:** `Shadow`, `Window`, `ItemRenderer`, `NinePatch`, KDecoration shadow handles.
- **Integration role:** Optional child in `WindowItem`, rendered via renderer-specific nine-patch implementations.
- **Risks / study notes:** Complex geometry distribution for tiny windows; cache keyed by raw decoration shadow pointer requires strict unregister discipline.

## `sources/desktop/kwin/src/scene/shadowitem.h`
- **Purpose:** Declares drop-shadow scene item.
- **Important symbols/config:** `shadow()`, `ninePatch()`, overrides `buildQuads/preprocess/releaseResources`.
- **Dependencies:** `scene/item.h`.
- **Integration role:** Provides shadow geometry + texture source for renderers.
- **Risks / study notes:** Uses raw `Window*`/`Shadow*`; lifetime safety depends on owning `WindowItem`.

## `sources/desktop/kwin/src/scene/surfaceitem.cpp`
- **Purpose:** Base class for textured surface content items (Wayland/internal/Xwayland), including damage-to-repaint propagation and texture synchronization.
- **Important symbols/config:** buffer/source/transform state; `addDamage()` with scale-aware padding; texture attach/upload in `preprocess()`; frame-time estimation from recent damage cadence.
- **Dependencies:** pixel-grid helpers, `ItemRenderer`, `Texture`, `RenderView`.
- **Integration role:** Core content path for client buffers in scene graph.
- **Risks / study notes:** Correct buffer<->surface mapping is crucial; damage timing heuristic can go stale when updates pause >100ms.

## `sources/desktop/kwin/src/scene/surfaceitem.h`
- **Purpose:** Declares surface item API/state.
- **Important symbols/config:** buffer management, damage API, scanout hint hooks, frame-time estimation, virtual `contentType/freeze`.
- **Dependencies:** drm format types, graphics buffer, output transforms, `Item`.
- **Integration role:** Common superclass for concrete surface item types.
- **Risks / study notes:** Many mutable fields with coupled invariants (size/source/transform); subclasses must update all coherently on commits/presents.

## `sources/desktop/kwin/src/scene/surfaceitem_internal.cpp`
- **Purpose:** Internal compositor window surface item implementation.
- **Important symbols/config:** listens to `InternalWindow::presented`; applies frame buffer metadata and damage.
- **Dependencies:** `InternalWindow`.
- **Integration role:** Used by `WindowItemInternal`.
- **Risks / study notes:** Assumes presented frame always has valid buffer + transform info.

## `sources/desktop/kwin/src/scene/surfaceitem_internal.h`
- **Purpose:** Declares internal-window surface item.
- **Important symbols/config:** `shape()` returns full `rect()`.
- **Dependencies:** `scene/surfaceitem.h`.
- **Integration role:** Internal UI/compositor surfaces participate in same rendering pipeline as external surfaces.
- **Risks / study notes:** No custom opaque-region logic; may reduce occlusion opportunities.

## `sources/desktop/kwin/src/scene/surfaceitem_wayland.cpp`
- **Purpose:** Wayland surface scene item with commit/damage/mapping/subsurface/color/presentation integration.
- **Important symbols/config:** extensive signal wiring; subsurface z assignment (`below` negative, `above` non-negative); FIFO fallback timer; scanout dmabuf feedback; Windows HDR config override (`Windows_HDR` group).
- **Dependencies:** Wayland surface/subsurface/dmabuf APIs, output/backend, optional X11 bridge.
- **Integration role:** Main client surface representation in scene; also base for Xwayland variant.
- **Risks / study notes:** Large state machine; `freeze()` disconnect path must avoid dangling callbacks; HDR override path depends on runtime config and may diverge from standard color descriptions.

## `sources/desktop/kwin/src/scene/surfaceitem_wayland.h`
- **Purpose:** Declares Wayland (and optional Xwayland) surface items.
- **Important symbols/config:** overrides for shape/opaque/content/scanout/freeze; scanout feedback cache struct; FIFO timer.
- **Dependencies:** `scene/surfaceitem.h`, Qt timer, unordered map.
- **Integration role:** Bridge between Wayland protocol state and scene rendering.
- **Risks / study notes:** Subsurface ownership map keyed by raw `SubSurfaceInterface*`; removal signal handling is essential.

## `sources/desktop/kwin/src/scene/texture.cpp`
- **Purpose:** Minimal `Texture` base implementation.
- **Important symbols/config:** getters for `size`, floating-point flag, release point.
- **Dependencies:** `core/syncobjtimeline.h`.
- **Integration role:** Abstract GPU/software texture object used by renderers and items.
- **Risks / study notes:** Actual upload/attach semantics are backend-specific.

## `sources/desktop/kwin/src/scene/texture.h`
- **Purpose:** Declares abstract texture interface.
- **Important symbols/config:** pure virtual `attach(buffer, region, releasePoint)` and `upload(image, region)`; protected state (`m_size`, `m_isFloatingPoint`, `m_releasePoint`).
- **Dependencies:** `QSize`, forward decls.
- **Integration role:** Unifies image and buffer-backed texture updates.
- **Risks / study notes:** Region parameter semantics must match backend clipping/origin conventions.

## `sources/desktop/kwin/src/scene/windowitem.cpp`
- **Purpose:** Composite scene item for a window, orchestrating surface, decoration, shadow, visibility, stacking, and effect exposure.
- **Important symbols/config:** `m_windowContainer` child, visibility reason refcounts (`PAINT_DISABLED_BY_*`), elevation override, damage signal fanout from surface subtree.
- **Dependencies:** window model, decoration/shadow/surface item classes, workspace/desktop/activity/lock state, Wayland server.
- **Integration role:** Primary per-window node in workspace scene stacking order.
- **Risks / study notes:** Visibility logic has many conditions; force-visible counters must remain balanced; damage connections recurse and depend on child lifetimes.

## `sources/desktop/kwin/src/scene/windowitem.h`
- **Purpose:** Declares window item and X11/Wayland/internal specializations.
- **Important symbols/config:** visibility-disable flags enum; APIs for elevation and component accessors.
- **Dependencies:** `scene/item.h`, config macro for X11 build.
- **Integration role:** Public scene representation consumed by effects and scene painting passes.
- **Risks / study notes:** Specialized subclasses mainly wire correct `SurfaceItem` type; async Xwayland surface association yields temporary null `surfaceItem()`.

## `sources/desktop/kwin/src/scene/workspacescene.cpp`
- **Purpose:** Main workspace compositing scene implementation (paint pipeline, damage collection, occlusion culling, layer candidate selection, cursor/dnd overlays, effects integration).
- **Important symbols/config:** layer-candidate search with overlays/underlays and rounded-corner/effect constraints; `KWIN_FORCE_SW_CURSOR`; paint phases (`prePaint`, `collectDamage`, `paint`, `postPaint`); transformed vs simple path split.
- **Dependencies:** compositor/effects, outputs/renderloop, scene items, envvar helpers, Wayland seat.
- **Integration role:** Central runtime scene used by compositor for desktop rendering.
- **Risks / study notes:** Layer-candidate heuristics are complex and performance-critical; damage and occlusion correctness depends on many per-item contracts; transformed mode forces full repaint.

## `sources/desktop/kwin/src/scene/workspacescene.h`
- **Purpose:** Declares `WorkspaceScene` API and internal paint context structures.
- **Important symbols/config:** exposes `containerItem/overlayItem/cursorItem`, layer debugging control, phase2 paint data.
- **Dependencies:** `scene/scene.h`, render viewport.
- **Integration role:** Concrete `Scene` used by compositor/effects pipeline.
- **Risks / study notes:** Several helpers are tightly coupled with effects callbacks (`finalPaintScreen/finalDrawWindow`), so API changes ripple widely.

