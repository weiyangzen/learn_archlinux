# Research: sources/graphics/xserver/fb/fbfillrect.c

Source group: `group-022353-73c3749a952a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/fb/fb.h`
- **Purpose:** Central fb (framebuffer) internal API/types header: bit math, ROP helpers, drawable/pixmap access macros, private structs, and prototypes for all fb modules.
- **Important symbols/config:** `FB_SHIFT`/`FB_UNIT`/`FB_MASK`, `FbBits` (`CARD32` only here), `FbGCPrivRec`, `FbScreenPrivRec`, `fbGetDrawable*`/`fbGetPixmap*` macros, `FB_ACCESS_WRAPPER` hooks (`wfbReadMemory`/`wfbWriteMemory`).
- **Dependencies:** Core X server structs (`DrawablePtr`, `GCPtr`, regions, pixmaps, windows), pixman, MI helpers (`mi*`, `miline`, `mizerarc`, Render picture types).
- **Integration role:** Contract layer binding all fb `.c` units; controls fast-path behavior and wrapper build variant (`wfb`).
- **Risks/study notes:** Heavy macro indirection makes control flow/debugging hard; correctness is sensitive to bit order and shift macros. Non-debug block defines `fdInitializeDrawable` (likely typo) but appears unused in non-debug builds.

## `sources/graphics/xserver/fb/fballpriv.c`
- **Purpose:** Allocates/registers fb private keys on screen/GC/window objects.
- **Important symbols/config:** `fbScreenPrivateKeyRec`, `fbGetScreenPrivateKey()`, `fbAllocatePrivates()`.
- **Dependencies:** DIX private-key registration APIs.
- **Integration role:** Required early in screen init (`fbSetupScreen`) before fb GC/window logic can access private data.
- **Risks/study notes:** Initialization order critical; failed key registration aborts screen setup. Defines global wrapper accessor pointers under `FB_ACCESS_WRAPPER`.

## `sources/graphics/xserver/fb/fbarc.c`
- **Purpose:** Arc drawing dispatcher with fast zero-width solid paths plus MI fallbacks.
- **Important symbols/config:** `fbPolyArc`, per-bpp fast funcs `fbArc8/16/32`, `miCanZeroArc`, `RegionContainsRect`.
- **Dependencies:** fb GC private ROP values, clipping region APIs, MI arc routines.
- **Integration role:** `GCOps.PolyArc`; uses direct pixel writes only when fully clipped-in and representable safely.
- **Risks/study notes:** Includes explicit overflow guard (`SHRT_MAX`) to avoid bad `RegionContainsRect` behavior and potential OOB writes.

## `sources/graphics/xserver/fb/fbbits.c`
- **Purpose:** Template instantiation unit for bpp-specialized line/dot/arc/glyph/polyline/polysegment functions.
- **Important symbols/config:** Repeated macro definitions (`BRESSOLID`, `DOTS`, `ARC`, `GLYPH`, etc.) then include `fbbits.h` for 8/16/32 variants.
- **Dependencies:** `fbbits.h` template and fb core macros.
- **Integration role:** Produces `fb*8`, `fb*16`, `fb*32` symbols used by dispatchers (`fbline.c`, `fbarc.c`, `fbglyph.c`, etc.).
- **Risks/study notes:** Macro-template style is compact but brittle; symbol mismatch can silently break one depth path.

## `sources/graphics/xserver/fb/fbbits.h`
- **Purpose:** Macro-templated implementations for per-bpp primitive rasterization.
- **Important symbols/config:** Implementations for `BRESSOLID`, `BRESDASH`, `DOTS`, `ARC`, `GLYPH`, `POLYLINE`, `POLYSEGMENT`; `STORE`/`RROP` abstractions.
- **Dependencies:** MI line/arc helper macros (`CalcLineDeltas`, `MIARC*`), fb ROP and clipping macros.
- **Integration role:** Performance-critical core drawing kernels reused via `fbbits.c`.
- **Risks/study notes:** Dense pointer arithmetic and branch-heavy bit packing; correctness depends on endianness macros and clipping assumptions.

