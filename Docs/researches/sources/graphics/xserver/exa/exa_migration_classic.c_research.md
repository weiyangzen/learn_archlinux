# Research: sources/graphics/xserver/exa/exa_migration_classic.c

Source group: `group-022351-2d07729623d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/exa/exa.c`
- **Purpose**: Core EXA lifecycle/glue layer: init/teardown (`exaDriverInit`, `exaCloseScreen`), screen/GC wrapping, sync (`exaMarkSync`/`exaWaitSync`), access mediation (`ExaDoPrepareAccess`/`exaFinishAccess`), and generic pixmap/drawable helpers.
- **Important symbols/config**:
  - `exaScreenPrivateKeyRec`, `ExaScreenPrivRec` setup via `dixRegisterPrivateKey`.
  - Driver capability validation: required hooks (`PrepareSolid`, `PrepareCopy`, `WaitMarker`) and memory fields for non-driver-pixmap mode.
  - Mode selection by flags: `EXA_OFFSCREEN_PIXMAPS`, `EXA_HANDLES_PIXMAPS`, `EXA_MIXED_PIXMAPS`, `EXA_SUPPORTS_PREPARE_AUX`.
  - Access tracking array `access[EXA_NUM_PREPARE_INDICES]` for nested prepare/finish balancing.
- **Dependencies**: Relies on `exa_priv.h` wrappers/macros, Damage/Region, Picture screen hooks, and per-mode modules (`exa_classic`, `exa_driver`, `exa_mixed`, migration variants).
- **Integration role**: Central dispatcher wiring EXA into X screen ops and render ops; assigns function pointers (`do_migration`, `pixmap_has_gpu_copy`, move in/out handlers) based on mode.
- **Risks**:
  - Prepare/Finish imbalance is fatal/debug-fatal in several paths.
  - AUX index handling can force migration or fatal for pinned pixmaps.
  - Heavy wrap/unwrap complexity raises teardown/order sensitivity.
- **Study notes**: Read this first to understand mode wiring and callback contracts, then follow selected mode implementation files.

## `sources/graphics/xserver/exa/exa.h`
- **Purpose**: Public EXA driver API and ABI contract (`ExaDriverRec`, flags, exported functions).
- **Important symbols/config**:
  - Version constants: `EXA_VERSION_MAJOR/MINOR`.
  - `ExaDriverRec` hook surface: solid/copy/composite, upload/download, sync, Prepare/FinishAccess, pixmap management hooks.
  - Flags controlling behavior: `EXA_OFFSCREEN_PIXMAPS`, `EXA_HANDLES_PIXMAPS`, `EXA_MIXED_PIXMAPS`, etc.
  - Prepare indices: `EXA_PREPARE_*`, `EXA_NUM_PREPARE_INDICES`.
- **Dependencies**: Xorg core types (`ScreenPtr`, `PixmapPtr`, `PicturePtr`, GC/Drawable headers), fb helpers.
- **Integration role**: Defines what DDX drivers must/should implement and what EXA expects at runtime.
- **Risks**:
  - Incorrect hook semantics (especially `PrepareAccess`, sync hooks) can corrupt migration/synchronization behavior.
  - Inconsistent pitch/size limits (`maxPitch*`, `maxX/maxY`) can disable accel unexpectedly.
- **Study notes**: Treat comments as normative behavior; many subtle fallback rules are documented here.

## `sources/graphics/xserver/exa/exa_accel.c`
- **Purpose**: Accelerated implementations of core drawing/copy/image paths with fallback handoff.
- **Important symbols/config**:
  - GC ops table `exaOps`.
  - Main accel paths: `exaFillSpans`, `exaPolyFillRect`, `exaHWCopyNtoN`, `exaDoPutImage`, `exaGetImage`.
  - Tile optimization: `exaFillRegionTiled` includes doubling strategy for `GXcopy`.
  - CopyWindow integration with fallback flags (`EXA_ACCEL_COPYWINDOW`, `EXA_FALLBACK_COPYWINDOW`).
- **Dependencies**: Driver hooks (`PrepareSolid/Copy`, `UploadToScreen`, `DownloadFromScreen`), migration API, region/clip APIs, fallback `ExaCheck*`.
- **Integration role**: Fast path layer directly calling driver acceleration only when migration/state constraints are satisfied.
- **Risks**:
  - Complex overlap/direction handling (`EXA_TWO_BITBLT_DIRECTIONS`) is easy to regress.
  - Partial failures in upload/copy intentionally force full fallback; correctness over partial completion.
  - Many conditions gate acceleration; subtle mis-set pixmap state leads to silent fallback.
