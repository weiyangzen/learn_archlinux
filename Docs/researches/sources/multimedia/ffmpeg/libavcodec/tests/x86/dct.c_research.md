# Research: sources/multimedia/ffmpeg/libavcodec/tests/x86/dct.c

Source group: `group-023468-8b242be8d675`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/tests/x86/dct.c`

### Purpose
x86-specific test support for DCT/IDCT benchmarking/validation in FFmpeg’s `libavcodec` test suite.  
It registers architecture-optimized FDCT/IDCT implementations (SSE2/AVX, codec-specific variants) and provides permutation helpers so test inputs/outputs match each implementation’s expected coefficient layout.

### Important Symbols / Configuration
- `fdct_tab_arch[]`: arch-conditional FDCT algorithm table (currently SSE2 inline path).
- `idct_tab_arch[]`: arch-conditional IDCT table containing:
  - MPEG4/Xvid SSE2 path (`ff_xvid_idct_sse2`)
  - ProRes 10-bit SSE2/AVX wrapped paths
  - Simple IDCT SSE2/AVX variants (8/10/12-bit-style kernels on x86_64, plus 32-bit fallback entry).
- `PR_WRAP(INSN)`: macro generating wrapper functions for ProRes IDCT test calls:
  - builds aligned `qmat` and temp block,
  - calls `ff_prores_idct_put_10_*`,
  - subtracts 512 bias afterward to normalize test-domain output.
- `idct_simple_mmx_perm[64]`, `idct_sse2_row_perm[8]`: static permutation maps.
- `permute_x86(...)`: applies `FF_IDCT_PERM_SIMPLE` or `FF_IDCT_PERM_SSE2`; returns `1` if handled, `0` otherwise.

Compile/runtime gates are heavily macro-driven:
- `CONFIG_PRORES_DECODER`, `CONFIG_MPEG4_DECODER`
- `ARCH_X86_64`, `HAVE_X86ASM`
- `HAVE_SSE2_INLINE`, `HAVE_SSE2_EXTERNAL`, `HAVE_AVX_EXTERNAL`
- runtime CPU flags: `AV_CPU_FLAG_SSE2`, `AV_CPU_FLAG_AVX`.

### Dependencies
- Config headers: `config.h`, `config_components.h`
- CPU/memory utilities: `libavutil/cpu.h`, `libavutil/mem_internal.h` (`LOCAL_ALIGNED`)
- x86 codec kernels: `fdct.h`, `xvididct.h`, `simple_idct.h`
- External symbols from assembly/C optimized codec paths (e.g., `ff_prores_idct_put_10_sse2`).

### Integration Role
This file is an architecture extension layer consumed by generic DCT test infrastructure (the base test harness defines `struct algo` and uses these tables).  
It bridges generic correctness/performance tests to concrete x86 implementations and ensures proper coefficient permutation and output normalization for fair comparisons.

### Risks / Edge Cases
- Conditional compilation complexity can silently omit coverage if macros/config are mismatched.
- Wrapper assumptions (`qmat[i]=4`, subtract `512`) are test-specific normalization; changes in kernel semantics could invalidate comparisons.
- `permute_x86` only handles two permutation types; unsupported types fall through (`0`) and require upstream fallback handling.
- Alignment assumptions (`LOCAL_ALIGNED(16, ...)`) rely on correct platform/compiler behavior.

### Study Notes
- Track where `struct algo` is defined/consumed to understand selection flow and correctness checks.
- Compare permutation constants with corresponding asm kernel expectations for SSE2/simple paths.
- Validate why ProRes test path uses `uint16_t dst` kernel ABI but test-facing wrapper uses `int16_t*` plus post-bias conversion.