## `sources/graphics/xserver/fb/fbblt.c`
- **Purpose:** General bit-block transfer engine for same-depth copies and stipple blits wrapper.
- **Important symbols/config:** `fbBlt`, `fbBltStip`, merge-rop path (`FbInitializeMergeRop`), byte-copy fast path for aligned `GXcopy`.
- **Dependencies:** `fbrop.h` merge ROP macros, fb masking macros, optional memory access wrapper.
- **Integration role:** Fundamental copy primitive used by copy, image, set/get spans, tiling helpers.
- **Risks/study notes:** Overlap and reverse/upsidedown handling are subtle; fast memcpy path intentionally disabled on overlap.

## `sources/graphics/xserver/fb/fbbltone.c`
- **Purpose:** 1-bit source expansion to N-bpp (`fbBltOne`) and N-to-1 plane extraction (`fbBltPlane`).
- **Important symbols/config:** Precomputed stipple expansion tables (`fbStipple8Bits`, etc.), `copy`/`transparent` fast modes, `LoadBits` alignment logic.
- **Dependencies:** fb ROP/stipple macros and bit-order primitives.
- **Integration role:** Core for stippling, glyph/image upload, copy-plane operations.
- **Risks/study notes:** Alignment/shift math is intricate; table-driven mask expansion is fast but difficult to audit.

## `sources/graphics/xserver/fb/fbcmap_mi.c`
- **Purpose:** Colormap/visual management adapters mostly delegating to MI implementations.
- **Important symbols/config:** `fbListInstalledColormaps`, `fbInitVisuals`, `fbSetVisualTypes*`, `mfbCreateColormap` special monochrome path.
- **Dependencies:** `micmap.h` and colormap DIX APIs.
- **Integration role:** Screen setup colormap and visual plumbing (`fbscreen.c` calls these paths).
- **Risks/study notes:** Mostly thin wrappers; `mfbCreateColormap` is hardcoded for 2-entry mono behavior.

## `sources/graphics/xserver/fb/fbcopy.c`
- **Purpose:** High-level copy operations between drawable depth combinations.
- **Important symbols/config:** `fbCopyNtoN`, `fbCopy1toN`, `fbCopyNto1`, `fbCopyArea`, `fbCopyPlane`; optional `pixman_blt` fast path.
- **Dependencies:** `fbBlt`, `fbBltOne`, `fbBltPlane`, MI `miDoCopy`/exposure handling, GC private ROP state.
- **Integration role:** Implements `GCOps.CopyArea/CopyPlane`.
- **Risks/study notes:** Temporary allocation in N-to-1/non-1-dst path can fail; wrapper builds bypass pixman_blt optimization.

## `sources/graphics/xserver/fb/fbfill.c`
- **Purpose:** Rectangle/span fill backend for solid, stippled, opaque-stippled, and tiled fills.
- **Important symbols/config:** `fbFill`, internal `fbStipple`, `fbSolidBoxClipped`; `pixman_fill` fast path when allowed.
- **Dependencies:** `fbSolid`, `fbTile`, `fbBltOne`/`fbBltStip`, GC pattern pixmaps.
- **Integration role:** Shared fill primitive invoked by rect/spans/line fallback/push paths.
- **Risks/study notes:** Pattern origin rotation (`patOrg`) and bpp conversions are easy bug points.

## `sources/graphics/xserver/fb/fbfillrect.c`
- **Purpose:** PolyFillRect implementation with clip extents pruning and per-box clipping.
- **Important symbols/config:** `fbPolyFillRect`.
- **Dependencies:** Region APIs and `fbFill`.
- **Integration role:** `GCOps.PolyFillRect`.
- **Risks/study notes:** Calls `fbFill` repeatedly; performance depends on clip complexity.

## `sources/graphics/xserver/fb/fbfillsp.c`
- **Purpose:** FillSpans implementation via clipping each horizontal span then delegating to `fbFill`.
- **Important symbols/config:** `fbFillSpans`.
- **Dependencies:** Region clip traversal, `fbFill`.
- **Integration role:** `GCOps.FillSpans`.
- **Risks/study notes:** Ignores `fSorted` optimization opportunities; many small fills can be costly.

## `sources/graphics/xserver/fb/fbgc.c`
- **Purpose:** GC creation/validation and fb operation dispatch table setup.
- **Important symbols/config:** `fbGCFuncs`, `fbGCOps`, `fbCreateGC`, `fbValidateGC`, `fbPadPixmap`.
- **Dependencies:** MI clip computation, fb ROP reduction (`fbAnd`/`fbXor`), tile/stipple handling.
- **Integration role:** Central GC policy: computes cached `and/xor/bgand/bgxor/pm/dashLength` in `FbGCPrivRec`.
- **Risks/study notes:** Incorrect validate triggers yield stale composite clip or stale reduced ROP state.

