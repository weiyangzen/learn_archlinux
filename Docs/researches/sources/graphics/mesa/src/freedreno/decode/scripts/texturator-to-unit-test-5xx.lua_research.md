# Research: sources/graphics/mesa/src/freedreno/decode/scripts/texturator-to-unit-test-5xx.lua

Source group: `group-020920-c9784bb11a6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/freedreno/decode/scripts/2d_to_json.lua`
- **Purpose:** Converts decoded cmdstream A2D copy/blit draws into JSON records, mainly for `BLIT_OP_SCALE` operations.
- **Important symbols/configuration:** `r = rnn.init("a750")`; callback hooks `CP_SET_MARKER`, `A6XX_TEX_MEMOBJ`, `draw`, `finish`; JSON fields emitted from `TPL1_A2D_*`, `RB_A2D_*`, `SP_A2D_OUTPUT_INFO`.
- **Dependencies:** `rnn` register DB/object model; draw-callback environment from freedreno decode tooling.
- **Integration role:** Post-processing script for trace analysis pipelines; produces machine-consumable summaries of src/dst format/tile/UBWC/swap/mutability and copy mode.
- **Risks:** Hard-coded GPU DB (`a750`); filtering logic uses hard-coded GMEM address `0x100000`; early `return` inside JSON object emission can leave malformed/partial objects; `A6XX_TEX_MEMOBJ` state is captured but mostly unused in output.
- **Study notes:** Verify JSON validity on filtered draws; compare `RAW_COPY` assertions with real traces; consider moving hard-coded resolve filter to configurable predicates.

## FILE: `sources/graphics/mesa/src/freedreno/decode/scripts/analyze.lua`
- **Purpose:** Cross-generation equivalence mining: finds registers whose unique values correlate with equivalent draw positions across test captures.
- **Important symbols/configuration:** `results[gpuname].tests` and `results[gpuname].regvals`; callbacks `start_cmdstream`, `draw`, `end_cmdstream`, `finish`; `drawlistname()` used as matching key.
- **Dependencies:** `posix` (`basename`, `dirname`), `regs` API (`written`, `val`), `rnn` helpers (`regname`, `regval`).
- **Integration role:** Exploratory reverse-engineering aid to map behavior across Adreno generations by pattern-matching register value occurrence sets.
- **Risks:** Uses sparse/0-based draw indexing (`didx = tblsz(...)`) with mixed `pairs`/`#` semantics; key stability depends on iteration order in `pairs`; scans full register space `0..0xffff` every draw (costly).
- **Study notes:** Deterministic sorting before key generation would improve reproducibility; confirm whether draw ordering in input captures is always aligned across generations.

## FILE: `sources/graphics/mesa/src/freedreno/decode/scripts/parse-submits.lua`
- **Purpose:** Classifies submits as draw batches or blits, tracks MRT/source surfaces, and prints per-submit summaries (draw count, render mode, clears/restores/resolves, depth/stencil usage).
- **Important symbols/configuration:** `r = rnn.init("a630")`; state tables `mrts`, `allmrts`, `sources`, `cleared/restored/resolved`; callbacks `start_submit`, `end_submit`, `CP_SET_MARKER`, `CP_EVENT_WRITE`, `A6XX_TEX_MEMOBJ`, `draw`.
- **Dependencies:** `rnn` register model; submit/draw/event callback framework.
- **Integration role:** Human-readable operational analyzer for command stream segmentation and render-pass behavior.
- **Risks:** Heuristics for submit boundaries and GMEM resolve detection acknowledged as imperfect; hard-coded resolve/blit filter on `0x100000`; mode transition logic can miss edge cases; typo-like `drawmode = Nil` relies on Lua `nil` semantics indirectly.
- **Study notes:** Useful for spotting pass topology regressions; for automation, output would need a structured format and stronger pass-boundary detection.

