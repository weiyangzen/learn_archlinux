# Research: sources/desktop/qtbase/src/gui/painting/qbackingstoredefaultcompositor_p.h

Source group: `group-014365-5800ead3511f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/painting/LICENSE.QIMAGETRANSFORM.txt`
- **Purpose:** License text for `qimagetransform.cpp` contribution and upstream Imlib2-derived code.
- **Important terms/config:** Contains two permissive license blocks: a BSD-2-like grant for Daniel M. Duley code and Imlib2 license terms (including attribution/acknowledgment requirements when source is not public).
- **Dependencies:** Legal dependency on third-party origin terms (Imlib2 contributors + Daniel M. Duley copyright).
- **Integration role:** Governs redistribution/compliance for image transform code in this painting subtree.
- **Risks:** Compliance risk if required copyright notices or public acknowledgment conditions are omitted.

## `sources/desktop/qtbase/src/gui/painting/LICENSE.XCONSORTIUM.txt`
- **Purpose:** License text for legacy X Consortium / Digital Equipment sourced code.
- **Important terms/config:** X11-style permissive grant plus HPND-style Digital grant; both include no-warranty and non-endorsement naming clauses.
- **Dependencies:** Legal linkage to historical upstream code provenance.
- **Integration role:** License basis for files reusing old X/Digital implementations (notably `qregion.cpp` via REUSE metadata).
- **Risks:** Attribution and “don’t use name in advertising” constraints must be preserved in redistributions.

## `sources/desktop/qtbase/src/gui/painting/REUSE.toml`
- **Purpose:** REUSE/SPDX metadata for license attribution in this directory.
- **Important symbols/configuration:** `version = 1`; annotation on `qregion.cpp`; `precedence = "aggregate"`; `SPDX-License-Identifier = "X11 AND HPND"`.
- **Dependencies:** Depends on REUSE tooling/SPDX interpretation.
- **Integration role:** Machine-readable compliance mapping between source file and dual license obligations.
- **Risks:** If metadata drifts from actual file headers, automated compliance scans can fail or misreport.

## `sources/desktop/qtbase/src/gui/painting/qbackingstore.cpp`
- **Purpose:** Core raster backing-store implementation for `QWindow` painting and flush.
- **Important symbols/configuration:** `QBackingStorePrivate`, DPR helpers, `QT_WIDGETS_HIGHDPI_DOWNSCALE`, lazy `handle()` creation, `qt_scrollRectInImage`, static-contents capability check.
- **Dependencies:** `QPlatformBackingStore`, `QPlatformIntegration`, `QHighDpiScaling/QHighDpi`, `QGuiApplicationPrivate`, `QWindowPrivate`.
- **Integration role:** Bridge between high-level paint flow (`beginPaint`/`paintDevice`/`endPaint`/`flush`) and platform backend.
- **Risks:** Fractional DPR rounding/off-by-one behavior; invalid painter lifetime around `endPaint`; scroll disabled on non-integer transformed deltas; platform capability mismatch for static contents.
- **Study notes:** Track the two scale factors separately: window DPR rounding vs GUI scaling factor.

## `sources/desktop/qtbase/src/gui/painting/qbackingstore.h`
- **Purpose:** Public API declaration for `QBackingStore`.
- **Important symbols/configuration:** Paint lifecycle methods, `flush`, `resize`, `scroll`, static-contents API, exposed `handle()`.
- **Dependencies:** `QWindow`, `QRegion`, `QPaintDevice`, `QPlatformBackingStore`.
- **Integration role:** Stable QtGui surface API used by raster-window and widget infrastructure.
- **Risks:** Misuse risk if callers cache `paintDevice()` outside `beginPaint`/`endPaint`.

## `sources/desktop/qtbase/src/gui/painting/qbackingstoredefaultcompositor.cpp`
- **Purpose:** Default QRhi-based compositor for backing-store content plus render-to-texture widgets.
- **Important symbols/configuration:** `toTexture`, dirty-region scaling fix (`+1` size padding), shader loading from Qt resources, per-quad UBO/SRB management, blend pipeline variants (`None/Alpha/Premul`), stereo handling.
- **Dependencies:** `QRhi*` stack, `QPlatformBackingStore`, `QPlatformTextureList`, `QPlatformGraphicsBuffer`, window private state, built-in `.qsb` shaders.
- **Integration role:** GPU upload/composition stage used when flushing via swapchain.
- **Risks:** Fails hard when QRhi instance changes unexpectedly; shader resource missing breaks composition; color-channel swizzle differences by endianness; linear-vs-nearest filtering affects compatibility and sharpness.
- **Study notes:** Texture flags (`TexturePremultiplied`, `TextureSwizzle`, `TextureFlip`) drive both pipeline and uniform behavior.

