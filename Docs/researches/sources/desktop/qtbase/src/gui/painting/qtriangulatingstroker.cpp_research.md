# Research: sources/desktop/qtbase/src/gui/painting/qtriangulatingstroker.cpp

Source group: `group-014379-fadd9961f75f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/painting/qstroker.cpp`
- **Purpose:** Implements core stroke generation for paths/polygons/ellipses (`QStrokerOps`, `QStroker`) and dashed stroke expansion (`QDashStroker`).
- **Important symbols/config:** `QSubpathForwardIterator`/`BackwardIterator`/`FlatIterator`; `qt_stroke_side()` template; `QStroker::joinPoints()` with `Flat/Miter/SvgMiter/Square/Round/RoundCap`; `qt_t_for_arc_angle()` and `qt_curves_for_arc()` for cubic arc approximation; dash clipping/simplification in `QDashStroker::processCurrentSubpath()`.
- **Dependencies:** `qstroker_p.h` types/hooks, `QBezier` shifting/flattening, `QLineF` geometry/intersections, `QTransform`, fixed/real conversion helpers.
- **Integration role:** Converts painter path elements into emitted move/line/cubic callbacks; bridges pen join/cap semantics to concrete stroke outlines; provides dashed segmentation before final backend emission.
- **Risks:** Heavy numeric sensitivity around intersections/angles/miter limits; code assumes valid curve element triplets; `QFIXED_IS_32_32` clipping intersection test degrades to permissive `true`; `qdashstroker_cubicTo` is assert-only (dash path must already be flattened).
- **Study notes:** Trace call chain `begin -> (move/line/cubic) -> processCurrentSubpath -> emit*`; compare `MiterJoin` vs `SvgMiterJoin` thresholds; inspect inside-corner shortcut logic (`angle > 90` paths).

### `sources/desktop/qtbase/src/gui/painting/qstroker_p.h`
- **Purpose:** Private stroker API and data model used by painting internals.
- **Important symbols/config:** `qfixed`/`qfixed2d` compile-time numeric mode (`26.6`, `16.16`, `32.32`, or `qreal`); `QT_PATH_KAPPA`; hook typedefs (`qStrokerMoveToHook` etc.); classes `QStrokerOps`, `QStroker`, `QDashStroker`.
- **Dependencies:** `QPainterPath`, `QDataBuffer`, `QTransform`, numeric helpers; exported `qt_scaleForTransform()`.
- **Integration role:** Defines extensible callback-driven stroke pipeline and shared state (`m_elements`, thresholds, clip rect, dash pattern).
- **Risks:** Behavior differs by fixed-point mode (precision, overflow, equality semantics); private header with unstable ABI/API by design.
- **Study notes:** `QStroker` updates `m_back1/m_back2` in emitters to support join geometry; `setStrokeWidth()` also retunes curve threshold.

### `sources/desktop/qtbase/src/gui/painting/qt_attribution.json`
- **Purpose:** Third-party attribution manifest for QtGui painting-related imported code.
- **Important symbols/config:** Entries for `grayraster`, `smooth-scaling-algorithm`, `xserverhelper`; fields include `LicenseId`, `LicenseFile`, `PURL`, `QtUsage`.
- **Dependencies:** Compliance tooling, docs generation, packaging/legal review processes.
- **Integration role:** Legal metadata source tying specific files to upstream components/licenses.
- **Risks:** Drift between actual vendored code and attribution metadata; stale homepage/PURL references can weaken audit quality.
- **Study notes:** Verify these IDs against current file inventory during SBOM/license scans.

### `sources/desktop/qtbase/src/gui/painting/qt_mips_asm_dsp_p.h`
- **Purpose:** Macro library for MIPS32r2/DSP/DSPR2 assembly routines used in optimized pixel math.
- **Important symbols/config:** Register aliases; function prologue/epilogue macros (`LEAF_MIPS32R2`, `LEAF_MIPS_DSP`, `END`); arithmetic macros (`BYTE_MUL_x2`, `BYTE_MUL`, `INTERPOLATE_PIXEL_255`); stack safety/save-restore macros.
- **Dependencies:** MIPS assembler syntax and DSP ISA instructions (`muleu_s.ph.*`, `precrq.qb.ph`, etc.).
- **Integration role:** Shared low-level building blocks for architecture-specific fast paths in painting/composition code.
- **Risks:** Architecture lock-in; subtle ABI/stack bugs if macros misused; overflow/precision assumptions are ISA-specific.
- **Study notes:** `CHECK_STACK_OFFSET` enforces frame sizing; `BYTE_MUL_x2` has `in_const` mode that changes register clobber behavior.

### `sources/desktop/qtbase/src/gui/painting/qtextureglyphcache.cpp`
- **Purpose:** Implements glyph texture atlas population and deferred raster upload (`QTextureGlyphCache`, `QImageTextureGlyphCache`).
- **Important symbols/config:** `calculateSubPixelPositionCount()`, `populate()`, `fillInPendingGlyphs()`, `textureMapForGlyph()`, `fillTexture()`; packing state (`m_cx/m_cy/m_currentRowHeight`), padding, power-of-two growth.
- **Dependencies:** `QFontEngine` glyph bitmap/metrics APIs, `QImage`, `QPainterPath` (space-glyph detection), hash maps keyed by glyph + subpixel position.
- **Integration role:** Central cache for text rendering backends; separates coordinate allocation from texture fill/upload.
- **Risks:** Atlas exhaustion returns `false` (caller must recover); subpixel uniqueness detection compares rendered images (costly worst-case); multiple format conversion branches can be expensive.
- **Study notes:** `coords` stores baseline offsets (`baseLineX/Y`) used by draw placement; pending glyph batch allows backend-specific texture update windows.