## FILE: `sources/graphics/mesa/src/freedreno/decode/scripts/sanity-a6xx.lua`
- **Purpose:** Sanity checker for A6xx constant uploads; currently validates `CP_LOAD_STATE6` constant range against stage `CONSTLEN`.
- **Important symbols/configuration:** stage list `stages`; map `cntl_regs`; `constranges` reset per draw; callback `CP_LOAD_STATE6`.
- **Dependencies:** `rnn` (`a630`) for `SP_*_CONST_CONFIG`; decode callback environment.
- **Integration role:** Lightweight validation script intended to catch obvious bad constant programming in traces.
- **Risks:** Declared goal includes overlap detection, but overlap check is not implemented yet; many globals are implicitly non-`local`; noisy `draw!` output on every draw.
- **Study notes:** Next step is implementing `constranges` writes and overlap detection inside `CP_LOAD_STATE6`; this file is a scaffold rather than full sanity suite.

## FILE: `sources/graphics/mesa/src/freedreno/decode/scripts/test.lua`
- **Purpose:** Minimal smoke-test/example script demonstrating callback wiring and register access.
- **Important symbols/configuration:** `r = rnn.init("a630")`; hooks `start_cmdstream`, `draw`, `A6XX_TEX_MEMOBJ`, `end_cmdstream`, `finish`; shows `regs.written/lastval/val` usage.
- **Dependencies:** `rnn`, `regs`, decode callback runtime.
- **Integration role:** Developer debugging aid for quickly inspecting live decoded values during trace replay.
- **Risks:** Not robust or structured; intended for ad hoc output only.
- **Study notes:** Good template for new quick probes when investigating specific registers or packet handlers.

## FILE: `sources/graphics/mesa/src/freedreno/decode/scripts/tex3d-layout.lua`
- **Purpose:** Derives 3D texture mip/layer layout offsets from blit patterns and texture state packets.
- **Important symbols/configuration:** collects `allblits` from `draw(BLIT_OP_SCALE)`; analyzes on `A6XX_TEX_MEMOBJ` with `DEPTH > 1`; helper `minify`; uses `bos.base()` to group addresses by BO.
- **Dependencies:** `posix`, `rnn` (`a630`), `bos` API from decode runtime.
- **Integration role:** Reverse-engineering utility to infer real memory layout properties for 3D textures from command traces.
- **Risks:** Assumes blit order is descending mip/layer as in blob behavior; can be confused by unrelated blits; dimension mismatch path only prints confusion (doesn’t fail hard).
- **Study notes:** Output includes inferred `layersz` and `alignedheight`, useful for validating FDL layout logic against observed hardware usage.

## FILE: `sources/graphics/mesa/src/freedreno/decode/scripts/texturator-to-unit-test-5xx.lua`
- **Purpose:** Converts texturator trace behavior into C test-case blocks for `fd5_layout_test.c`.
- **Important symbols/configuration:** `r = rnn.init("a530")`; records blits from both `CP_EVENT_WRITE(BLIT)` and `CP_BLIT`; emits `.layout`, `.slices`, and `.ubwc_slices`; helper `get_first_blit`, `minify`.
- **Dependencies:** `posix`, `rnn`, `bos`, decode callback runtime.
- **Integration role:** Semi-automated fixture generator feeding freedreno/fdl layout unit tests for A5xx.
- **Risks:** Single-shot behavior (`found_tex`) only emits first texture; relies on heuristic blit association by base+size; may skip valid cases if uploads are not origin-aligned.
- **Study notes:** Strong bridge between empirical traces and unit tests; check generated offsets against manually validated BO dumps when adding new formats.

## FILE: `sources/graphics/mesa/src/freedreno/decode/scripts/texturator-to-unit-test.lua`
- **Purpose:** A6xx counterpart of generator above, producing `fd6_layout_test.c`-style layout blocks (including 3D `size0` inference).
- **Important symbols/configuration:** `r = rnn.init("a630")`; captures both blits and draws as candidate slices; helpers `get_next_blit/get_first_blit/minify`; emits tile/UBWC/sample/layout fields.
- **Dependencies:** `posix`, `rnn`, `bos`, decode callback runtime.
- **Integration role:** Trace-to-test conversion tool for validating A6xx layout calculations against observed upload/render behavior.
- **Risks:** Contains likely bug `blit.ubwc_base = bos.base(blit.uwbc_addr)` (`uwbc_addr` typo) which can break UBWC base handling; same heuristic-association limitations as 5xx script; single texture emission due to `found_tex`.
- **Study notes:** Particularly useful for 3D layout (`.size0`) derivation; fix typo before relying on UBWC diagnostics/output quality.

