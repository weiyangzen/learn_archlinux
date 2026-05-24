# Research: sources/multimedia/ffmpeg/libavcodec/aarch64/h26x/qpel_neon.S

Source group: `group-023416-d4132a80254a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/h26x/qpel_neon.S`

**Purpose**
- AArch64 NEON (and optional I8MM) implementations of H.26x quarter-pel interpolation paths for 8-bit decode output.
- Covers HEVC and VVC variants for horizontal (`h`), vertical (`v`), combined (`hv`), uni-pred, bi-pred, and weighted uni-pred kernels across many block widths (4..64, plus VVC 128 where relevant).

**Important symbols / configuration**
- `HEVC_MAX_PB_SIZE=64`, `VVC_MAX_PB_SIZE=128` drive fixed internal strides and scratch layout.
- Filter tables: `qpel_filters` (signed taps), `qpel_filters_abs` (absolute taps for byte-domain mul/sub trick).
- Core compute macros: `calc_qpelb`, `calc_qpelb2`, `calc_qpelh`, `calc_qpelh2`, `calc_all`, `calc_all2`.
- Large generator macros: `put_hevc`, `qpel_uni_hv`, `qpel_hv`, `qpel_uni_w_hv`, `qpel_bi_hv`.
- Conditional path: `#if HAVE_I8MM` enables dot-product (`usdot`) optimized kernels.

**Dependencies**
- Relies on `libavutil/aarch64/asm.S` for ABI/function scaffolding (`function/endfunc`, `movrel`, link-register signing/validation macros).
- Depends on H.26x DSP calling conventions and argument layouts (different register maps for `qpel`, `qpel_uni`, `qpel_bi`).
- Cross-calls many local helper functions (e.g., width-24/48 split into 16/8 or 32/16 calls).

**Integration role**
- This is the hot-path interpolation backend used by HEVC/VVC motion compensation in AArch64 builds.
- Produces either intermediate 16-bit buffers or final 8-bit pixels depending on variant, matching decode pipeline stages.
- VVC functions mostly mirror HEVC naming/shape but use different max-block assumptions and sometimes distinct filter-loading behavior.

**Risks / gotchas**
- Heavy macro metaprogramming and register aliasing (`.req/.unreq`) make correctness fragile during edits.
- Many routines assume specific width classes and internal stride math; misuse from caller side would corrupt output.
- Several stack-scratch pipelines allocate large temporary buffers and manually preserve/restore LR/SP; sensitive to ABI mistakes.
- Mixed sign/rounding stages differ by path (`#6`, `#7`, `#12` shifts; `sqrshrun` vs `sqshrn` etc.); accidental unification can break bit-exactness.
- Explicit note exists: HEVC `qpel_vx` sign-pattern shortcut doesn’t apply to VVC filters.
- One in-file warning (`// todo: reads #32 bytes`) flags potential over-read assumptions that need boundary auditing.

**Study notes**
- Best entry points: read macro definitions first, then one family (`put_hevc qpel`) end-to-end before uni/bi/weighted variants.
- Track data domain transitions explicitly: byte-domain taps vs int16 intermediate vs final uint8 narrowing.
- For validation, compare HEVC vs VVC twins and neon vs neon_i8mm twins to isolate intended deltas.

---

## `sources/multimedia/ffmpeg/libavcodec/aarch64/h26x/sao_neon.S`

**Purpose**
- AArch64 NEON SAO (Sample Adaptive Offset) filters for H.26x 8-bit decoding.
- Implements band-offset and edge-offset filters for HEVC and VVC, with 8x8 and 16x16-class kernels.

**Important symbols / configuration**
- Stride constants include codec max PU plus padding:
  - `HEVC_SAO_STRIDE = 2*64 + AV_INPUT_BUFFER_PADDING_SIZE`
  - `VVC_SAO_STRIDE = 2*128 + AV_INPUT_BUFFER_PADDING_SIZE`
- Direction lookup tables:
  - `.Lhevc_sao_edge_pos` / `.Lvvc_sao_edge_pos` map EO mode to neighbor stride delta (horizontal, vertical, 45°, 135°).
- Band filter builds a 32-entry byte lookup table on stack from `sao_offset_val` and `sao_left_class`.
- Edge filter computes `sign(cur-prev)+sign(cur-next)` and maps it to offset class via table lookup.

**Dependencies**
- Same `libavutil/aarch64/asm.S` function/macro infrastructure.
- Expects upstream SAO control parameters (`eo`, offsets, width/height, strides) already validated by codec logic.
- VVC entry points mostly reuse HEVC bodies with different stride base/table selection.

**Integration role**
- Post-reconstruction in-loop filtering stage after prediction/transform phases, improving visual quality and compression efficiency.
- Provides SIMD-accelerated replacement for scalar SAO in AArch64 decoder paths.

**Risks / gotchas**
- Band-offset stack table stores signed offsets as bytes; relies on later signed-extension interpretation.
- Width handling differs: 16x16 path rounds width up to 16-byte chunks and adjusts per-line stride deltas.
- Edge filters assume padded source neighborhoods (uses `src ± edge_pos` loads); incorrect border setup would break safety/correctness.
- EO class reorder (`[1,2,0,3,4]`) is subtle and easy to regress if refactoring.

**Study notes**
- Start with `ff_hevc_sao_edge_filter_16x16_8_neon`: it shows the canonical EO math and table mapping clearly.
- Then compare 8x8 versions to understand line-pair processing and pointer stride tricks.
- Verify how HEVC vs VVC differ only in stride constants and direction base tables, not in core arithmetic.