- **Study notes**: Track one path end-to-end (e.g., `exaCopyArea -> miDoCopy -> exaCopyNtoN -> exaHWCopyNtoN`) to understand decision points.

## `sources/graphics/xserver/exa/exa_classic.c`
- **Purpose**: Classic EXA pixmap backend (EXA-managed offscreen + system copy with damage tracking).
- **Important symbols/config**:
  - `exaCreatePixmap_classic`: initializes sys/fb metadata, damage object, valid regions.
  - `exaModifyPixmapHeader_classic`: handles framebuffer-backed headers and pins behavior.
  - `exaDestroyPixmap_classic`, `exaPixmapHasGpuCopy_classic`.
- **Dependencies**: Offscreen allocator, damage/region tracking, fallback prepare-access behavior.
- **Integration role**: Implements `Create/Destroy/ModifyPixmapHeader` and GPU-copy detection for classic mode selected in `exaDriverInit`.
- **Risks**:
  - Header changes can disable damage tracking (intentional for pinned pixmaps), reducing migration flexibility.
  - Large pitch hard cutoff (`>131071`) rejects pixmaps.
- **Study notes**: Compare with `exa_driver.c`/`exa_mixed.c` to see how ownership of pixmap memory changes semantics.

## `sources/graphics/xserver/exa/exa_driver.c`
- **Purpose**: Backend where driver owns pixmap allocation (`EXA_HANDLES_PIXMAPS` without mixed mode).
- **Important symbols/config**:
  - `exaCreatePixmap_driver` uses `CreatePixmap2` or `CreatePixmap`.
  - `exaModifyPixmapHeader_driver` delegates to driver hook when present.
  - `exaDestroyPixmap_driver`, `exaPixmapHasGpuCopy_driver` (via driver `PixmapIsOffscreen`).
- **Dependencies**: Driver-provided allocation/free/header hooks and offscreen-status query.
- **Integration role**: Minimal EXA-side ownership; EXA wraps metadata and access, driver controls storage.
- **Risks**:
  - If driver leaves `devPrivate.ptr` set unexpectedly, EXA interprets pixmap as CPU-accessible/non-offscreen.
  - Correct `sys_ptr/sys_pitch` preservation is crucial for fallback correctness.
- **Study notes**: Focus on pointer ownership transitions around `ModifyPixmapHeader`.

## `sources/graphics/xserver/exa/exa_glyphs.c`
- **Purpose**: Glyph caching and batched compositing pipeline for Render glyph operations.
- **Important symbols/config**:
  - Cache geometry constants: `CACHE_PICTURE_WIDTH`, `GLYPH_BUFFER_SIZE`.
  - Cache structs: `ExaGlyphCacheRec`, hash table with open addressing.
  - Key flow: `exaGlyphs` -> buffer glyphs -> flush to mask/dst via `exaCompositeRects`.
  - Upload preference: `UploadToScreen` fast path; fallback `CompositePicture`.
- **Dependencies**: Render picture APIs, glyph pictures, EXA migration/dirty tracking for cache pixmap updates.
- **Integration role**: High-impact text rendering acceleration path; called when picture `Glyphs` hook wrapped to `exaGlyphs`.
- **Risks**:
  - Eviction must not clobber glyphs already queued in buffer (`ExaGlyphNeedFlush` logic).
  - Cache format compatibility and component-alpha handling are delicate.
- **Study notes**: Verify hash insert/remove invariants and eviction correctness when debugging glyph artifacts.

## `sources/graphics/xserver/exa/exa_migration_classic.c`
- **Purpose**: Classic migration engine between system and framebuffer copies with dirty-region accounting.
- **Important symbols/config**:
  - Core copier: `exaCopyDirty` + `exaCopyDirtyToSys/Fb`.
  - Placement heuristics: `ExaMigrationSmart`, `ExaMigrationGreedy`, `ExaMigrationAlways`.
  - Move operations: `exaDoMoveInPixmap`, `exaDoMoveOutPixmap`, `exaPixmapSave`.
  - Debug correctness checker: `exaAssertNotDirty`.
- **Dependencies**: Damage regions, valid region sets (`validSys`, `validFB`), upload/download hooks, offscreen allocator.
- **Integration role**: Decides residency and sync cost tradeoffs before accel/fallback operations.
- **Risks**:
  - Region growth/complexity management is heuristic; mistakes can cause stale data or perf collapse.
  - Migration decisions depend on score/pinned state; wrong score transitions can thrash.
  - Fallback memcpy path depends on accurate prepare-access mapping.
- **Study notes**: Understand `migrate->as_dst/as_src/pReg` semantics; they drive copy-region minimization.

