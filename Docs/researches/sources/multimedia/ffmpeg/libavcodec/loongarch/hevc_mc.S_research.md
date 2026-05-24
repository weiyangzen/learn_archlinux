# Research: sources/multimedia/ffmpeg/libavcodec/loongarch/hevc_mc.S

Source group: `group-023433-0a94d4474306`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/hevc_mc.S`

**Purpose**
- LoongArch SIMD (LSX 128-bit and LASX 256-bit) motion-compensation kernels for HEVC 8-bit paths.
- Implements weighted uni prediction and bi prediction for PEL (copy), QPEL, and EPEL in horizontal (`_h`), vertical (`_v`), and HV forms across fixed widths (`4/6/8/12/16/24/32/48/64`).

**Important symbols / configuration**
- `LOAD_VAR`: builds weighted-pred constants from args (`denom`, `wx`, `ox`) into vector registers (`vr1..vr4` / `xr1..xr4`).
- External filter tables:
  - `ff_hevc_qpel_filters`
  - `ff_hevc_epel_filters`
- Local constant table `shufb`: byte-shuffle masks for lane-window construction (qpel/epel variants).
- Core helper macros:
  - Pixel-weight pipelines: `HEVC_PEL_UNI_W_*`.
  - QPEL pipelines: `PUT_HEVC_QPEL_UNI_W_*`, transpose helpers.
  - EPEL pipelines: `PUT_HEVC_EPEL_UNI_W_*`, `CALC_EPEL_FILTER_*`.
  - BI EPEL helpers: `PUT_HEVC_BI_EPEL_H*`.
- Naming pattern encodes operation + width + bitdepth + ISA, e.g. `ff_hevc_put_hevc_qpel_uni_w_h16_8_lasx`.

**Dependencies**
- `loongson_asm.S` macro framework (`function`, `endfunc`, calling/label conventions).
- LoongArch vector instruction sets (LSX/LASX); file is architecture-specific and not portable C fallback.
- HEVC DSP dispatch layer must route to these symbols only on compatible CPU feature flags.

**Integration role**
- This file provides the hot-path decode primitives that `hevcdsp` uses for fractional-pel interpolation and weighted prediction.
- Width-specialized entrypoints avoid scalar tails and minimize per-call branching.
- LASX functions often process wider lanes or 2 rows per loop; LSX variants provide baseline SIMD coverage.

**Risks / maintenance concerns**
- Many kernels assume caller constraints (e.g., some loops consume height in steps of 2 via `srli`/`-2`); wrong dispatch/inputs can break output.
- Boundary reads are intentional (`src -= 1`, `src -= 3`, `src -= stride*3`), so frame-edge padding requirements must be satisfied by caller.
- Stack-argument offsets for `mx/my` (`ld.d sp,0/8`) are ABI-sensitive and easy to regress during refactors.
- Heavy macro reuse with ISA-specific permutations (`vpermi`, `xvpermi`, shuffles) is fast but hard to audit; subtle lane-order bugs are possible.
- Large duplication across widths/ISAs increases bug-fix drift risk if one variant is patched and others are missed.

**Study notes**
- Read by function families, not linearly:
  - `put_hevc_pel_uni_w_pixels*`
  - `put_hevc_qpel_uni_w_{h,v}*`
  - `put_hevc_epel_uni_w_{h,v,hv}*`
  - `put_hevc_bi_epel_h*`
- Track the common arithmetic template:
  - Filter dot-product → accumulate/round (`+offset`, `>>shift`, `+ox`) → narrow/saturate to `uint8`.
- Verify lane packing order at each `vssrani`/`xvssrani` and `vpermi/xvpermi` step; this is where width-tail correctness is decided.
- `shufb` masks are central to horizontal window extraction; understanding those masks explains most shuffle logic quickly.

