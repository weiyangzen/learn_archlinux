# Research: sources/graphics/xserver/exa/exa_unaccel.c

Source group: `group-022352-e9cfdcb68f56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/exa/exa_render.c`

**Purpose**
- Implements EXA’s Render-path orchestration: tries GPU-accelerated composite/fill fast paths first, then falls back to software (`ExaCheckComposite`) when unsupported.
- Handles single-rect and multi-rect compositing, solid-fill optimization, copy/tile shortcuts, and trapezoid/triangle mask workflows tuned to avoid migration churn.

**Important symbols / behavior**
- `exaComposite()`: central decision tree for Render `Composite`; strips useless `repeat`, attempts specialized fast paths, falls back safely, restores picture state.
- `exaTryDriverComposite()` / `exaTryDriverCompositeRects()`: driver hook pipeline (`CheckComposite`/`PrepareComposite`/`Composite`/`DoneComposite`) plus migration/offscreen checks.
- `exaTryDriverSolidFill()`: converts source color to destination format, then issues `PrepareSolid`/`Solid`/`DoneSolid`.
- `exaTryMagicTwoPassCompositeHelper()`: emulates `PictOpOver` via `OutReverse` + `Add` for component-alpha / limited hardware cases.
- `exaCompositeRects()`: glyph-oriented batched rectangles with manual damage handling when no mask.
- `exaCreateAlphaPicture()`, `exaTrapezoids()`, `exaTriangles()`: EXA-specific alpha-mask creation to avoid unnecessary in/out migration from `mi*` defaults.
- Pixel helpers: `exaGetRGBAFromPixel()` / `exaGetPixelFromRGBA()` convert between Render formats and packed pixels.

**Dependencies**
- EXA core internals (`exa_priv.h`), migration/sync APIs (`exaDoMigration`, `exaMarkSync`, offscreen pixmap queries).
- Render/mi helpers (`mipict.h`, `miComputeCompositeRegion`, `CompositePicture`, `RasterizeTrapezoid`, `AddTriangles`).
- Driver-provided hooks in `pExaScr->info` (`PrepareComposite`, `PrepareSolid`, etc.).
- Damage subsystem calls for glyph-rect batching (`DamageRegionAppend`, `DamageRegionProcessPending`).

**Integration role**
- Sits at the EXA/driver boundary for Render ops, translating picture-space requests into clipped box operations against GPU-resident pixmaps.
- Coordinates correctness across GPU/CPU copies by combining clip-region computation, migration policy, and fallback routing.

**Risks / edge cases**
- State mutation risk: temporary `pSrc->repeat` / `pMask->repeat` changes rely on guaranteed restoration at `done`.
- Format conversion correctness is critical; unsupported/non-color formats return failure and force fallback.
- Several paths return `0` vs `-1` vs `1` with distinct meaning (no offscreen copy, unsupported accel, success); callers must preserve semantics.
- Two-pass Over path depends on driver support for both ops; recursion through `exaComposite` must not break state assumptions.
- Region translation and drawable/pixmap offsets are dense; off-by-one/offset mistakes would corrupt rendering.

**Study notes**
- Read top-down from `exaComposite()`; treat helper return codes as a small state machine.
- Trace one scenario each: solid source, simple src copy, repeat tile, component-alpha over.
- Map where damage is appended/processed to understand migration consistency.


### `sources/graphics/xserver/exa/exa_unaccel.c`

**Purpose**
- Provides software fallback wrappers for many drawable/GC/render ops, ensuring CPU access is prepared correctly and accelerator state is synchronized.
- Prevents GPU/CPU incoherency by bracketing fb/mi calls with EXA prepare/finish access and fallback bookkeeping macros.

**Important symbols / behavior**
- GC helpers: `exaPrepareAccessGC()` / `exaFinishAccessGC()` prepare tile/stipple sources used by GC ops.
- Fallback wrappers: `ExaCheckFillSpans`, `ExaCheckPutImage`, `ExaCheckCopyArea`, `ExaCheckComposite`, etc.; each does:
  1. fallback enter/log,
  2. prepare src/dst (often region-limited),
  3. call underlying op,
  4. finish access and fallback exit.
- `ExaFallbackPrepareReg()`: region-scoped prepare path using `prepare_access_reg` when available.
- `ExaPrepareCompositeReg()` + `ExaSrcValidate()`: sophisticated Render fallback preparation that gathers actual source/mask read regions during `miComputeCompositeRegion`.
- `exaGetPixmapFirstPixel()`: reads a pixmap’s (0,0) pixel (8/16/32 bpp) for solid/tile optimizations used elsewhere.

**Dependencies**
- EXA private API/macros (`exa_priv.h`) including `EXA_PRE_FALLBACK*`, `swap`, migration/access helpers.
- Render/mi layer (`mipict.h`, `miGlyphs`, region utilities).
- Screen/GC operation tables (`pGC->ops`, `pScreen` methods, PictureScreen hooks).

**Integration role**
- Acts as the correctness backstop when accel is unavailable/disabled/unsafe.
- Bridges EXA-managed pixmap residency with legacy fb/mi software implementations without tearing or stale reads.

**Risks / edge cases**
- Heavy reliance on balanced prepare/finish and swap-in/swap-out hooks; missing one would cause hard-to-debug corruption or recursion.
- Region translation around drawable/pixmap deltas is subtle; incorrect offsets may under-prepare and produce stale data.
- `prepare_access_reg` optimization paths differ from full-prepare paths; behavior parity must be maintained.
- `exaGetPixmapFirstPixel()` hard-fails on unsupported bpp via `FatalError`.

**Study notes**
- Compare a simple wrapper (`ExaCheckPolyPoint`) vs complex one (`ExaCheckComposite`) to learn fallback layering.
- Track how `exaGCReadsDestination()` changes whether destination can be region-limited.
- Follow `swap(pExaScr, ..., Op)` calls to understand interception of screen/picture hooks.


### `sources/graphics/xserver/exa/meson.build`

**Purpose**
- Defines EXA static library build target and source file membership for the xserver tree.

**Important symbols / configuration**
- `srcs_exa`: explicit EXA compilation unit list, including both accelerated (`exa_render.c`, `exa_accel.c`) and fallback/migration files.
- `libxserver_exa = static_library('libxserver_exa', ...)`: builds static archive with `inc` includes, `common_dep`, and `-DHAVE_XORG_CONFIG_H`.
- Conditional install: `exa.h` installed to `xorgsdkdir` only when `build_xorg` is enabled.

**Dependencies**
- Meson variables from parent build (`inc`, `common_dep`, `build_xorg`, `xorgsdkdir`).
- Source list consistency with actual EXA module files.

**Integration role**
- Build-system glue that packages EXA into xserver and controls SDK header exposure for Xorg builds.

**Risks / edge cases**
- Source list drift (missing/new files) silently changes features or breaks link steps.
- Compile-time macro (`HAVE_XORG_CONFIG_H`) can alter include paths/feature toggles; mismatch with environment may break builds.
- Header installation guarded by `build_xorg`; downstream SDK expectations depend on this flag.

**Study notes**
- When modifying EXA internals, verify this list includes new files.
- Check parent Meson definitions for `common_dep` and `inc` to understand transitive compile/link inputs.