## `sources/graphics/xserver/fb/fbgetsp.c`
- **Purpose:** Reads spans from drawable into client buffer.
- **Important symbols/config:** `fbGetSpans`, checks `fbDrawableEnabled`.
- **Dependencies:** `fbBlt`, `PixmapBytePad`, drawable access macros.
- **Integration role:** Screen `GetSpans` hook.
- **Risks/study notes:** Relies on correct client buffer alignment math (`xoff` from pointer low bits).

## `sources/graphics/xserver/fb/fbglyph.c`
- **Purpose:** Text glyph rendering (`PolyGlyphBlt`, `ImageGlyphBlt`) with fast small-glyph direct writes.
- **Important symbols/config:** `fbGlyphIn` (clip inclusion test), fast funcs `fbGlyph8/16/32`, fallbacks `fbPushImage`/`fbPutXYImage`.
- **Dependencies:** font metrics macros, clip region, GC reduced colors/ROPs.
- **Integration role:** `GCOps.PolyGlyphBlt` and `GCOps.ImageGlyphBlt`.
- **Risks/study notes:** Background fill for image text depends on font/opaque path selection; clipping correctness important.

## `sources/graphics/xserver/fb/fbimage.c`
- **Purpose:** Put/Get image data in XYBitmap/XYPixmap/ZPixmap formats.
- **Important symbols/config:** `fbPutImage`, `fbPutZImage`, `fbPutXYImage`, `fbGetImage`.
- **Dependencies:** `fbBltStip`, `fbBltOne`, `fbBltPlane`, `fbReplicatePixel`, region clipping.
- **Integration role:** `GCOps.PutImage` + screen `GetImage`.
- **Risks/study notes:** Depth/format conversions and planemask handling are subtle; relies on correct stride calculations.

## `sources/graphics/xserver/fb/fbline.c`
- **Purpose:** Public line/segment dispatch between fb zero-width optimized and MI wide-line paths.
- **Important symbols/config:** `fbPolyLine`, `fbPolySegment`, `fbFixCoordModePrevious`, internal `fbZeroLine`/`fbZeroSegment`.
- **Dependencies:** `fbSegment`, region complexity checks, per-bpp fast funcs.
- **Integration role:** `GCOps.PolyLine`/`PolySegment`.
- **Risks/study notes:** Mode conversion mutates input point list in-place for `CoordModePrevious`.

## `sources/graphics/xserver/fb/fboverlay.c`
- **Purpose:** Multi-layer framebuffer overlay support (typically 2 layers) with chroma-key region tracking.
- **Important symbols/config:** `fbOverlayFinishScreenInit`, `fbOverlayCreateScreenResources`, `fbOverlayCopyWindow`, `fbOverlayUpdateLayerRegion`.
- **Dependencies:** fb core, region ops, `miCopyRegion`, optional MIT-SHM registration.
- **Integration role:** Alternate screen init path for overlay hardware; overrides window/screen hooks.
- **Risks/study notes:** Assumes limited layers and no 24bpp (`bpp==24` rejected); region bookkeeping errors could cause visual artifacts.

## `sources/graphics/xserver/fb/fboverlay.h`
- **Purpose:** Overlay fb API and private structs.
- **Important symbols/config:** `FbOverlayLayer`, `FbOverlayScrPrivRec`, `FB_OVERLAY_MAX` (default 2), accessor macro `fbOverlayGetScrPriv`.
- **Dependencies:** privates, drawable/region/pixmap types.
- **Integration role:** Shared contract for overlay implementation and callers.
- **Risks/study notes:** Compile-time max layers constrains extensibility unless rebuilt.

## `sources/graphics/xserver/fb/fbpict.c`
- **Purpose:** Render extension backend using pixman images/composition plus glyph cache management.
- **Important symbols/config:** `fbComposite`, `fbGlyphs`, `image_from_pict`, `free_pixman_pict`, `fbPictureInit`, static glyph cache.
- **Dependencies:** pixman APIs, Render picture structs, MI picture hooks.
- **Integration role:** Installs fb render ops into `PictureScreen`; bridges X pictures to pixman images (including transforms, repeat, filters, alpha maps).
- **Risks/study notes:** Lifetime/access-wrapper interactions are delicate; incorrect clip/offset handling affects compositing correctness.

