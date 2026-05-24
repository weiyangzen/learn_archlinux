# Research: sources/graphics/xserver/render/picturestr.h

Source group: `group-022520-25ca2b21ea5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/render/animcur.c`
- **Purpose:** Implements animated cursors as a wrapper layer over core cursor APIs, cycling through static cursor frames by timer.
- **Important symbols/config:** `AnimCurRec`, `AnimCurElt`, `AnimCurScreenRec`; `IsAnimCur`, `GetAnimCur`; wrapper macros `Wrap`/`Unwrap`; `AnimCurInit`; `AnimCursorCreate`.
- **Dependencies:** Screen cursor hooks (`DisplayCursor`, `SetCursorPosition`, `Realize/Unrealize/Recolor`), `OsTimer` APIs, device sprite state (`spriteInfo->anim`), XACE creation hook.
- **Integration role:** Installed per-screen in `PictureFinishInit()` via `AnimCurInit`; Render request path uses `AnimCursorCreate` (see `render.c`).
- **Risks:** Timer is stored on the animated cursor object, while animation state is per device; shared animated cursor across devices can cause timer/state coupling. Wrapper correctness depends on strict unwrap/rewrap discipline.
- **Study notes:** Key behavior is in `AnimCurDisplayCursor` + `AnimCurTimerNotify`; `UnrealizeCursor` frees child cursors only on screen 0 to avoid multi-screen double free.

## `sources/graphics/xserver/render/filter.c`
- **Purpose:** Global filter-name registry plus per-screen filter/alias registration and lookup for Render picture filtering.
- **Important symbols/config:** `PictureGetFilterId`, `PictureAddFilter`, `PictureSetFilterAlias`, `PictureFindFilter`, `SetPictureFilter`, `SetPicturePictFilter`; default IDs must match `PictFilter*` constants.
- **Dependencies:** `PictureScreenRec` filter arrays, `screenInfo` for source-picture cross-screen compatibility, filter param validators.
- **Integration role:** `PictureInit` calls `PictureSetDefaultFilters`; runtime `RenderSetPictureFilter` maps to `SetPictureFilter`.
- **Risks:** Alias resolution allows recursive remap without explicit cycle detection; malformed alias chains could loop. Global filter-name table lifetime relies on screen-0 close path.
- **Study notes:** Convolution filter validation enforces integer `width/height` in first two fixed params, then checks enough kernel entries.

## `sources/graphics/xserver/render/glyph.c`
- **Purpose:** Glyph object lifecycle, deduplication, glyphset hash tables, and MI glyph compositing fallback path.
- **Important symbols/config:** `globalGlyphs[GlyphFormatNum]`, `FindGlyphRef`, `HashGlyph` (SHA1 over `xGlyphInfo` + bits), `AddGlyph/DeleteGlyph/FindGlyph`, `ResizeGlyphSet`, `miGlyphs`.
- **Dependencies:** SHA1 helpers (`os/xsha1.h`), per-screen picture realization hooks (`RealizeGlyph/UnrealizeGlyph`), pixman/Render composite paths.
- **Integration role:** Backing store for Render glyph requests in `render.c`; dedups glyph images globally per format across glyphsets.
- **Risks:** Open-addressing hash logic is subtle; sentinel `DeletedGlyph` handling must stay consistent. Uses first 32 bits of SHA1 as probe signature (full SHA1 still checked for match). Manual refcounting is error-prone.
- **Study notes:** `miGlyphs` builds temporary mask picture for masked glyph rendering; direct path composites each glyph picture individually when no mask format.

## `sources/graphics/xserver/render/glyphstr.h`
- **Purpose:** Public/internal glyph data model and API declarations.
- **Important symbols/config:** `GlyphRec`, `GlyphSetRec`, `GlyphHashRec`, `GlyphListRec`; format enums `GlyphFormat1..32`; `DeletedGlyph` sentinel.
- **Dependencies:** Render protocol types, `picture.h`, privates framework.
- **Integration role:** Contract shared by `glyph.c`, `render.c`, and screen backends for glyph realization/compositing.
- **Risks:** Sentinel pointer value (`(GlyphPtr)1`) assumes no real pointer collision; API consumers must respect refcount/hash ownership rules.
- **Study notes:** `GlyphPicture(glyph)` stores per-screen `PicturePtr` array inline after `GlyphRec`.

