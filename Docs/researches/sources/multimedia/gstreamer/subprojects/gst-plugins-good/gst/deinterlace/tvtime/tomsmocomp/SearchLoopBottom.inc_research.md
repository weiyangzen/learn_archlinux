# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/tomsmocomp/SearchLoopBottom.inc

Source group: `group-024979-5a7e3242473a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `SearchLoop0A.inc`
- **Purpose:** Adds the center-candidate match pass for motion search and slightly biases scores toward “no motion” before evaluating center old/new-field averages.
- **Important symbols/config:** `IS_SSE2` selects `xmm7` vs `mm7`; `_ONES` is added with `paddusb`; `MERGE4PIXavg(...)` performs candidate merge/scoring.
- **Dependencies:** Relies on `MERGE4PIXavg` macro definitions from `tomsmocompmacros.h` and register conventions established in `SearchLoopTop.inc`.
- **Integration role:** Typically included near end of search candidate expansion, just before final selection/clamp in `SearchLoopBottom.inc`.
- **Risks:** Saturating add bias (`paddusb`) can hide small true differences when score lanes are already near 255.

### `SearchLoopBottom.inc`
- **Purpose:** Finalizes per-pixel decision (weave vs bob/best), clamps output, stores destination pixels, advances pointers, and closes asm/C loop bodies.
- **Important symbols/config:** `SKIP_SEARCH`, `DONT_USE_STRANGE_BOB`, `USE_VERTICAL_FILTER`, `V_PMINUB`, `V_PMAXUB`, `V_PAVGB`, `V_MOVNTQ`, thresholds/constants (`_FOURS`, `_TENS`, `_Min_Vals`, `_Max_Vals`).
- **Dependencies:** Consumes `mm4..mm7` state produced by prior search includes and bob includes; depends on operand bindings/macros from `SearchLoopTop.inc`.
- **Integration role:** Tail block paired with `SearchLoopTop.inc` in each `Search_Effort_*` function.
- **Risks:** Contains a `//FIXME: XDX or XAX!!` note in vertical-filter store path; C fallback shows suspicious expression `MIN (diff[1] - 10)` (likely typo/macro misuse); heavy inline asm clobber complexity increases portability/debug risk.

### `SearchLoopEdgeA.inc`
- **Purpose:** Adds even-address horizontal edge candidates at ±2 pixels (byte offsets ±4 for YUY2 packing), including diagonal pairings across fields.
- **Important symbols/config:** Six `MERGE4PIXavg` calls with `XDI/XSI/XCX` addressing.
- **Dependencies:** Uses YUY2 byte-layout assumptions and merge macro scoring state (`best`/`weights` registers).
- **Integration role:** Used in higher search-effort modes (5x3/7x3/Max variants) to widen search window.
- **Risks:** Strongly format-specific; wrong pixel-format use would invalidate chroma/luma assumptions.

### `SearchLoopEdgeA8.inc`
- **Purpose:** Extends even-address search to ±4 pixels (byte offsets ±8), adding farther horizontal/diagonal motion candidates.
- **Important symbols/config:** Same pattern as `SearchLoopEdgeA.inc`, but doubled offsets.
- **Dependencies:** Same merge/scoring macro pipeline and YUY2 assumptions.
- **Integration role:** Included in `Search_Effort_Max*` to expand to 9x3 search area.
- **Risks:** Larger offsets raise boundary-safety reliance on outer loop setup (`Last8` and start/end handling).

### `SearchLoopOddA.inc`
- **Purpose:** Adds odd-address ±1 pixel candidate comparisons where chroma is considered unreliable in YUY2 odd positions.
- **Important symbols/config:** Four `MERGE4PIXavg` calls plus include of `SearchLoopOddA2.inc`.
- **Dependencies:** Depends on macro scoring and subsequent chroma masking/reset flow (`RESET_CHROMA` used by callers).
- **Integration role:** Baseline odd-position candidate expansion for mid/high search effort.
- **Risks:** Odd-byte luma/chroma interpretation is fragile; comments explicitly warn chroma matches are not used.

### `SearchLoopOddA2.inc`
- **Purpose:** Completes odd-address neighborhood by adding left/right same-line pair matches.
- **Important symbols/config:** Two `MERGE4PIXavg` calls at `±2` byte offsets with `XCX` stride.
- **Dependencies:** Included by `SearchLoopOddA.inc` and some lower-effort functions directly.
- **Integration role:** Minimal odd-search increment (used even at lower effort level 3).
- **Risks:** Small but critical piece; omission changes search-effort behavior materially.