## `sources/graphics/xserver/fb/fbpict.h`
- **Purpose:** Public prototypes for fb Render/trapezoid/triangle/glyph operations.
- **Important symbols/config:** declarations for `fbComposite`, `fbTrapezoids`, `fbTriangles`, `fbGlyphs`, `fbAddTraps`.
- **Dependencies:** Render picture types.
- **Integration role:** Header contract used across fb render-related source files.
- **Risks/study notes:** Minimal logic; correctness depends on implementation modules.

## `sources/graphics/xserver/fb/fbpixmap.c`
- **Purpose:** Pixmap allocation/destruction plus bitmap-to-region conversion; optional FB_DEBUG guard bands.
- **Important symbols/config:** `fbCreatePixmap`, `fbDestroyPixmap`, `fbPixmapToRegion`, debug helpers (`fbValidateDrawable`, etc.).
- **Dependencies:** pixmap allocators, region APIs, fb access macros.
- **Integration role:** Screen pixmap hooks and clip-mask conversion path.
- **Risks/study notes:** Size/overflow checks exist but conversions remain arithmetic-heavy; `fbPixmapToRegion` is performance-sensitive and complex.

## `sources/graphics/xserver/fb/fbpoint.c`
- **Purpose:** Point drawing implementation with per-bpp fast variants.
- **Important symbols/config:** `fbPolyPoint`, generic `fbDots` fallback, selects `fbDots8/16/32`.
- **Dependencies:** clip regions, GC reduced ROPs, drawable offset handling.
- **Integration role:** `GCOps.PolyPoint`.
- **Risks/study notes:** `CoordModePrevious` rewrites input points; clipping done per clip box.

## `sources/graphics/xserver/fb/fbpush.c`
- **Purpose:** Push 1-bit bitmap/stipple content into destination using current GC fill semantics.
- **Important symbols/config:** `fbPushImage`, `fbPushPixels`, internal `fbPushFill`/`fbPushPattern`.
- **Dependencies:** `fbFill`, `fbBltOne`, clip regions, stipple bitmap access.
- **Integration role:** Glyph/image fallback helper and `GCOps.PushPixels`.
- **Risks/study notes:** Pattern fallback emits many tiny `fbFill` calls; potential performance hotspot.

## `sources/graphics/xserver/fb/fbrop.h`
- **Purpose:** Core ROP algebra macros for merge-rop, reduced rop, masking, stipple ops.
- **Important symbols/config:** `FbMergeRopRec`, `FbDoMergeRop`, `FbDoRRop`, `fbAnd/fbXor`, `FbOpaqueStipple1Rop`, `FbStippleRRop`.
- **Dependencies:** `FbBits`/`FbStip` types and masks from `fb.h`.
- **Integration role:** Mathematical foundation used by nearly all drawing/copy kernels.
- **Risks/study notes:** Macro-heavy; precedence and type-width assumptions are critical.

## `sources/graphics/xserver/fb/fbscreen.c`
- **Purpose:** fb screen lifecycle/setup glue (`setup` + `finish init` + close hooks).
- **Important symbols/config:** `fbSetupScreen`, `fbFinishScreenInit`/`wfbFinishScreenInit`, `fbScreenInit`/`wfbScreenInit`, `fbCloseScreen`.
- **Dependencies:** private allocation, visuals init, MI screen init, colormap hooks, fb ops.
- **Integration role:** Entry point to bind fb into X screen function table.
- **Risks/study notes:** Rejects non-power-of-two bpp; ownership/freeing in `fbCloseScreen` must match allocated resources.

## `sources/graphics/xserver/fb/fbseg.c`
- **Purpose:** Segment rasterization core with clipping and Bresenham variant selection.
- **Important symbols/config:** `fbSegment`, `fbSelectBres`, `fbBresSolid/Dash/Fill/FillDash`.
- **Dependencies:** MI line clipping (`miZeroClipLine`), GC/private ROP and dash state, fill/copy primitives.
- **Integration role:** Underpins zero-width line/segment drawing paths.
- **Risks/study notes:** Highly stateful error-term/dash-offset math; clipping rewind logic is easy to regress.

