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
