## `sources/multimedia/ffmpeg/libavcodec/mips/qpeldsp_msa.c` (CHUNK `...00002-of-00002`)

### Purpose
This chunk is the backend/export side of MIPS-MSA qpel motion-compensation code:
- Finishes several `hv_mc_qpel_*` implementations for 8x8 / 16x16 blocks.
- Provides simple copy/avg helpers (`copy_*`, `avg_width*`).
- Exposes a large set of `ff_*_msa` entry points that forward to internal static kernels.

### Important symbols / configuration
- QPEL filter setup in local vectors:
  - `mask0..mask3` byte-shuffle masks.
  - `const20`, `const6`, `const3` constants used by filter macros.
- Core macro/intrinsic building blocks:
  - `APPLY_HORIZ_QPEL_FILTER_*`, `APPLY_VERT_QPEL_FILTER_*`
  - `LD_UB*`, `ST_*`, `SLDI_B2_UB`, `AVER_UB4_UB`
  - MSA intrinsics like `__msa_aver_u_b`, `__msa_ilvr_d`, `__msa_splati_d`.
- Temporary-buffer path:
  - e.g. `hv_mc_qpel_avg_dst_aver_v_src1_16x16_msa` uses `uint8_t buff[272]` for two-pass (horizontal then vertical) composition.

### Dependencies
- Strong dependency on FFmpeg MIPS SIMD macro headers and MSA intrinsics support in toolchain.
- Relies on internal helper functions/macros defined earlier in this file (not visible in this chunk).
- Depends on caller-provided edge-extended reference planes (qpel taps read neighboring pixels beyond nominal block).

### Integration role
- These `ff_*_msa` functions are architecture-optimized implementations likely installed into codec DSP function tables during MIPS runtime init.
- Naming indicates variant matrix:
  - direction: `horiz`, `vert`, `hv`
  - size: `8x8`, `16x16`, `8width`, `16width`
  - behavior flags: `aver_src0`, `aver_src1`, `avg_dst`, `no_rnd`, and combos (`avg_dst_aver_*`).

### Risks / maintenance concerns
- High risk of subtle correctness regressions: many near-duplicate wrappers and variant combinations.
- Boundary safety depends on upstream padding/edge emulation; masks imply out-of-block reads.
- Rounding/averaging semantics (`aver_*`, `no_rnd`, `avg_dst`) are easy to mis-wire due to naming complexity.
- Fixed temp buffer size (`272`) is magic-number-like; correctness depends on implicit stride/tap assumptions.

### Study notes
- Treat this chunk as the dispatch/export layer plus some final kernel bodies, not the full algorithm definition.
- To verify behavior, map naming conventions to MPEG qpel semantics and compare each wrapper to the internal callee it forwards to.
- For auditing, prioritize:
  1. wrapper-to-kernel mapping correctness,
  2. stride/edge assumptions,
  3. consistency between 8x8 and 16x16 variants.