## `sources/graphics/xserver/render/matrix.c`
- **Purpose:** Thin conversion/wrapper helpers between wire-level `xRenderTransform` and pixman `PictTransform`.
- **Important symbols/config:** `PictTransform_from_xRenderTransform`, `xRenderTransform_from_PictTransform`, `PictureTransformPoint`, `PictureTransformPoint3d`.
- **Dependencies:** pixman transform routines.
- **Integration role:** Used by transform request handling and renderer math paths.
- **Risks:** Minimal logic; mostly structural mapping.
- **Study notes:** No normalization/validation here; callers must ensure valid transforms.

## `sources/graphics/xserver/render/meson.build`
- **Purpose:** Build manifest for Render static library.
- **Important symbols/config:** `srcs_render`, `hdrs_render`, `libxserver_render`; conditional header install under `build_xorg`.
- **Dependencies:** `common_dep`, include dirs `inc`.
- **Integration role:** Assembles all Render sources into `libxserver_render` consumed by xserver build.
- **Risks:** Missing file list updates will silently exclude new Render code from build.
- **Study notes:** Header install exports internal Render headers to SDK builds.

## `sources/graphics/xserver/render/miindex.c`
- **Purpose:** Initializes and maintains indexed-color lookup tables for Render on indexed visuals.
- **Important symbols/config:** `miBuildRenderColormap`, `miInitIndexed`, `miUpdateIndexed`; policies via `PictureCmapPolicy*`; constants `NUM_CUBE_LEVELS=4`, `NUM_GRAY_LEVELS=13`.
- **Dependencies:** Colormap allocation/query APIs (`AllocColor`, `QueryColors`), visual class checks, `miIndexedRec`.
- **Integration role:** Called from picture initialization/colormap update hooks to support indexed pict formats.
- **Risks:** Color quality/perf tradeoff depends on policy and available cells; large precompute loops (`32768` entries) can be expensive on init.
- **Study notes:** Dynamic visuals may allocate additional colors; static visuals just map existing entries.

## `sources/graphics/xserver/render/mipict.c`
- **Purpose:** MI fallback implementation for picture validation, clipping, region computation, format conversion, and some primitive decomposition.
- **Important symbols/config:** `miValidatePicture`, `miComputeCompositeRegion`, `miRenderColorToPixel`, `miRenderPixelToColor`, `miIsSolidAlpha`, `miPictureInit`.
- **Dependencies:** region/pixman APIs, drawable/window clip mechanics, picture screen hooks, glyph fallback (`miGlyphs`).
- **Integration role:** Installs baseline `PictureScreen` ops; DDX drivers override performance-critical hooks (`Composite`, traps/triangles rasterization).
- **Risks:** Several hooks default to `0` (null) and must be provided by DDX before use. Clip translation mutates regions temporarily; correctness depends on restore paths.
- **Study notes:** `miTriStrip`/`miTriFan` convert strip/fan into triangle arrays and forward to `CompositeTriangles`.

## `sources/graphics/xserver/render/mipict.h`
- **Purpose:** MI Render helper types/macros and exported fallback function declarations.
- **Important symbols/config:** `miIndexedRec`, `MI_MAX_INDEXED`, `miIndexToEnt15/24/Y24`, function prototypes for `mi*` routines.
- **Dependencies:** `picturestr.h` and render internal types.
- **Integration role:** Shared interface between MI fallback implementation and other Render modules.
- **Risks:** `MI_MAX_INDEXED` assumes depth <= 8 for indexed paths.
- **Study notes:** Conversion macros encode RGB24/gray-to-15bit indexing strategy used by `miindex.c`.

## `sources/graphics/xserver/render/mirect.c`
- **Purpose:** Implements `CompositeRects` fallback, with fast GC fill path for Src/Clear and generic path for other ops.
- **Important symbols/config:** `miColorRects`, `miCompositeRects`.
- **Dependencies:** GC scratch allocation, clip regions, `miRenderColorToPixel`, `CreateSolidPicture`, `CompositePicture`.
- **Integration role:** Bound to `PictureScreen->CompositeRects` in `miPictureInit`.
- **Risks:** Temporarily mutates rectangle coordinates when alphaMap offset is applied; relies on restore logic.
- **Study notes:** `PictOpOver` with full alpha is reduced to `PictOpSrc` locally for speed.

## `sources/graphics/xserver/render/mitrap.c`
- **Purpose:** Utility to compute trapezoid bounding boxes in integer space.
- **Important symbols/config:** `miLineFixedX`, `miTrapezoidBounds`, `xTrapezoidValid`.
- **Dependencies:** fixed-point helpers from `picture.h`.
- **Integration role:** Used by trap rendering/rasterization code paths for extent calculations.
- **Risks:** Fixed-point arithmetic and ceil/floor decisions affect coverage bounds; precision bugs can cause off-by-one pixels.
- **Study notes:** Ignores invalid trapezoids early.

