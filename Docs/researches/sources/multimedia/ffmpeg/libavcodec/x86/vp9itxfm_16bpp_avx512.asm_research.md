# Research: sources/multimedia/ffmpeg/libavcodec/x86/vp9itxfm_16bpp_avx512.asm

Source group: `group-023481-b0149ee834dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/vp9itxfm_16bpp.asm`
- **Purpose:** Core SSE2/SSSE3/MMXEXT VP9 inverse-transform implementation for 16-bit pixel pipelines (10-bit and 12-bit), covering `iwht/idct/iadst` and sizes `4x4/8x8/16x16/32x32`.
- **Important symbols/config:** `VP9_STORE_2X`, `ZERO_BLOCK`, `DC_ONLY`, `DC_ONLY_64BIT`, `IDCT*_1D`, `IADST*_1D`, `ROUND_AND_STORE_4x4`; sparsity/eob lookup tables (`default_*`, `row_*`, `col_*`); many cosine constants via `COEF_PAIR`.
- **Dependencies:** `libavutil/x86/x86util.asm` macro framework; `vp9itxfm_template.asm` (shared 4x4 IWHT/IDCT/IADST macros); external constant tables (`pw_*`, `pd_*`); CPU-feature gating (`sse2/ssse3/mmxext`, `PIC`, `ARCH_X86_64`).
- **Integration role:** Exports codec entry points like `vp9_idct_idct_*_add_10/12`, `vp9_iadst_*`, `vp9_iwht_*`; does 2-pass row/col transforms, adds residual to destination block with clamp (`1023`/`4095`), then zeroes coefficient buffers.
- **Risks:** Very high macro/stack complexity (`SCRATCH/UNSCRATCH` offsets), arch-specific spill logic, multiple fast paths keyed by `eob`; overflow handling differs between 10bpp and 12bpp paths and must stay consistent with spec rounding.
- **Study notes:** Track one transform size end-to-end (e.g., `16x16`) through `.idctfull`/`.loop_1`/`.loop_2`; verify how eob tables reduce work; confirm rounding constants (`pd_8192`, `pd_32`, shifts) per stage.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/vp9itxfm_16bpp_avx512.asm`
- **Purpose:** AVX-512 (ICL-gated) high-throughput VP9 inverse transforms for 16bpp decode path, focused on `_add_10` functions (`16x16` and `32x32`, IDCT/ADST combos).
- **Important symbols/config:** `ITX_MULSUB_2D`, `IDCT16_PART1/2`, `IADST16_PART1/2`, `INV_TXFM_*`; constants like `pixel_clip`, `pixel_clip6`, `pd_532480`; `deintq_perm` alias trick for qword deinterleave masks.
- **Dependencies:** `x86util.asm`; hard gate `%if ARCH_X86_64 && HAVE_AVX512ICL_EXTERNAL`; heavy use of ZMM/YMM switching (`WRAP_YMM`), broadcasted scalar coeffs, and local helper labels (`.pass1_fast`, `.write_16x4`, `.write_32x2`).
- **Integration role:** Adds newer SIMD backend for the same VP9 transform API family (`vp9_i*_*_16x16_add_10`, `vp9_idct_idct_32x32_add_10`), with eob-based partial-path shortcuts and in-place coefficient clearing.
- **Risks:** Dense control flow with indirect pass handoff (`tx2`), tricky threshold logic (`eob` cutoffs, quadrant shortcuts), and implicit assumptions in saturation path (`paddsw` + `psubusw` clip scheme).
- **Study notes:** Compare `pass1_fast` vs full pass per function, then inspect shared store helpers; validate equivalence with scalar/reference math around bias constants and right shifts.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/vp9itxfm_avx2.asm`
- **Purpose:** AVX2 VP9 inverse-transform backend for 8-bit output path (byte stores via `packuswb`), implementing IWHT/IDCT/ADST for `4x4/8x8/16x16/32x32`.
- **Important symbols/config:** `INV_TXFM_*` macro family, `IDCT16_MAIN`, `ADST_MULSUB_*`, `IDCT32_PASS*` helpers, `deint_shuf`; many packed word constants (`pw_*x2`, signed variants).
- **Dependencies:** `x86util.asm`; `%if ARCH_X86_64 && HAVE_AVX2_EXTERNAL`; relies on stack scratch regions (`rsp+gprsize+...`) and macro-generated internal functions (`vp9_*_internal`).
- **Integration role:** Provides runtime-dispatched AVX2 implementations for public VP9 transform entrypoints (`vp9_i{dct,adst}_..._add`, plus direct `vp9_idct_idct_32x32_add` and `vp9_iwht_iwht_4x4_add`).
- **Risks:** Saturating narrow conversions can hide intermediate-range issues; substantial register/stack choreography increases maintenance error risk; eob-fast-path behavior must match full path numerically.
- **Study notes:** Start with `4x4` internals (clear macro usage), then `16x16`, then `32x32` two-pass scratch flow to understand data layout transpositions.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/vp9itxfm_avx512.asm`
- **Purpose:** AVX-512 rewrite/extension of VP9 inverse transforms for 8-bit path, using wide lanes and newer instructions (`vpdpwssd`, `vpmultishiftqb`) for `16x16` and `32x32`.
- **Important symbols/config:** `ITX_MUL2X_PACK` (flag-driven variants), `ADST_MULSUB_4W`, `IDCT16_MAIN`, `IADST16_MAIN`, `IDCT_32x32_END`; permutation assets (`dup16_perm`, `itx_perm`, `int_shuf*`, `deint_shuf`), opmask use (`k7`).
- **Dependencies:** `x86util.asm`; gated by `ARCH_X86_64 && HAVE_AVX512ICL_EXTERNAL`; assumes AVX-512 feature set sufficient for dpwssd/multishift workflow.
- **Integration role:** Same VP9 API surface as AVX2 path, but optimized for larger vector widths and mixed YMM/ZMM fast/full routes with coefficient sparsity handling.
- **Risks:** Highest instruction-level complexity in this group; instruction availability/subtarget mismatch is a practical portability risk; shuffle/mask-heavy packing paths are hard to debug if a lane-order bug appears.
- **Study notes:** Decode `ITX_MUL2X_PACK` flag semantics first, then follow one function (`vp9_idct_16x16_internal`) through pass1/pass2 and final store.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/vp9itxfm_template.asm`
- **Purpose:** Shared macro template for small-kernel VP9 inverse transforms, especially 4x4 building blocks used by architecture-specific assembly files.
- **Important symbols/config:** `VP9_IWHT4_1D`, `VP9_IDCT4_1D`, `VP9_IADST4_1D`, and helper multiply/pack macros (`VP9_MULSUB_*`, `VP9_UNPACK_MULSUB_*`); contains `cpuflag(ssse3)` bifurcations.
- **Dependencies:** Consumed by files that predefine registers/constants (`m0..`, `pw_*`, `pd_*`) and include `x86util.asm`.
- **Integration role:** Centralizes mathematically sensitive 4x4 transform steps so multiple SIMD backends reuse identical algebraic staging/rounding structure.
- **Risks:** Macro preconditions are implicit (expected live registers, loaded constants, clobber set); misuse in callers can silently break correctness.
- **Study notes:** Treat this as the canonical 4x4 math reference when auditing backend-specific differences; map each macro output ordering (`out0..out3`) before reading caller transposes.