## `sources/graphics/xserver/fb/fbsetsp.c`
- **Purpose:** Writes client-provided spans into drawable with clipping.
- **Important symbols/config:** `fbSetSpans`.
- **Dependencies:** `fbBlt`, GC alu/planemask, region clip iteration.
- **Integration role:** `GCOps.SetSpans`.
- **Risks/study notes:** Buffer alignment via pointer arithmetic and per-span clip loop can be fragile/perf-sensitive.

## `sources/graphics/xserver/fb/fbsolid.c`
- **Purpose:** Fast solid rectangle writer applying reduced ROP (`and/xor`) with masked edges.
- **Important symbols/config:** `fbSolid`, uses `FbMaskBitsBytes`, left/right byte-mask helpers.
- **Dependencies:** fb ROP/mask macros and memory access abstractions.
- **Integration role:** Core primitive called by fills/window-region painting.
- **Risks/study notes:** Correctness depends on start/end mask and stride adjustments.

## `sources/graphics/xserver/fb/fbtile.c`
- **Purpose:** Tile fill implementation with optimized even-tile path and generic odd-tile fallback.
- **Important symbols/config:** `fbEvenTile`, `fbOddTile`, `fbTile`, `FbEvenTile`.
- **Dependencies:** `fbBlt`, ROP reducers (`fbAnd`/`fbXor`), rotate/mask helpers.
- **Integration role:** Used by fill/tile operations and stipple-as-tile cases.
- **Risks/study notes:** Rotation/origin math and width-in-bits conventions are easy to misuse.

## `sources/graphics/xserver/fb/fbtrap.c`
- **Purpose:** Render trapezoid/triangle raster/composite helpers via pixman with damage tracking.
- **Important symbols/config:** `fbAddTraps`, `fbRasterizeTrapezoid`, `fbTrapezoids`, `fbTriangles`, shared `fbShapes`.
- **Dependencies:** pixman shape composite APIs, `image_from_pict`, `damage` extension.
- **Integration role:** Render extension geometric primitives backend.
- **Risks/study notes:** Assumes non-empty trap/tri arrays in callers (`traps[0]`/`tris[0]` offsets).

## `sources/graphics/xserver/fb/fbutil.c`
- **Purpose:** Small fb utilities and static merge-rop table.
- **Important symbols/config:** `fbReplicatePixel`, `FbMergeRopBits[16]`.
- **Dependencies:** fb types/macros.
- **Integration role:** Shared helpers consumed by GC setup and blit/ROP engines.
- **Risks/study notes:** `FbMergeRopBits` is foundational; wrong constants break all raster ops.

## `sources/graphics/xserver/fb/fbwindow.c`
- **Purpose:** Window lifecycle stubs plus window copy and region-solid fill helpers.
- **Important symbols/config:** `fbCreateWindow`, `fbCopyWindow`, `fbCopyWindowProc`, `fbFillRegionSolid`, `fbChangeWindowAttributes`.
- **Dependencies:** region ops, `miCopyRegion`, `fbBlt`, tile padding helper.
- **Integration role:** Screen window hooks installed by `fbSetupScreen`.
- **Risks/study notes:** `fbCopyWindow` depends on correct region translation (and screen offsets under COMPOSITE/ROOTLESS).

## `sources/graphics/xserver/fb/meson.build`
- **Purpose:** Build manifest for fb static libs and install headers.
- **Important symbols/config:** `srcs_fb`, `hdrs_fb`, `libxserver_fb`, `libxserver_wfb` (`-DFB_ACCESS_WRAPPER`), `build_xorg` install gate.
- **Dependencies:** Meson `common_dep`, include dir `inc`.
- **Integration role:** Produces standard fb and optional wrapper fb variants for server build.
- **Risks/study notes:** Source list duplication between libs means both variants must stay compile-clean.

## `sources/graphics/xserver/fb/wfbrename.h`
- **Purpose:** Preprocessor symbol remapping from `fb*` to `wfb*` to build wrapper variant without symbol collisions.
- **Important symbols/config:** Large `#define` map for functions/globals (including `image_from_pict`, `free_pixman_pict`).
- **Dependencies:** Used when `FB_ACCESS_WRAPPER` is defined.
- **Integration role:** Enables dual-build (`libxserver_fb` + `libxserver_wfb`) from same sources.
- **Risks/study notes:** Missing/incorrect rename entries can cause duplicate symbols or accidental cross-calls between fb/wfb binaries.