### `SearchLoopOddA6.inc`
- **Purpose:** Adds odd-address ±3 pixel search (byte offsets ±6), including diagonal and same-line candidates.
- **Important symbols/config:** Six `MERGE4PIXavg` calls with ±6 offsets.
- **Dependencies:** Same register/macro pipeline as other odd/even search fragments.
- **Integration role:** Used in high-effort (21/Max) modes for wider odd-pixel exploration.
- **Risks:** Increased search width can increase false matches/noise if threshold tuning is weak.

### `SearchLoopOddAH.inc`
- **Purpose:** Legacy half-pel vertical averaging search for odd addresses using explicit `__asm` block and `MERGE4PIXavgH`.
- **Important symbols/config:** `MERGE4PIXavgH(...)` with four-address inputs; comments indicate v-half-pel behavior.
- **Dependencies:** Requires macro expansion compatible with this inline-assembly style.
- **Integration role:** Appears as an alternate/legacy form; modern GNU-style path seems to use `SearchLoopOddAH2.inc`.
- **Risks:** Mixed asm dialect (`__asm { ... }`) is compiler-specific (MSVC-style), reducing portability.

### `SearchLoopOddAH2.inc`
- **Purpose:** Adds odd-address vertical half-pel candidate pairs for left/right directions.
- **Important symbols/config:** Two `MERGE4PIXavgH` macro invocations over `XDI/XSI` with `XCX`.
- **Dependencies:** Uses half-pel merge macro and prior scoring registers.
- **Integration role:** Included in effort levels 5/11/13/19 to refine subpixel motion estimation.
- **Risks:** Half-pel averaging can smooth detail; quality depends on score bias and thresholds.

### `SearchLoopTop.inc`
- **Purpose:** Core loop prologue/body scaffold for each search effort: initializes pointers/constants, emits first/last simple bob writes, enters per-8-byte search loop, and sets up asm operands/clobbers.
- **Important symbols/config:** `DBL_RESIZE`, `USE_FOR_DSCALER`, `USE_VERTICAL_FILTER`, `TopFirst`, `IS_C`; constants `DiffThres`, `Max_Mov`, `YMask`, `UVMask`, `TENS`, `FOURS`, `ONES`, `ShiftMask`; macro operand aliases `_pBob` etc.
- **Dependencies:** Includes either `StrangeBob.inc` or `WierdBob.inc`; expects macros from `tomsmocompmacros.h`; paired with `SearchLoopBottom.inc`.
- **Integration role:** Shared top half of all `Search_Effort_*` implementations generated in `TomsMoCompAll2.inc`.
- **Risks:** High complexity and many compile-time paths; inline asm register constraints are brittle; snippet shows likely typo/quirk areas in C fallback edge handling.

### `SearchLoopVA.inc`
- **Purpose:** Adds vertical-only center-line candidates (up/down pairing) at even addresses.
- **Important symbols/config:** Two `MERGE4PIXavg` calls using `XCX*2` stride offsets.
- **Dependencies:** Merge macro plus current register-scoring state.
- **Integration role:** Included in many effort levels (9 and above) as central vertical motion probe.
- **Risks:** Limited directional model (vertical only) can miss diagonal motion without companion edge/odd searches.

### `SearchLoopVAH.inc`
- **Purpose:** Adds vertical half-pel averaged center-line candidates at even addresses.
- **Important symbols/config:** Two `MERGE4PIXavgH` calls using four source addresses each.
- **Dependencies:** Half-pel merge macro, stride assumptions, scoring registers.
- **Integration role:** Used in higher efforts (13/19) to improve subpixel matching.
- **Risks:** Additional averaging can trade sharpness for stability; sensitive to noisy interlaced sources.

### `StrangeBob.inc`
- **Purpose:** Alternative bob estimator with conditional directional rules (thresholded structure tests) before entering wider search scoring.
- **Important symbols/config:** `DiffThres`, `Max_Mov`, `YMask`, `UVMask`, `Min_Vals`, `Max_Vals`, `SKIP_SEARCH`; SIMD uses `mm5/mm6/mm7` as mask/best/diff state.
- **Dependencies:** Requires SIMD helper macros (`V_PAVGB`, `V_PMINUB`, `V_PMAXUB`) and shared register conventions from `SearchLoopTop.inc`.
- **Integration role:** Enabled by `USE_STRANGE_BOB`; selected by runtime `self->strange_bob` dispatch in `TomsMoCompAll.inc`.
- **Risks:** Rule-heavy branching (or branchless mask emulation) is harder to reason about and tune; C path mirrors asm and may diverge subtly over time.

