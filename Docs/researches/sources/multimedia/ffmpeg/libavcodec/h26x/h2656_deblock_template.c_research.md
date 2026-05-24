# Research: sources/multimedia/ffmpeg/libavcodec/h26x/h2656_deblock_template.c

Source group: `group-023426-97637154b25c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h26x/h2656_deblock_template.c`

**Purpose**
Implements HEVC/VVC deblocking kernel routines (luma/chroma, strong/weak) as a template backend using `FUNC(...)` macro expansion for different bit-depth/CPU variants.

**Important symbols/configuration**
- `FUNC(loop_filter_luma_strong)`: strong luma edge filtering on `P2..P0 | Q0..Q2` (and reads `P3/Q3`) with per-tap clipped deltas.
- `FUNC(loop_filter_luma_weak)`: weak luma filtering using `delta0` threshold (`abs(delta0) < 10 * tc`), optional secondary `P1/Q1` updates gated by `nd_p/nd_q`.
- `FUNC(loop_filter_chroma_weak)`: weak chroma filtering of `P0/Q0` from `P1/Q1`.
- Uses template/macros: `pixel`, `P0..P3`, `Q0..Q3`, `BIT_DEPTH`-specific `av_clip_pixel`, and generic `av_clip`.
- Boundary/control flags: `no_p`, `no_q` disable side updates; `tc/tc2/tc3`, `beta` influence strength/limits.

**Dependencies**
- FFmpeg utility clip helpers (`av_clip`, `av_clip_pixel`).
- Macro-provided neighbor addressing (`P*`, `Q*`) and stride semantics (`xstride`, `ystride`).
- H.265/H.266 deblock parameter computation done upstream (this file applies, does not derive decisions).

**Integration role**
Low-level DSP step in in-loop filtering after reconstruction/inter-pred/inverse transform, reducing blocking artifacts before later pipeline stages (including SAO/display reference use).

**Risks**
- Arithmetic/rounding sensitivity: small shift/clip changes can create visible quality regressions or spec mismatch.
- Macro indirection obscures memory access safety; correctness depends on caller-provided padded neighborhoods.
- `beta` is passed in weak luma but not used in shown code; if intentional, should be tracked against spec/caller logic to avoid dead-parameter drift.

**Study notes**
- Compare strong vs weak decision path at call sites (where boundary strength/`nd_p`/`nd_q` are computed).
- Verify mapping of `tc/tc2/tc3` to codec spec formulas for HEVC vs VVC profiles.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/h26x/h2656_inter_template.c`

**Purpose**
Template implementation of HEVC/VVC inter prediction pixel operations: copy, uni-pred output, weighted uni-pred, and separable luma/chroma interpolation (H/V/HV) into either intermediate `int16_t` buffers or final pixels.

**Important symbols/configuration**
- Padding extents: `LUMA_EXTRA_BEFORE/LUMA_EXTRA`, `CHROMA_EXTRA_BEFORE/CHROMA_EXTRA` for two-pass HV filtering.
- Core kernels:
  - `put_pixels`, `put_uni_pixels`, `put_uni_w_pixels`.
  - Luma: `put_luma_*`, `put_uni_luma_*`, `put_uni_luma_w_*`.
  - Chroma: `put_chroma_*`, `put_uni_chroma_*`, `put_uni_chroma_w_*`.
- Filter macros:
  - `LUMA_FILTER(...)`: 8-tap.
  - `CHROMA_FILTER(...)`: 4-tap.
- Scaling/rounding:
  - Intermediate normalization uses `14 - BIT_DEPTH` and `>> (BIT_DEPTH - 8)`.
  - Weighted prediction uses `shift = denom + 14 - BIT_DEPTH`, conditional rounding offset, and `ox` scaled by `(1 << (BIT_DEPTH - 8))`.
- Temporary buffers sized by `MAX_PB_SIZE` for HV two-stage convolution.

**Dependencies**
- Template environment: `pixel`, `BIT_DEPTH`, `MAX_PB_SIZE`, `FUNC`.
- Clip helper `av_clip_pixel`.
- Caller-provided interpolation coefficient arrays `hf`/`vf` and properly padded source planes/strides.

**Integration role**
Forms the reference C DSP path for motion-compensated inter prediction in HEVC/VVC decode (and potentially encode tools sharing DSP), producing both intermediate weighted inputs and final predicted blocks.

**Risks**
- Border safety depends on caller padding; kernels index negative and forward taps (`x - 3`, `x + 4`, chroma `x - 1`, etc.).
- Large stack temporaries (`tmp_array`) per call; safe for typical PB sizes but relevant for constrained stacks/recursion contexts.
- Bit-depth/denominator math is easy to break when refactoring; off-by-one in shift/offset yields systematic bias.
- Mixed `const` style and parameter mutability (`ox` reassigned in some funcs) can hide subtle divergence across near-duplicate variants.

**Study notes**
- Map each function variant to motion-comp path selection logic (integer vs fractional, weighted vs unweighted).
- Cross-check SIMD backends against this template for bit-exactness and rounding parity.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/h26x/h2656_sao_template.c`

**Purpose**
Implements HEVC/VVC SAO (Sample Adaptive Offset) template routines for band offset and edge offset filtering, plus boundary/edge restoration helpers.

**Important symbols/configuration**
- `FUNC(sao_band_filter)`: builds 32-class `offset_table` and applies class-based per-pixel offsets using `shift = BIT_DEPTH - 5`.
- `FUNC(sao_edge_filter)`:
  - Uses `CMP(a,b)` sign comparison and `edge_idx` remap table.
  - Directional neighbor offsets from `pos[eo][2][2]` (horizontal/vertical/45/135).
  - Applies EO offset class via `sao_offset_val`.
- `FUNC(sao_edge_restore_0)` and `_1`:
  - Restore border pixels depending on `borders[]`, `SAO_EO_*` class, and edge masks (`vert_edge`, `horiz_edge`, `diag_edge`).
  - `_1` includes extra restoration logic for unavailable-neighbor constraints/corner cases.

**Dependencies**
- `SAOParams` layout (`offset_val`, `eo_class`) and SAO enum constants (`SAO_EO_VERT`, `SAO_EO_HORIZ`, `SAO_EO_45D`, `SAO_EO_135D`).
- `pixel`, `BIT_DEPTH`, `MAX_PB_SIZE`, `AV_INPUT_BUFFER_PADDING_SIZE`.
- `av_clip_pixel` and caller-managed SAO working buffers.

**Integration role**
Runs after deblocking in the in-loop filter chain, refining reconstructed CTU edges/bands while preserving boundary correctness where neighbors are unavailable or constrained.

**Risks**
- `sao_edge_filter` hardcodes `stride_src` from `(2*MAX_PB_SIZE + AV_INPUT_BUFFER_PADDING_SIZE)` rather than input stride; correctness depends on specific temporary buffer layout contract.
- Border/edge restore logic is branch-heavy and easy to regress in rare corner combinations (especially diagonal EO + partial borders).
- Class index math (`(src[x] >> shift) & 31`, `2 + diff0 + diff1`) must stay consistent with spec-defined EO/BO classification.

**Study notes**
- Validate how the SAO source buffer for `sao_edge_filter` is prepared, since stride is inferred, not passed.
- Build targeted tests for each EO direction with selective border/edge masks to guard restore-path regressions.