## `sources/graphics/xserver/render/mitri.c`
- **Purpose:** Utility bounds computation for fixed-point point/triangle geometry.
- **Important symbols/config:** `miPointFixedBounds`, `miTriangleBounds`.
- **Dependencies:** fixed-point conversion helpers.
- **Integration role:** Shared by triangle rendering paths.
- **Risks:** Bounding logic uses `if/else if`; still works for min/max updates but deserves careful review during geometry bug hunts.
- **Study notes:** Triangle bounds are computed by flattening triangles to 3-point list.

## `sources/graphics/xserver/render/picture.c`
- **Purpose:** Core Render picture subsystem: format setup, screen/window hooks, picture lifecycle, attribute mutation, validation, compositing entrypoints, source-picture creation (solid/gradients).
- **Important symbols/config:** globals `PictureType`, `PictFormatType`, `GlyphSetType`, `PictureCmapPolicy`; lifecycle `PictureInit/PictureFinishInit`; mutators `ChangePicture`, `SetPictureTransform`, `SetPictureFilter`; rendering entrypoints `CompositePicture`, `Composite*`.
- **Dependencies:** resource system, screen hooks, XACE security checks, region management, glyph/filter subsystems, optional PANORAMIX integration helpers.
- **Integration role:** Central backend used by Render protocol handlers (`render.c`) and DDX picture implementations.
- **Risks:** Complex ownership/refcount behavior (`alphaMap`, clips, window-linked picture chains). Many mutable state bits/serial tracking paths; regressions likely if hooks/state flags drift.
- **Study notes:** `ReduceCompositeOp` performs important semantic simplifications when source/dest alpha is effectively constant 1; worthwhile for correctness/perf analysis.

## `sources/graphics/xserver/render/picture.h`
- **Purpose:** Public Render format/fixed-point macros, policy constants, and top-level type aliases.
- **Important symbols/config:** `PICT_FORMAT*` macros (pixman-backed), `PictFormatShort` enum, colormap policy constants, fixed-point typedefs/macros, luminance helper `CvtR8G8B8toY15`.
- **Dependencies:** pixman headers/types.
- **Integration role:** Fundamental ABI header consumed across Render modules and possibly external DDX code.
- **Risks:** Macro-heavy API; misusing format bitfields can silently produce wrong channel interpretations.
- **Study notes:** Documented policy table explains indexed colormap behavior implemented in `miindex.c`.

## `sources/graphics/xserver/render/picturestr.h`
- **Purpose:** Internal Render structs and function-pointer vtable contracts for `PictureScreen`.
- **Important symbols/config:** `PictFormatRec`, `PictureRec`, gradient/source structs, filter structs, `PictureScreenRec` hook table, private-key access macros.
- **Dependencies:** screen/resource/glyph internals, privates API.
- **Integration role:** Primary integration contract between Render core (`picture.c`/`render.c`) and MI/DDX implementations.
- **Risks:** Bitfield widths in `PictureRec` (notably `filter:3`) constrain extensibility; comments warn expansion needed past 7 filters.
- **Study notes:** Hook comments clarify when transform/filter callbacks are invoked (not for source-only pictures).

## `sources/graphics/xserver/render/render.c`
- **Purpose:** Render extension protocol front-end: request dispatch, argument validation, byte-swapped (`SProc*`) handlers, resource operations, and optional PanoramiX request fan-out.
- **Important symbols/config:** `ProcRenderVector`/`SProcRenderVector`, `RenderExtensionInit`, per-request `ProcRender*`, `RenderErrBase`, `RenderClientRec` version tracking.
- **Dependencies:** X request/resource framework, picture/glyph/cursor subsystems, XACE checks, protocol version constants, optional PANORAMIX.
- **Integration role:** Entry point from client protocol to Render backend (`picture.c`, `glyph.c`, `animcur.c`).
- **Risks:** Large parser surface with manual length/arithmetic checks; high risk area for bounds/overflow mistakes. Many requests still `BadImplementation` (feature gaps). Error/cleanup paths in glyph upload are intricate.
- **Study notes:** `ProcRenderAddGlyphs` is a key hotspot: validates packed glyph payload, hashes/dedups glyphs, realizes per-screen glyph pictures, then inserts into glyphset/global hashes.

