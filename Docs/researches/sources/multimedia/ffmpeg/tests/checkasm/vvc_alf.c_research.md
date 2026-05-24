# Research: sources/multimedia/ffmpeg/tests/checkasm/vvc_alf.c

Source group: `group-023633-d3f560431096`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/ffmpeg/tests/checkasm/vvc_alf.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/tests/checkasm/vvc_alf.c)

**Purpose**
- `checkasm` validation/benchmark harness for VVC ALF DSP paths: luma/chroma ALF filtering and ALF classification.

**Important symbols/config**
- Bit depth sweep: `8, 10, 12` via `ff_vvc_dsp_init`.
- Buffer sizing/strides derive from `MAX_CTU_SIZE`, `ALF_PADDING_SIZE`, `ALF_BLOCK_SIZE`, `ALF_NUM_COEFF_LUMA`.
- Random data setup:
  - `pixel_mask[]` constrains randomized pixel values by bit depth.
  - `randomize_buffers2(..., filter=1)` fills signed filter coefficients; `filter=0` picks clip values from `clip_set`.
- Virtual-boundary test coverage via `get_alf_vb_pos(...)` and `ALF_VB_POS_ABOVE_{LUMA,CHROMA}`.
- Function pointers under test:
  - `c->alf.filter[LUMA|CHROMA]`
  - `c->alf.classify`

**Dependencies**
- `checkasm.h` macros (`declare_func`, `check_func`, `call_ref`, `call_new`, `bench_new`, `report`, `fail`).
- VVC DSP/context headers: `libavcodec/vvc/{dsp.h,ctu.h,data.h}`.
- libavutil helpers: aligned buffers, int read/write, common macros.

**Integration role**
- Entry point `checkasm_check_vvc_alf()` is called by the checkasm test runner to verify optimized ALF implementations against reference C code and collect microbenchmarks.

**Risks / caveats**
- Coverage intentionally constrained (mostly 8-aligned dimensions, bench on square power-of-two sizes), so some irregular-size edge cases are not stress-tested.
- Shared `alf_gradient_tmp` buffer is reused between ref/new classify calls; this is fine if treated as scratch-only, but could hide issues if one impl has unintended persistent side effects.

**Study notes**
- Good example of how FFmpeg models spec constraints (alignment + virtual boundaries) directly in test matrix.
- Compare with decoder-side ALF call sites to see which dimension/vb combinations actually occur in practice.

---

### [sources/multimedia/ffmpeg/tests/checkasm/vvc_mc.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/tests/checkasm/vvc_mc.c)

**Purpose**
- Comprehensive `checkasm` harness for VVC motion-compensation DSP: luma/chroma interpolation (`put`, `put_uni`), averaging (`avg`, `w_avg`), DMVR, BDOF, and SAD.

**Important symbols/config**
- Core geometry/constants:
  - `sizes[]` block widths (`2..128`), `MAX_CTU_SIZE`, `MAX_PB_SIZE`.
  - Border/padding control: `EXTRA_BEFORE`, `EXTRA_AFTER`, `SRC_OFFSET`.
- Randomization macros tuned by operation:
  - `randomize_pixels` for pixel-domain data.
  - `randomize_avg_src` for 14-bit intermediate ranges.
  - `randomize_prof_src` applies bit-depth-aware masking for PROF/BDOF-like inputs.
- Filter tables/factors:
  - Luma: `ff_vvc_inter_luma_filters`, `VVC_INTER_LUMA_FACTS`, `...FILTER_TYPES`.
  - Chroma: `ff_vvc_inter_chroma_filters`, `VVC_INTER_CHROMA_FACTS`, `...FILTER_TYPES`.
- Function-pointer coverage in `VVCDSPContext.inter`:
  - `put[...]`, `put_uni[...]`, `avg`, `w_avg`, `dmvr[j][i]`, `apply_bdof`, `sad`.

**Dependencies**
- Same pattern as ALF: `checkasm.h`, VVC DSP/data headers, libavutil alignment/read-write helpers.
- Uses `av_log2` indexing to select width-specialized kernels.

**Integration role**
- `checkasm_check_vvc_mc()` aggregates all MC-family checks and reports per-feature performance/validity buckets (`put_luma`, `put_uni_luma`, `dmvr`, etc.).

**Risks / caveats**
- Stride-unit consistency is subtle and easy to misuse (bytes vs element units); several calls mix `uint8_t*`, `int16_t*`, and byte strides, so this area is high-risk for latent harness bugs.
- Some compare sizes use broad fixed buffers (`DST_BUF_SIZE`) rather than tight per-block extents; this catches overwrite regressions but can also obscure minimal failing regions.
- Bench gating (`if (w == h)` and minimum area checks) leaves some valid shapes unbenchmarked.

**Study notes**
- This file is the best map of VVC inter-DSP API surface in FFmpeg (`VVCDSPContext.inter` layout and dispatch dimensions).
- For architecture bring-up, start here to identify exactly which kernels need optimized implementations and expected signatures.

---

### [sources/multimedia/ffmpeg/tests/checkasm/vvc_sao.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/tests/checkasm/vvc_sao.c)

**Purpose**
- `checkasm` validation/benchmark for VVC SAO DSP: band filter and edge filter variants across supported block sizes and bit depths.

**Important symbols/config**
- Bit depth sweep: `8, 10, 12`.
- Size matrix: `sao_size[] = {8..128 step 16 except first}` with progressive width sweep (`prev_size + 4 .. block_size`).
- Buffer/stride setup:
  - `PIXEL_STRIDE` includes `AV_INPUT_BUFFER_PADDING_SIZE` to satisfy edge-filter neighborhood reads.
  - `BUF_SIZE` adds top/bottom rows for border-safe access.
- Random offset generation bounded by `OFFSET_THRESH = 1 << (bit_depth - 5)`, `OFFSET_LENGTH = 5`.
- SAO functions under test:
  - `h->sao.band_filter[i]`
  - `h->sao.edge_filter[i]`
- Output verification uses `checkasm_check_pixel_padded_align(..., walign=16)` to enforce correctness including alignment-sensitive padding behavior.

**Dependencies**
- `checkasm.h`, `libavcodec/vvc/{dsp.h,ctu.h}`, `libavutil/{intreadwrite.h,mem_internal.h}`.
- Uses `PIXEL_RECT`/`CLEAR_PIXEL_RECT` test utilities from checkasm framework.

**Integration role**
- `checkasm_check_vvc_sao()` reports `sao_band` and `sao_edge` separately, enabling per-kernel regression/perf tracking in CI/local checkasm runs.

**Risks / caveats**
- `left_class` and `eo` are randomized once per run, not exhaustively enumerated; specific class/orientation corner cases may be under-covered in a single execution.
- Width stepping by 4 and predefined block-size buckets mirror codec constraints, but unusual/nonconforming dimensions are not explored.

**Study notes**
- Clear example of SIMD-oriented validation: aligned output checks plus padded source layout to detect out-of-bounds neighbor access patterns.
- Useful companion when reviewing architecture-specific SAO intrinsics/assembly for lane alignment assumptions.