## `sources/desktop/qtbase/src/gui/painting/qbackingstoredefaultcompositor_p.h`
- **Purpose:** Private class contract for default compositor internals.
- **Important symbols/configuration:** `UpdateUniformOption`, `UpdateQuadDataOption`, `PerQuadData` lifecycle (`reset`, cached last texture/filter), mutable shared `m_texture`.
- **Dependencies:** `qplatformbackingstore.h`, `qrhi.h`.
- **Integration role:** Encapsulates reusable composition resources across flushes.
- **Risks:** Private API volatility across Qt versions; ownership manual deletes inside `PerQuadData::reset()` require strict lifecycle discipline.

## `sources/desktop/qtbase/src/gui/painting/qbackingstorerhisupport.cpp`
- **Purpose:** Backend selection and lifecycle manager for backing-store QRhi + per-window swapchains.
- **Important symbols/configuration:** `QBackingStoreRhiSupport::create`, backend mapping, env vars (`QT_WIDGETS_RHI`, `QT_WIDGETS_HIGHDPI_DOWNSCALE`, `QT_WIDGETS_RHI_BACKEND`, `QT_WIDGETS_RHI_DEBUG_LAYER`, `QSG_RHI_*`), watcher cleanup on surface teardown.
- **Dependencies:** Platform integration capability checks, backend-specific init params (OpenGL/Metal/Vulkan/D3D/Null), `QVulkanDefaultInstance`.
- **Integration role:** Decides if/which RHI backend is used and provisions swapchains for flushed windows.
- **Risks:** Backend probing/creation failures; window surface lifetime races mitigated by event filter cleanup; backend override env vars can produce unsupported combinations.
- **Study notes:** High-DPI downscale implicitly enables RHI path via `checkForceRhi`.

## `sources/desktop/qtbase/src/gui/painting/qbackingstorerhisupport_p.h`
- **Purpose:** Private declarations for RHI support helper and window watcher.
- **Important symbols/configuration:** `SwapchainData` struct, `swapChainForWindow`, `checkForceRhi`, `surfaceTypeForConfig`, friend watcher access.
- **Dependencies:** `QWindow`, `QSurfaceFormat`, `QOffscreenSurface`, `QRhi`, `QPlatformBackingStoreRhiConfig`.
- **Integration role:** Shared internal state holder for compositor-facing RHI setup.
- **Risks:** Private header instability and pointer ownership complexity (`QHash<QWindow*, SwapchainData>` with manual reset).

## `sources/desktop/qtbase/src/gui/painting/qbezier.cpp`
- **Purpose:** Cubic Bézier geometry utilities for flattening, splitting, offsets, bounds, length, and parameter solving.
- **Important symbols/configuration:** `addToPolygon` adaptive split stack (max depth 10), `shifted` with `ShiftResult` (`Ok/Discard/Split/Circle`), `KAPPA` arc approximation constant, `stationaryYPoints`, `tAtLength`.
- **Dependencies:** `QBezier` inline math from header, Qt math/geometry primitives.
- **Integration role:** Low-level curve processing used by painting/path subsystems.
- **Risks:** Numeric stability and tolerance sensitivity (`threshold`, fuzzy compares); stack-depth fallback can degrade precision; complex offset logic may produce approximations (semi-circle fallback).
- **Study notes:** `parameterSplitLeft` mutates the source curve; call patterns rely on that side effect.

## `sources/desktop/qtbase/src/gui/painting/qbezier_p.h`
- **Purpose:** Private `QBezier` type declaration plus many inline evaluators.
- **Important symbols/configuration:** Control points (`x1..y4`), `pointAt`, derivatives, tangents, split helpers, polygon conversion APIs.
- **Dependencies:** Qt core geometry (`QPointF`, `QLineF`, `QRectF`, `QTransform`), `QDataBuffer`.
- **Integration role:** Header-level math hot path for curve operations.
- **Risks:** Private ABI/API; inline numeric code influences performance and precision broadly.

## `sources/desktop/qtbase/src/gui/painting/qblendfunctions.cpp`
- **Purpose:** Pixel-format-specific blend/scale/transform implementations and dispatch-table initialization.
- **Important symbols/configuration:** Per-format blender structs (RGB16/RGB32/ARGB32), const-alpha handling, `qInitBlendFunctions()` population of `qScaleFunctions/qBlendFunctions/qTransformFunctions`.
- **Dependencies:** `qblendfunctions_p.h` templates, `qdrawhelper_p.h` macros (`BYTE_MUL`, `INTERPOLATE_PIXEL_255`, etc.), `QImage::Format`.
- **Integration role:** Core raster compositing backend for image ops in painter engine.
- **Risks:** Format/endian assumptions (extra RGBA8888 paths only for little-endian); manual per-pixel arithmetic can overflow/round subtly; missing dispatch entries for less common formats rely on other fallback paths.
- **Study notes:** `const_alpha` uses 0..256 convention, then mapped to 0..255 internal math.

