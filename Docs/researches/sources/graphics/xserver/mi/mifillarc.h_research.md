# Research: sources/graphics/xserver/mi/mifillarc.h

Source group: `group-022506-9de02201a319`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/mi/meson.build`
- **Purpose:** Defines the `mi` (machine-independent) Xserver static library build unit and installs selected MI headers for Xorg SDK builds.
- **Important symbols/config:** `srcs_mi`, `hdrs_mi`, `libxserver_mi`, `build_xorg`, `xorgsdkdir`; links `common_dep` and `m_dep`.
- **Dependencies:** Meson build system; shared include dir `inc`; Xserver common/math deps.
- **Integration role:** Central aggregation point for MI drawing/input/windowing primitives used by higher DDX layers.
- **Risks:** Source list omissions or order-sensitive compile assumptions can silently drop functionality; header install gated by `build_xorg`.
- **Study notes:** Use this as the map of MI module surface and to scope where functionality lives before deep dives.

### `sources/graphics/xserver/mi/mi.h`
- **Purpose:** Public MI API header exposing drawing, event queue, exposure, screen init, window, and line/arc entry points.
- **Important symbols/config:** `miCopyProc`, `miGetCompositeClip`, many `_X_EXPORT` APIs (`miWideArc`, `miDoCopy`, `mieq*`, `miHandleExposures`, `miScreenInit`, etc.), dash constants `EVEN_DASH`/`ODD_DASH`.
- **Dependencies:** Core server internals (`region.h`, `window.h`, `gc.h`, `input.h`, `cursor.h`, etc.) and X11 protocol/font headers.
- **Integration role:** Contract between MI implementation files and callers in DIX/DDX.
- **Risks:** Very broad include/prototype surface; ABI/API compatibility constraints are high.
- **Study notes:** Treat as index for call graph exploration; pair each prototype with corresponding `.c` file listed in comments.

### `sources/graphics/xserver/mi/miarc.c`
- **Purpose:** Implements wide/zero arc stroking, arc joins/caps, dashed arc decomposition, and span rasterization.
- **Important symbols/config:** `miWideArc`, `miPolyArc`, `miComputeArcs`, `miArcSegment`, `miArcJoin`, `miArcCap`, `miGetArcPts`; many geometry helpers (`tailX`, `computeBound`, `hookX`), static span accumulators (`finalSpans`).
- **Dependencies:** `mifillarc.h` macros, `mifpoly.h` (`ICEIL`), GC ops (`FillSpans`, `PushPixels`, `PolyFillRect`), scratch GC/pixmap paths.
- **Integration role:** Core arc stroke renderer used when GC line width/style requires nontrivial geometry.
- **Risks:** Numerically fragile math, very complex stateful control flow, heavy malloc/realloc patterns, static globals for span staging (not reentrant/thread-friendly).
- **Study notes:** Start from `miPolyArc` → `miWideArc`; then trace dashed splitting (`miComputeArcs`) and final span emission (`newFinalSpan`/`fillSpans`).

### `sources/graphics/xserver/mi/micmap.c`
- **Purpose:** Machine-independent colormap and visual initialization/utilities.
- **Important symbols/config:** `miInstallColormap`, `miUninstallColormap`, `miResolveColor`, `miInitializeColormap`, `miExpandDirectColors`, `miCreateDefColormap`, `miInitVisuals`; internal `miVisuals` list and visual mask defaults.
- **Dependencies:** DIX resource/visual/screen globals (`screenInfo`, `defaultColorVisualClass`, `CreateColormap`, `AllocColor`, private keys).
- **Integration role:** Establishes default colormap + visual/depth tables during screen setup; handles software colormap semantics.
- **Risks:** Global mutable `miVisuals` lifecycle, assumptions around mask defaults and depth/pixmap formats, potential mismatch with driver-provided visuals.
- **Study notes:** For startup issues, inspect call order of `miSetVisualTypes*`, `miSetPixmapDepths`, `miInitVisuals`, then `miCreateDefColormap`.

### `sources/graphics/xserver/mi/micmap.h`
- **Purpose:** Public declarations/macros for MI colormap/visual helpers.
- **Important symbols/config:** `GetInstalledmiColormap`/`SetInstalledmiColormap`, `micmapScrPrivateKey`, visual class mask macros, depth thresholds (`MAX_PSEUDO_DEPTH`, `MIN_TRUE_DEPTH`).
- **Dependencies:** `colormapst.h`, DIX private storage API.
- **Integration role:** Header contract used by screen init and colormap handlers.
- **Risks:** Macro-based private access is unchecked; misuse can cause type/lifetime bugs.
- **Study notes:** Keep aligned with `micmap.c` private key registration and default-mask policy.

### `sources/graphics/xserver/mi/micoord.h`
- **Purpose:** Endianness-aware coordinate packing/unpacking helpers for `int`-encoded `(x,y)`.
- **Important symbols/config:** `intToCoord`, `coordToInt`, `intToX`, `intToY`, conditioned on `IMAGE_BYTE_ORDER`.
- **Dependencies:** `servermd.h` byte-order constants.
- **Integration role:** Lightweight utility for performance-sensitive coordinate transport in MI paths.
- **Risks:** Sign-extension and 16-bit truncation assumptions; sensitive to coordinate range.
- **Study notes:** Verify callers expect 16-bit semantics and host byte-order behavior.

### `sources/graphics/xserver/mi/micopy.c`
- **Purpose:** Implements copy-region/copy-area clipping and overlap-safe ordering logic.
- **Important symbols/config:** `miCopyRegion`, `miDoCopy`, `careful`, `reverse`, `upsidedown`, `fastSrc`, `fastDst`, `fastExpose`.
- **Dependencies:** Region API, drawable/window internals, GC composite clip, source validation, exposure handling (`miHandleExposures`).
- **Integration role:** Shared copy pipeline behind blit/copy operations across drawables.
- **Risks:** Complex clip-mode branching (`IncludeInferiors`, pixmap/window fast paths), temporary box reordering allocations, exposure correctness edge cases.
- **Study notes:** Trace with overlap scenarios (same drawable, negative `dx/dy`) and with/without client clip to understand ordering guarantees.

### `sources/graphics/xserver/mi/midash.c`
- **Purpose:** Advances dash pattern state by distance.
- **Important symbols/config:** `miStepDash`, `pDashIndex`, `pDashOffset`, `totallen`.
- **Dependencies:** Minimal; uses dash list data from GC line state.
- **Integration role:** Utility consumed by dashed line/arc rendering logic.
- **Risks:** Relies on non-empty, non-zero dash arrays from caller.
- **Study notes:** Useful to reason about phase continuity across segmented primitives.

### `sources/graphics/xserver/mi/midispcur.c`
- **Purpose:** Machine-independent software cursor realization, save-under/restore, and screen/device cursor drawing.
- **Important symbols/config:** `miDCInitialize`, `miDCPutUpCursor`, `miDCSaveUnderCursor`, `miDCRestoreUnderCursor`, `miDCDeviceInitialize/Cleanup`; privates `miDCScreenKeyRec`, `miDCDeviceKeyRec`.
- **Dependencies:** Sprite/pointer stack (`miSprite*`, `mipointer`), GC/pixmap ops, Render pictures for ARGB cursors (`CreatePicture`, `CompositePicture`).
- **Integration role:** Fallback/general cursor compositor when hardware cursor paths are absent or abstracted.
- **Risks:** Per-screen/per-device resource lifecycle is intricate; mixed core+Render paths can diverge; potential leaks if init/cleanup ordering breaks.
- **Study notes:** Follow resource ownership in `miDCSwitchScreenCursor` and device cleanup loops across `screenInfo.numScreens`.

### `sources/graphics/xserver/mi/mieq.c`
- **Purpose:** Machine-independent input event queue implementation and dispatch.
- **Important symbols/config:** Queue sizing constants (`QUEUE_INITIAL_SIZE`, `QUEUE_MAXIMUM_SIZE`), `mieqInit/Fini`, `mieqEnqueue`, `mieqProcessInputEvents`, `mieqSetHandler`, callback-on-drained API.
- **Dependencies:** Input locking, device hierarchy (`GetMaster`, floating/master/slave logic), screen saver/DPMS hooks, event structs/protocol types.
- **Integration role:** Central buffering and ordering point between drivers and device event processing.
- **Risks:** Overflow/drop behavior under stalls, lock-sensitive code paths, recursive processing guard, motion event coalescing tradeoffs.
- **Study notes:** For latency/drops, inspect growth limits and backtrace reporting; for semantics, study `CopyGetMasterEvent` and custom handler override behavior.

### `sources/graphics/xserver/mi/miexpose.c`
- **Purpose:** Computes/paints exposure regions and emits Expose events.
- **Important symbols/config:** `miHandleExposures`, `miSendExposures`, `miWindowExposures`, `miPaintWindow`, `miClearDrawable`, `RECTLIMIT`.
- **Dependencies:** Region ops, window clip/shape APIs, GC client clip, screen `PaintWindow`, PANORAMIX conditionals.
- **Integration role:** Shared exposure subsystem for copy/scroll and window repaint workflows.
- **Risks:** Many coordinate-space translations (drawable vs screen), rectangle compaction heuristic (`RECTLIMIT`) can alter granularity, shaped-window special cases.
- **Study notes:** Validate exposure correctness by tracking region transforms step-by-step and checking background painting side effects.

### `sources/graphics/xserver/mi/mifillarc.c`
- **Purpose:** Implements filled ellipse/arc/pieslice rasterization into spans.
- **Important symbols/config:** `miPolyFillArc`, integer vs double paths (`miFillEllipseI/D`, `miFillArcSliceI/D`), slice setup (`miFillArcSliceSetup`), `MAX_SPANS_PER_LOOP`.
- **Dependencies:** `mifillarc.h` scan-conversion macros, GC `FillSpans`, X arc protocol semantics.
- **Integration role:** Fill counterpart to stroked arc code (`miarc.c`), used by PolyFillArc request handling.
- **Risks:** Large span counts/memory pressure, tricky angle normalization, precision differences between integer/double algorithms.
- **Study notes:** Entry is `miPolyFillArc`; choose path via `miCanFillArc` and full-circle checks.

### `sources/graphics/xserver/mi/mifillarc.h`
- **Purpose:** Shared structs/macros for arc/ellipse scan conversion.
- **Important symbols/config:** `FULLCIRCLE`, `miFillArcRec/miFillArcDRec`, `miArcSliceRec`, core macros (`MIFILLARCSETUP`, `MIFILLARCSTEP`, `MIARCSLICE*`, `MIWIDEARCSETUP`).
- **Dependencies:** Consumers in `mifillarc.c` and `miarc.c`.
- **Integration role:** Macroized performance-critical geometry stepping logic.
- **Risks:** Macro side effects and readability/maintainability hazards; type-width sensitivity.
- **Study notes:** Understand macro invariants before modifying any arc rasterization behavior.

### `sources/graphics/xserver/mi/mifpoly.h`
- **Purpose:** Minimal polygon helper utilities.
- **Important symbols/config:** `_X_INLINE int ICEIL(double x)`.
- **Dependencies:** `Xfuncproto.h`.
- **Integration role:** Used by arc/polygon code for consistent integer ceiling behavior with negative values.
- **Risks:** Subtle rounding semantics can affect pixel coverage.
- **Study notes:** Verify `ICEIL` assumptions when auditing off-by-one rendering artifacts.

### `sources/graphics/xserver/mi/migc.c`
- **Purpose:** Generic GC lifecycle and clip/composite-clip management.
- **Important symbols/config:** `miDestroyGC`, `miDestroyClip`, `miChangeClip`, `miCopyClip`, `miComputeCompositeClip`; `miChangeGC`/`miCopyGC` are no-op defaults.
- **Dependencies:** Region APIs, window clipping (`NotClippedByChildren`), pixmap bounds.
- **Integration role:** Shared GC backend behavior used by multiple draw ops.
- **Risks:** Ownership toggling via `freeCompClip` and region aliasing is error-prone; frequent translate/intersect operations must stay balanced.
- **Study notes:** Composite clip bugs usually trace to incorrect translate/untranslate or wrong `freeCompClip` state transitions.

### `sources/graphics/xserver/mi/migc.h`
- **Purpose:** Public prototypes for MI GC helpers.
- **Important symbols/config:** Declares clip/GC lifecycle APIs used by DIX/DDX.
- **Dependencies:** GC/drawable core types.
- **Integration role:** Header boundary for `migc.c`.
- **Risks:** Signature drift vs implementation can break ABI consumers.
- **Study notes:** Keep in sync whenever clip semantics APIs evolve.

### `sources/graphics/xserver/mi/miglblt.c`
- **Purpose:** Machine-independent glyph blit for poly/image text drawing.
- **Important symbols/config:** `miPolyGlyphBlt`, `miImageGlyphBlt`; scratch 1bpp pixmap+GC strategy; background fill then glyph push for image text.
- **Dependencies:** Font metrics/glyph APIs (`libxfont2`, `dixfontstr`), GC ops (`PutImage`, `PushPixels`, `PolyFillRect`), scratch GC/pixmap allocation.
- **Integration role:** Fallback text rendering path independent of hardware acceleration.
- **Risks:** Per-glyph conversion overhead, temporary buffer allocations, assumptions about glyph bit/byte order and padding.
- **Study notes:** Performance tuning should focus on scratch object reuse and glyph data format conversion hotspots.