### `TomsMoCompAll.inc`
- **Purpose:** Top-level integration unit: defines function naming macros by SIMD flavor, includes generated search-effort functions, and implements GStreamer deinterlace method dispatch logic.
- **Important symbols/config:** `SEFUNC`, `USE_STRANGE_BOB`, `TopFirst`, `BUILD_X86_ASM`, runtime knobs `search_effort` and `strange_bob`.
- **Dependencies:** GStreamer deinterlace API/types (`GstDeinterlaceMethod*`, history frames/flags, `Fieldcopy`), plus `TomsMoCompAll2.inc` for generated implementations.
- **Integration role:** Bridges plugin runtime state/history buffers to algorithm-specific search kernels.
- **Risks:** Many compile-time/runtime combinatorics; fallback behavior depends on frame history count and field flag handling correctness.

### `TomsMoCompAll2.inc`
- **Purpose:** Generates all `Search_Effort_*` inline functions (normal and StrangeBob variants) by composing include fragments.
- **Important symbols/config:** `SEARCH_EFFORT_FUNC(n)` macro, effort tiers `0,1,3,5,9,11,13,15,19,21,Max`, optional `SKIP_SEARCH`, `USE_STRANGE_BOB`.
- **Dependencies:** Structural dependence on `SearchLoopTop.inc`, `SearchLoopBottom.inc`, and all search fragment includes (`Odd/Edge/VA/...`).
- **Integration role:** Defines algorithm effort ladder used by runtime dispatch in `TomsMoCompAll.inc`.
- **Risks:** Include-driven codegen is hard to audit; changes in one fragment can silently affect many effort levels.

### `WierdBob.inc`
- **Purpose:** Default bob candidate generator (“weird bob”) choosing among directional averages by minimum absolute difference, then producing bounds for later clipping.
- **Important symbols/config:** Uses `YMask/UVMask`, `Max_Mov`, `Min_Vals/Max_Vals`, `SKIP_SEARCH`; maintains best candidate in `mm6`, score in `mm7`.
- **Dependencies:** SIMD helper macros and shared asm register contract from surrounding loop.
- **Integration role:** Included by `SearchLoopTop.inc` unless `USE_STRANGE_BOB` is defined.
- **Risks:** File name typo (`Wierd` vs `Weird`) can cause discoverability issues; duplicated `k,m` block in C path suggests maintenance debt and potential logic drift.

### `tomsmocompmacros.h`
- **Purpose:** Central macro layer abstracting SIMD instruction differences (MMX/MMXEXT/3DNOW/SSE2) and defining merge/reset primitives used throughout search code.
- **Important symbols/config:** `SIMD_TYPE`, `V_PAVGB`, `V_PMAXUB`, `V_PMINUB`, `V_MOVNTQ`, `MERGE4PIXavg`, `MERGE4PIXavgH`, `RESET_CHROMA`, `IS_SSE2`.
- **Dependencies:** Consumed by all asm-based include fragments; expects caller-defined operand aliases like `_ShiftMask`, `_UVMask`.
- **Integration role:** Enables one algorithm source to target multiple x86 SIMD generations via macro expansion.
- **Risks:** Macro-heavy stringized asm is error-prone and difficult to debug; behavior differences across SIMD backends can introduce subtle output variation.

### Cross-file study notes
- Search effort is built by **progressively adding include fragments**; understanding quality/perf tradeoffs means mapping each effort tier to included candidate sets.
- The algorithm keeps two key SIMD states: **best pixel candidate** and **best score/weight**, repeatedly updated by `MERGE4PIX*`.
- There are two bob initializers (`WierdBob` vs `StrangeBob`) and both feed the same downstream search/selection pipeline.
- Key safety/quality controls are **motion thresholds** (`DiffThres`, `Max_Mov`) and **post-selection clipping** (`Min_Vals`, `Max_Vals`).
- Highest maintenance risk is the **dual C + inline-asm implementations** with many preprocessor branches; parity testing is essential when touching logic.