## `sources/desktop/qtbase/src/gui/painting/qblendfunctions_p.h`
- **Purpose:** Template engines for scaling and arbitrary-transform rasterization with pluggable blender functors.
- **Important symbols/configuration:** Fixed-point stepping (`0x10000`), scanline trapezoid rasterization, source coordinate clamping, loop unrolling in hot loops.
- **Dependencies:** `QTransform`, `QRectF`, blend functors from `qblendfunctions.cpp`.
- **Integration role:** Shared algorithmic core reused by many source/destination format combinations.
- **Risks:** Precision and rounding edge cases near boundaries; performance/branching sensitivity in clipped edges; incorrect input rects can still stress clamp-heavy paths.
- **Study notes:** Code explicitly guards against floating rounding producing one-pixel out-of-range accesses.

## `sources/desktop/qtbase/src/gui/painting/qblittable.cpp`
- **Purpose:** Base implementation for optional blit-accelerated paint surface abstraction.
- **Important symbols/configuration:** `QBlittablePrivate` state (`caps`, `size`, lock state, cached image), lock/unlock caching around virtual `doLock/doUnlock`.
- **Dependencies:** `QBlittable` interface (private header), `QT_NO_BLITTABLE` build flag.
- **Integration role:** Common utility layer for platform-specific blit backends.
- **Risks:** Misbalanced lock/unlock in subclasses; stale `cachedImg` assumptions if backend invalidates storage unexpectedly.

## `sources/desktop/qtbase/src/gui/painting/qblittable_p.h`
- **Purpose:** Private abstract interface for blit-capable surfaces and capability flags.
- **Important symbols/configuration:** Capability bitmask enum (`SolidRect`, `SourceOverScaledPixmap`, `SubPixelGlyphs`, etc.), required virtual draw primitives, fallback warning implementations.
- **Dependencies:** Painter/Font engine internal types from `qpixmap_blitter_p.h`.
- **Integration role:** Contract implemented by platform backends and consumed by blitter paint engine internals.
- **Risks:** Declaring a capability without implementing the corresponding method causes runtime warnings/behavioral mismatch.

## `sources/desktop/qtbase/src/gui/painting/qbrush.cpp`
- **Purpose:** Full implementation of `QBrush` and gradient classes (`QGradient`, `QLinearGradient`, `QRadialGradient`, `QConicalGradient`) including serialization and pattern caches.
- **Important symbols/configuration:** Implicit-sharing data variants (`QBasicBrushData`, `QTexturedBrushData`, `QGradientBrushData`), `deleteData` dispatch, null singleton brush, brush/pattern cache (`QPixmapCache`, `QBrushPatternImageCache`), `qHasPixmapTexture`, `isOpaque`, gradient stop validation, preset gradients (`webgradients.cpp`).
- **Dependencies:** Pixmap/image/color/transform/datastream/debug systems; platform pixmap class IDs; global static lifecycle hooks.
- **Integration role:** Central paint-style object used throughout Qt painting and style engines.
- **Risks:** Equality for texture brushes intentionally allows false negatives (cache-key based); texture color semantics differ for `QBitmap` vs `QImage`; gradient stop validation skips invalid/duplicate points; private data-style transitions must keep detach logic correct.
- **Study notes:** `setTexture`/`setTextureImage` force `TexturePattern`; some style-only constructors intentionally map invalid style usage to `NoBrush` with warnings.

## `sources/desktop/qtbase/src/gui/painting/qbrush.h`
- **Purpose:** Public API for `QBrush` and gradient family types.
- **Important symbols/configuration:** Brush constructors/assignments, texture & transform API, equality helpers, `QGradient` enums (Type/Spread/CoordinateMode/InterpolationMode/Preset), gradient subclasses’ geometry API.
- **Dependencies:** Core Qt value types (`QColor`, `QImage`, `QPixmap`, `QTransform`, `QList`).
- **Integration role:** User-facing painting primitives consumed by `QPainter`, styles, and rendering backends.
- **Risks:** Shared-data semantics can surprise when mutating copies (detach-on-write); `ObjectBoundingMode` remains deprecated but present for compatibility.

## `sources/desktop/qtbase/src/gui/painting/qcmyk_p.h`
- **Purpose:** Lightweight private packed CMYK helper (`QCmyk32`) with conversion utilities.
- **Important symbols/configuration:** Endianness-dependent channel packing/unpacking, `fromRgba`, `fromColor`, `toColor`, equality comparable literal type; static layout assertions.
- **Dependencies:** `QColor`, Qt endian macros.
- **Integration role:** Internal color-representation utility likely used in paint/color conversion paths where compact CMYK storage is useful.
- **Risks:** Private type (not API-stable); conversion via `QColor::toCmyk()` may incur color-space conversion cost/precision loss depending on usage frequency.

