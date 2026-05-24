# Research: sources/graphics/xserver/mi/miwideline.c

Source group: `group-022508-914b6607b664`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/mi/miwideline.c`

- **Purpose**: Core software rasterizer for non-zero-width polylines/dashed lines in MI X server code, including joins/caps (miter/bevel/round/projecting), span generation, and overlap-safe pixel coverage.
- **Important symbols/configuration**:
  - `Spans`, `SpanGroup`, `SpanDataRec` manage deferred span accumulation and de-dup.
  - `miSpansCarefulRop` / `miSpansEasyRop` decide whether spans must be grouped/subtracted for correct ROP semantics.
  - Main entry points: `miWideLine`, `miWideDash`, `miPolylines`.
  - Geometry builders: `miPolyBuildEdge`, `miPolyBuildPoly`, `miWideSegment`, `miWideDashSegment`, `miLineArc`, `miLineJoin`, `miLineProjectingCap`.
- **Dependencies**: GC ops (`FillSpans`, `PolyFillRect`, `PolyPoint`), GC mutation (`ChangeGC`, `ValidateGC`), MI math/macros (`ICEIL`, `SQSECANT`), region/window GC structs.
- **Integration role**: This is the high-level wide-line backend used by `miPolylines`; it bridges vector geometry to raster spans and delegates final paint to device GC ops.
- **Risks**:
  - Heavy dynamic allocation/reallocation in span grouping; many OOM paths and complex ownership.
  - Numerically sensitive float/int mixed geometry (joins/caps, miter limit).
  - Correctness depends on subtle overlap subtraction (`miSubtractSpans`) and sorting/uniquifying.
  - Suspicious calls in `miLineProjectingCap` use `xorgi, xorgi` where `xorgi, yorgi` is expected for `miPolyBuildEdge` in two branches; worth targeted verification.
- **Study notes**: Read flow in this order: `miPolylines` -> `miWideLine`/`miWideDash` -> `miWideSegment`/`miWideDashSegment` -> `miFillPolyHelper` -> span-group finalize (`miCleanupSpanData`/`miFillUniqueSpanGroup`).

---

## FILE: `sources/graphics/xserver/mi/miwideline.h`

- **Purpose**: Shared types/constants/macros for wide-line polygon/edge/cap/join math.
- **Important symbols/configuration**:
  - `PolyEdgeRec`, `PolyVertexRec`, `PolySlopeRec`, `LineFaceRec`.
  - `SQSECANT` miter limit constant (`1/sin^2(11/2)`).
  - `MILINESETPIXEL` / `MILINERESETPIXEL` macros temporarily retarget GC foreground pixel.
- **Dependencies**: `mifpoly.h` (`ICEIL`), GC mutation APIs (`ChangeGC`, `ValidateGC`), `NullClient`.
- **Integration role**: Contract header for `miwideline.c` internals and related MI line/arcs code.
- **Risks**: Pixel-switch macros mutate GC state inline; misuse or early-return paths can leave inconsistent GC if not balanced.
- **Study notes**: Track `LineFaceRec` fields (`xa/ya/dx/dy/k`) while reading join/cap code; they carry most geometric state.

---

## FILE: `sources/graphics/xserver/mi/miwindow.c`

- **Purpose**: MI window-system mechanics: clearing backgrounds, marking/validating overlap damage, move/resize/shape updates, exposure handling, and pointer hit-testing traversal.
- **Important symbols/configuration**:
  - Core routines: `miMoveWindow`, `miResizeWindow`, `miSetShape`, `miChangeBorderWidth`.
  - Validation/exposure pipeline: `miMarkWindow`, `miMarkOverlappedWindows`, `miHandleValidateExposures`, `miRecomputeExposures`.
  - Input hit-testing: `miSpriteTrace`, `miXYToWindow`.
- **Dependencies**: Region API (`Region*` ops), window tree traversal (`TraverseTree`), screen hooks (`MarkOverlappedWindows`, `ValidateTree`, `HandleExposures`, `CopyWindow`, `PostValidateTree`, `PaintWindow`, `WindowExposures`), shape/input extensions.
- **Integration role**: Central orchestration layer between structural window changes and rendering/input subsystems.
- **Risks**:
  - High state complexity across `valdata`, gravity buckets, and region lifetime.
  - Correctness sensitive to ordering of mark/validate/copy/exposure callbacks.
  - Many branches with temporary regions; leak/use-after-free risks if modified carelessly.
- **Study notes**: Follow one full path (`miResizeWindow`) with a timeline: mark -> recompute geometry -> validate tree -> copy gravitated bits -> recompute exposures -> handle exposures.

---

## FILE: `sources/graphics/xserver/mi/mizerarc.c`

- **Purpose**: Zero-width arc rasterization (solid and dashed), including partial-angle masking and quadrant/octant stepping.
- **Important symbols/configuration**:
  - Entry point: `miZeroPolyArc`.
  - Setup engine: `miZeroArcSetup` computes integer stepping parameters/masks from `xArc`.
  - Point emitters: `miZeroArcPts` (solid), `miZeroArcDashPts` (dash partition into even/odd).
  - Constants/macros: `FULLCIRCLE`, `OCTANT`, `Dsin`/`Dcos`, `EPSILON45`.
- **Dependencies**: `mizerarc.h` stepping macros (`MIARC*`), GC ops (`PolyPoint`, `FillSpans`), dash stepping (`miStepDash`), wide-arc fallback (`miWideArc`), GC state mutation for double-dash bg.
- **Integration role**: Fast path for “small-enough or circular” zero arcs; falls back to wide-arc path otherwise.
- **Risks**:
  - Complex angle normalization/mask logic around wraparound and near-45° boundaries.
  - Dashed arc continuity (`DashInfo`) is stateful across arc batches and easy to break.
  - Mixed fill-style behavior toggles between `PolyPoint` and `FillSpans`.
- **Study notes**: Validate with edge cases: `width=0/height=0`, full 360, negative `angle2`, and dashed arcs crossing quadrant boundaries.

---

## FILE: `sources/graphics/xserver/mi/mizerarc.h`

- **Purpose**: Data structures and stepping macros for zero-arc rasterization algorithm.
- **Important symbols/configuration**:
  - `miZeroArcPtRec`, `miZeroArcRec` carry incremental ellipse state and mask points.
  - `miCanZeroArc` threshold (`<=800`) governs zero-arc eligibility.
  - Macros `MIARCSETUP`, `MIARCOCTANTSHIFT`, `MIARCSTEP`, `MIARCCIRCLESTEP` implement core incremental math.
- **Dependencies**: Used directly by `mizerarc.c`; expects `xArc` and MI-export conventions.
- **Integration role**: Encapsulates arc stepping logic so renderer code stays loop-oriented.
- **Risks**: Macro-heavy flow obscures control/data dependencies; difficult to debug and prone to subtle side effects.
- **Study notes**: Expand macros mentally (or with preprocessor) when auditing numeric correctness.

---

## FILE: `sources/graphics/xserver/mi/mizerclip.c`

- **Purpose**: Specialized Bresenham-consistent line clipping (`miZeroClipLine`) for zero-width line rasterization.
- **Important symbols/configuration**:
  - Large derivation comment defines 16 clipping equations preserving Bresenham error invariants.
  - Bit-encoded equation terms (`T_*`) and assembled equations (`EQN1..EQN8B`).
  - Octant helpers (`IsXMajorOctant`, etc.) and endpoint swapping macros.
- **Dependencies**: `miline.h` for octant/outcode flags and `MIOUTCODES`; used by zero-line drawing.
- **Integration role**: Mathematical core ensuring clipped segments render identically to unclipped Bresenham traversal.
- **Risks**:
  - Very branchy equation selection; regression risk high if refactored.
  - Relies on unsigned arithmetic bounds assumptions from the derivation.
- **Study notes**: When testing, compare clipped vs unclipped render equivalence across all octants and bias bits.

---

## FILE: `sources/graphics/xserver/mi/mizerline.c`

- **Purpose**: Zero-width line renderer (`miZeroLine`) that emits spans (or batches) while preserving pixel-exact Bresenham behavior under clipping and coordinate modes.
- **Important symbols/configuration**:
  - Entry points: `miZeroLine`, `miZeroDashLine` (currently a width-1 wide-dash shim).
  - `MI_OUTPUT_POINT` coalesces adjacent points on same scanline into spans.
  - Uses line bias (`miGetZeroLineBias`) and octant/error fixup macros.
- **Dependencies**: `mizerclip.c` (`miZeroClipLine`), `miline.h` macros (`CalcLineDeltas`, `FIXUP_ERROR`, `SetYMajorOctant`, `MIOUTCODES`), GC `FillSpans`.
- **Integration role**: Fast path for `gc->lineWidth == 0`; dispatched from `miPolylines`.
- **Risks**:
  - Temporary behavior in `miZeroDashLine` mutates `pgc->lineWidth` in place; fragile if re-entrancy/concurrency assumptions change.
  - Cap-not-last and closed-polyline endpoint logic is subtle and easy to regress.
- **Study notes**: Key execution path: setup clip bounds -> per-segment delta/octant -> optional `miZeroClipLine` -> span emission -> endpoint/cap fixup.

