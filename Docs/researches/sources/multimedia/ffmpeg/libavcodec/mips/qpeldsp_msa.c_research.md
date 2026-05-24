# Research: sources/multimedia/ffmpeg/libavcodec/mips/qpeldsp_msa.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/ffmpeg/libavcodec/mips/qpeldsp_msa.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/mips/qpeldsp_msa.c/chunk-aaec4e88fb5d-00001-of-00002_research.md` |
| 2 | 262144-303535 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/mips/qpeldsp_msa.c/chunk-aaec4e88fb5d-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-aaec4e88fb5d-00001-of-00002`

## Chunk Notes: `sources/multimedia/ffmpeg/libavcodec/mips/qpeldsp_msa.c` (bytes 0-262144)

### Purpose
This chunk implements MIPS MSA-optimized QPEL (quarter-pel) motion-compensation kernels for FFmpeg codec paths.  
It covers horizontal, vertical, and horizontal+vertical (HV) interpolation, with multiple blending modes:

- plain filtered output
- `aver_src0` / `aver_src1` (average with one source phase)
- `avg_dst` (average with existing destination)
- `no_rnd` variants (non-standard rounding path)

It includes both 8-pixel-wide and 16-pixel-wide/block variants (`8width`, `16width`, `8x8`, `16x16`).

### Important symbols and configuration
- Core filter macros:
  - `APPLY_HORIZ_QPEL_FILTER`, `_8BYTE`, `_1ROW`
  - `APPLY_VERT_QPEL_FILTER`, `_8BYTE`
  - matching `NO_ROUND` versions
- Filter coefficients are repeatedly materialized as:
  - `const20`, `const6`, `const3` (QPEL tap weights)
- Shuffle masks (`mask0..mask3`, or reversed `mask`) define byte-lane neighbor selection for sub-pixel taps.
- Naming convention encodes behavior:
  - `horiz_` / `vert_` / `hv_`
  - `no_rnd`
  - `aver_src0` / `aver_src1`
  - `avg_dst`
  - block size suffix (`8width`, `16width`, `8x8`, `16x16`)
- Most functions are `static`, indicating file-local specialization likely wired later through a DSP init table (not visible in this chunk).

### Dependencies
- Headers:
  - `libavutil/mips/generic_macros_msa.h`
  - `qpeldsp_mips.h`
- Heavy use of MSA intrinsics:
  - e.g. `__msa_ldi_b/h`, `__msa_aver_u_b`, `__msa_ave_u_b`, `__msa_sldi_b`, `__msa_insve_d`, `__msa_pckev_b`
- Helper load/store/vector macros from the MSA macro header:
  - `LD_UB*`, `ST_UB*`, `ST_D*`, `VSHF_*`, `DPADD_*`, `DOTP_*`, `HADD_*`, etc.

### Integration role
This file is a performance backend for motion compensation on MIPS+MSA targets.  
The kernels here are building blocks used by codec interpolation paths that need exact FFmpeg-compatible QPEL arithmetic, including special averaging modes used by bidirectional prediction and destination blending.

### Risks / maintenance concerns
- Very high duplication across variants and sizes increases bug-fix drift risk.
- Correctness depends on subtle lane ordering and mask constants; small refactors can silently break pixel math.
- `no_rnd` vs rounded paths differ only in a few arithmetic steps; easy to mix accidentally.
- Temporary buffers (`uint8_t buff[272]`) in HV staged paths rely on exact geometry assumptions.
- Chunk ends mid-function (`hv_mc_qpel_avg_dst_aver_hv_src01_8x8_msa`), so full file behavior and final dispatch wiring are not fully visible here.

### Study notes
- Best reading strategy:
  1. Learn macro math once (`APPLY_*` family).
  2. Map function-name suffixes to behavior matrix (rounding/source averaging/dst averaging).
  3. Compare one 8x8 path and one 16x16 path for each mode, then treat others as patterned expansions.
- Focus on where averaging is applied (before/after filter) to understand semantic differences between `aver_src*`, `avg_dst`, and combined HV forms.

### Chunk 2: `chunk-aaec4e88fb5d-00002-of-00002`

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
