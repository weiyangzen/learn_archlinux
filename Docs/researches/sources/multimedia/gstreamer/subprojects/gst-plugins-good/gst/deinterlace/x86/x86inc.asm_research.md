# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/x86/x86inc.asm

Source group: `group-024980-9b52dc3afa1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/x86/x86inc.asm`

- **Purpose**
  - Shared x86 assembly macro framework (from x264) that normalizes ABI, symbol naming, stack handling, SIMD register naming, CPU-feature specialization, and AVX/SSE instruction abstraction across `x86_32`, `win64`, and `unix64`.
  - Lets leaf DSP kernels be written once and emitted as multiple ISA/ABI variants.

- **Important symbols/configuration**
  - Prefixing/mangling: `private_prefix` (`gst` default), `public_prefix`, `mangle`, `cglobal`, `cvisible`, `cextern`.
  - ABI detection: `WIN64`, `UNIX64`, `ARCH_X86_64`, `STACK_ALIGNMENT`, `FORMAT_ELF`.
  - Function scaffolding: `PROLOGUE`, `RET`, `REP_RET`, `TAIL_CALL`, `ALLOC_STACK`, `SETUP_STACK_POINTER`, `DEFINE_ARGS`.
  - Register abstractions: `DECLARE_REG*`, `rN*` argument aliases, `m0..m31` SIMD aliases via `INIT_MMX/XMM/YMM/ZMM`.
  - CPU feature model: `cpuflags_*`, `INIT_CPUFLAGS`, `cpuflag()/notcpuflag()`, auto `SUFFIX` naming.
  - Instruction abstraction: `AVX_INSTR`, `RUN_AVX_INSTR`, `FMA4_INSTR`, `EVEX_INSTR` for VEX/legacy/EVEX fallback behavior.
  - Performance/compat details: `vzeroupper_required`, branch-aware `AUTO_REP_RET`, AMD K10 `rep ret` workaround.

- **Dependencies**
  - NASM/YASM preprocessor features and output-format macros (`__OUTPUT_FORMAT__`, `__YASM_VER__`).
  - Build-system-provided `ARCH_X86_64` and possibly `PREFIX`/`PIC`.
  - Consumers (like `yadif.asm`) must use this macro dialect (`cglobal`, `INIT_XMM`, `m*` regs, etc.).

- **Integration role**
  - Core portability layer for all deinterlace x86 asm objects in this subtree.
  - Encodes calling convention correctness and CPU-variant symbol generation so C-side dispatch can link variant-specific entry points safely.

- **Risks**
  - Macro misuse can silently break ABI (wrong `regs_used`, stack alignment, Win64 XMM save/restore rules).
  - ISA gating mistakes (`INIT_*` vs used instructions) can produce build-time `%error` or runtime illegal instructions.
  - Complexity is high; small edits can affect many files.
  - In the provided excerpt, `AVX_INSTR cmpord*` lines appear to miss commas (`sse2 1`), which would be a syntax risk if present in source (could also be a copy artifact).

- **Study notes**
  - Read top-down in layers: platform/ABI macros -> function prologue/epilogue -> cpuflags/`INIT_*` -> AVX abstraction.
  - For debugging generated symbols, track `SUFFIX`, `private_prefix/public_prefix`, and `cglobaled_*` guards.
  - For stack bugs, inspect `stack_offset`, `stack_size_padded`, `rstk/rstkm` flow in `ALLOC_STACK` + `RET`.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/x86/yadif.asm`

- **Purpose**
  - x86 SIMD implementation of YADIF line filtering for GStreamer deinterlace, derived from FFmpeg/libav.
  - Provides two filter modes (`mode0`, `mode2`) and two ISA variants (`ssse3`, `sse2`).

- **Important symbols/configuration**
  - Includes `x86inc.asm`; relies on `cglobal`, `INIT_XMM`, `cpuflag`, register macros.
  - Constants in `.rodata`: `pb_1` (byte ones), `pw_1` (word ones) used for rounding/mask adjustments.
  - Core macros:
    - `ABS1`: absolute difference path specialized by `ssse3`/`mmxext`/fallback.
    - `CHECK`, `CHECK1`, `CHECK2`: spatial candidate scoring and predictor update.
    - `FILTER_HEAD`: computes temporal diffs, spatial predictor, initial score.
    - `FILTER_TAIL`: clamps predictor to `[d-diff, d+diff]`, packs/stores bytes, advances pointers.
    - `FILTER_MODE0`: extra constraints from neighboring temporal fields (`tt1/ttp/bb1/bbp`).
    - `FILTER_MODE2`: simpler path without mode0 refinement.
    - `YADIF_MODE0`/`YADIF_MODE2`: function declarations for line kernels with 13 args + width.
  - Exported functions (suffix-expanded by ISA): `yadif_filter_line_mode0*`, `yadif_filter_line_mode2*`.

- **Dependencies**
  - Depends directly on x86inc macro ABI and SIMD abstraction.
  - Assumes caller provides valid pointers for all neighborhood lines (`tzero`, `bzero`, `mone`, `mp`, `ttwo`, `btwo`, `tptwo`, `bptwo`, `ttone`, `ttp`, `bbone`, `bbp`) and width `w`.
  - Uses XMM width (`mmsize=16` from `INIT_XMM`) and processes `mmsize/2` pixels per loop step.

- **Integration role**
  - Hot inner-loop kernel used by deinterlace plugin for per-line interpolation/selection.
  - Multi-ISA builds expose separate symbols; runtime CPU dispatch in higher-level C code should select best variant.

- **Risks**
  - Pointer arithmetic is aggressive (`YADIF_ADD3`, repeated increments); boundary/padding assumptions must be honored by caller.
  - Width loop decrements by vector chunk; non-multiple widths rely on surrounding scalar/edge handling elsewhere.
  - Saturating arithmetic and pack steps are intentional; changing instruction order can alter pixel results subtly.
  - Mode0 path has more data dependencies and higher maintenance cost than mode2.

- **Study notes**
  - Treat `FILTER_HEAD` as the algorithmic core: temporal diff estimation + spatial candidate selection.
  - Compare mode0 vs mode2 by reading only the post-`FILTER_HEAD` section.
  - For validation, test bit-exactness against reference C path on odd widths and edge-aligned buffers.