## `sources/graphics/xserver/exa/exa_migration_mixed.c`
- **Purpose**: Migration/access logic for mixed mode (`EXA_MIXED_PIXMAPS`) where driver pixmaps and CPU copies may coexist.
- **Important symbols/config**:
  - Driver pixmap creation on demand: `exaCreateDriverPixmap_mixed`.
  - Migration coordinator: `exaDoMigration_mixed`.
  - Software fallback reintegration: `exaDamageReport_mixed` and deferred upload (`deferred_mixed_pixmap`).
  - Access fallback path: `exaPrepareAccessReg_mixed`.
- **Dependencies**: Mixed pixmap backend (`exa_mixed.c`), damage tracking, upload/download and prepare-access hooks.
- **Integration role**: Bridges failed direct GPU access to CPU rendering while preserving eventual GPU consistency.
- **Risks**:
  - Deferred destination updates can lag if not flushed at block handler.
  - Dynamic transition from damage-tracked dual-copy to direct GPU-only access is stateful and error-prone.
- **Study notes**: Trace `ExaDoPrepareAccess` failure path carefully; it drives sys-buffer allocation and dirty synchronization.

## `sources/graphics/xserver/exa/exa_mixed.c`
- **Purpose**: Pixmap backend for mixed mode (driver pixmaps + lazy CPU buffers + damage).
- **Important symbols/config**:
  - `exaCreatePixmap_mixed`: initializes minimal state; special-cases scratch and 1x1 pixmaps.
  - `exaModifyPixmapHeader_mixed`: handles geometry/format changes and GPU/system state resets.
  - `exaDestroyPixmap_mixed`, `exaPixmapHasGpuCopy_mixed`.
  - Sharing hooks: `exaSharePixmapBacking_mixed`, `exaSetSharedPixmapBacking_mixed`.
- **Dependencies**: Driver hooks, mixed migration module, damage tracking lifecycle.
- **Integration role**: Storage/state layer consumed by `exa_migration_mixed.c` and generic accel/access wrappers.
- **Risks**:
  - Header changes during mixed residency can invalidate CPU copy and pending deferred state.
  - Driver-private teardown on `pPixData` replacement must stay ordered to avoid leaks/stale pointers.
- **Study notes**: Pay attention to when `score` is forced to `PINNED` and when `sys_ptr` is allocated/freed.

## `sources/graphics/xserver/exa/exa_offscreen.c`
- **Purpose**: EXA offscreen memory allocator/evictor/defragmenter for classic mode memory pool.
- **Important symbols/config**:
  - Area list model: `ExaOffscreenArea` states (`Avail/Removable/Locked`).
  - Allocation path: `exaOffscreenAlloc` with eviction-cost search (`exaFindAreaToEvict`).
  - Lifetime ops: `exaOffscreenFree`, `ExaOffscreenSwapOut/SwapIn`, `exaEnableDisableFBAccess`.
  - Defragmentation: `ExaOffscreenDefragment` with GPU copy-based relocation.
- **Dependencies**: `exaPixmapSave` callback, driver copy hooks for defrag moves, screen swap state.
- **Integration role**: Provides memory residency substrate used by classic migration.
- **Risks**:
  - List/pointer invariants are complex; corruption here is catastrophic.
  - Defrag overlap constraints depend on `EXA_SUPPORTS_OFFSCREEN_OVERLAPS`.
  - Swap-out semantics vary by EXA minor version (`exa_minor < 1` path).
- **Study notes**: Understand area `base_offset` vs aligned `offset`; many calculations depend on this distinction.

## `sources/graphics/xserver/exa/exa_priv.h`
- **Purpose**: Internal EXA private API, structures, macros, and cross-module declarations.
- **Important symbols/config**:
  - `ExaScreenPrivRec`, `ExaPixmapPrivRec`, `ExaGCPrivRec`.
  - Wrapping macros: `wrap`, `unwrap`, `swap`; fallback macros; alignment macros.
  - Migration scores/constants and accel-block flags (`EXA_RANGE_*`).
  - Internal function prototypes for accel/unaccel/migration/mode backends.
- **Dependencies**: Broad X server internals (`damage`, `fb`, `picture`, GC/window/pixmap internals).
- **Integration role**: Shared contract among all EXA `.c` files; centralizes private state layout and helper conventions.
- **Risks**:
  - Macro-heavy indirection (`swap` especially) can hide control flow/state bugs.
  - Private struct field coupling across files means small changes can have wide behavioral effects.
- **Study notes**: Keep this open while reading implementation files; it is the map of state ownership and dispatch paths.