### `sources/desktop/qtbase/src/gui/painting/qtextureglyphcache_p.h`
- **Purpose:** Private declarations for texture glyph cache abstraction and image-backed implementation.
- **Important symbols/config:** `GlyphAndSubPixelPosition`, `Coord`, `coords` hash, `m_pendingGlyphs`; virtual hooks for cache allocate/resize/fill; `QT_DEFAULT_TEXTURE_GLYPH_CACHE_WIDTH`.
- **Dependencies:** `QFontEngineGlyphCache` base, `QFixedPoint`, `QImage`, `QHash`.
- **Integration role:** Contract used by concrete raster/GL/RHI-like glyph caches to share packing logic while customizing storage/upload.
- **Risks:** Public `coords` mutability requires disciplined ownership in callers; private header instability across Qt versions.
- **Study notes:** `qHash()` combines glyph id and fixed-point subpixel components, so subpixel policy directly affects cache cardinality.

### `sources/desktop/qtbase/src/gui/painting/qtransform.cpp`
- **Purpose:** Core implementation of 2D/projective transform math, mapping primitives, composition, inversion, and serialization support.
- **Important symbols/config:** `do_map()`, `type()/inline_type()` flow, `operator*`/`*=`, `inverted()`, `mapProjective()` with `lineTo_clipped()`/`cubicTo_clipped()`, `qt_scaleForTransform()`, `Q_NEAR_CLIP`.
- **Dependencies:** `QPainterPath`/private path internals, `QRegion`, `QBezier`, `QDataStream`, hash/debug helpers, math functions.
- **Integration role:** Foundational math layer for nearly all Qt painting geometry transforms; also supplies scale analysis used by stroking/curve flattening code.
- **Risks:** Projective clipping clamps near-plane `w` (precision/shape edge behavior); integer mapping rounds and can differ from polygon mapping; NaN guard warnings are debug-only.
- **Study notes:** `m_type`/`m_dirty` lazy classification is a key perf mechanism; `mapProjective()` converts cubics to polylines for robust clipping.

### `sources/desktop/qtbase/src/gui/painting/qtransform.h`
- **Purpose:** Public `QTransform` API surface and performance-critical inline operations.
- **Important symbols/config:** `TransformationType` bitmask enum; constructors; map APIs for points/lines/polygons/regions/paths; transform mutators; Qt6/Qt7 conditional rotate overload signatures; inline arithmetic and `qFuzzyCompare`.
- **Dependencies:** QtCore/QtGui geometry types, QVariant/QDataStream/QDebug integration points.
- **Integration role:** User-facing and internal transform contract used across painter, scene, text, and geometry subsystems.
- **Risks:** Exact `operator==` may be surprising for floating-point-heavy workflows; arithmetic operators mutate dirty/type flags and can promote to projective.
- **Study notes:** `isRotating()` is type-based and treats some 180/360 cases as scaling per docs/comments.

### `sources/desktop/qtbase/src/gui/painting/qtriangulatingstroker.cpp`
- **Purpose:** Converts stroked paths to triangle-strip vertex data (`QTriangulatingStroker`) and builds dashed path elements (`QDashedStrokeProcessor`).
- **Important symbols/config:** `process()`, `moveTo/lineTo/cubicTo/join/endCap`, `arcPoints()`, `endCapOrJoinClosed()`; `CURVE_FLATNESS`; adaptive curve subdivision (`threshold`); thin-pen simplification rules.
- **Dependencies:** `QVectorPath`, `QPen`, `QBezier`, math helpers, `QDashStroker`.
- **Integration role:** Geometry-generation path for renderers that draw strokes as triangles instead of analytic raster stroking; dashed processor feeds flattened dashed segments.
- **Risks:** Uses float equality for duplicate/closure checks; subdivision heuristic trades fidelity vs speed; miter overflow falls back to bevel (intentional but behavior difference vs other stroker paths).
- **Study notes:** Degenerate triangles are deliberately inserted to split strips without separate draw calls; round join/cap quality capped by `m_roundness <= 24`.

### `sources/desktop/qtbase/src/gui/painting/qtriangulatingstroker_p.h`
- **Purpose:** Private declarations/inlines for triangulating stroker and dashed stroke processor.
- **Important symbols/config:** `QTriangulatingStroker` state (`m_width`, normals, roundness, inverse scale, styles); `emitLineSegment()`, `normalVector()`; `QDashedStrokeProcessor` buffers and `QDashStroker` bridge.
- **Dependencies:** Private Qt math/path headers, `QDataBuffer`, `QVarLengthArray`, `QDashStroker`.
- **Integration role:** Defines the data structures consumed by render backends expecting interleaved stroke-strip vertices or dashed element arrays.
- **Risks:** `normalVector()` divides by segment length (`qHypot`), so callers must avoid zero-length segments (handled upstream in `process()`).
- **Study notes:** `setInvScale()` is important for cosmetic pen behavior and curve subdivision tuning.

