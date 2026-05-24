# Research: sources/security/openssl/crypto/chacha/asm/chachap10-ppc.pl

Source group: `group-026841-f295bfb3d590`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/chacha/asm/chacha-x86.pl`

- **Purpose**
  - Perl/perlasm generator for 32-bit x86 ChaCha20 (`ChaCha20_ctr32`) with multiple SIMD specializations (`ChaCha20_ssse3`, `ChaCha20_xop`).
  - Emits tuned assembly for scalar, SSSE3, and XOP-capable CPUs, including 1x and 4x block processing.

- **Important symbols / configuration**
  - Build-time capability probes in Perl: `-DOPENSSL_IA32_SSE2`, GNU as/NASM/ML/clang versions to decide whether `$xmm` and `$ymm` code paths are emitted.
  - Runtime dispatch in `ChaCha20_ctr32` via `OPENSSL_ia32cap_P` checks (FXSR/SSSE3/XOP bits) and jump labels `ssse3_shortcut`, `xop_shortcut`.
  - Core round generators: `QUARTERROUND`, `QUARTERROUND_SSSE3`, `QUARTERROUND_XOP`.
  - Constant table label `ssse3_data` includes rotate shuffles, sigma words, counter increments/masks.

- **Dependencies**
  - Requires `x86asm.pl` perlasm backend.
  - Uses compiler/assembler executables from env (`$ENV{CC}`, `nasm`, `ml`) during generation.
  - Depends on OpenSSL global CPU-capability symbol `OPENSSL_ia32cap_P`.

- **Integration role**
  - Produces architecture-specific ChaCha20 backend for OpenSSL crypto core; consumed by higher-level EVP/AEAD code (including ChaCha20-Poly1305 flows).
  - Serves as performance-critical implementation for 32-bit x86 builds.

- **Risks / maintenance concerns**
  - Very branch-dense tail and multi-lane fallback logic; easy to break correctness for partial-block lengths.
  - Feature detection split between generation-time and runtime checks; toolchain mismatch can cause path absence or suboptimal code.
  - Heavy register swapping/reuse in round macros increases audit difficulty.
  - Stack-resident temporary keystream in tail paths can be sensitive if cleanup expectations change.

- **Study notes**
  - Track quarter-round index permutations (even/odd round mapping comments are key).
  - Follow data-layout transforms around 4x path (“de-interlace” with `punpck*`) before XOR/store.
  - Compare scalar/SSSE3/XOP round structures to confirm algorithmic equivalence with different rotate implementations.


## FILE: `sources/security/openssl/crypto/chacha/asm/chacha-x86_64.pl`

- **Purpose**
  - Perl generator for x86_64 ChaCha20 with extensive multi-ISA implementations: scalar, SSSE3 (1x/2x/4x), XOP, AVX2 8x, AVX512F 16x, AVX512VL 8x/short variants.
  - Implements a single entry `ChaCha20_ctr32` with dynamic dispatch to best available backend.

- **Important symbols / configuration**
  - Generation-time AVX capability level `$avx` inferred from assembler/compiler versions (GNU as, NASM, ML64, clang/icx).
  - Runtime dispatch from `OPENSSL_ia32cap_P` to labels/functions: `ChaCha20_ssse3`, `ChaCha20_4xop`, `ChaCha20_8x`, `ChaCha20_avx512`, `ChaCha20_avx512vl`, `ChaCha20_16x`, `ChaCha20_8xvl`.
  - Round/meta-generators: `ROUND`, `SSSE3ROUND`, `SSSE3_lane_ROUND`, `XOP_lane_ROUND`, `AVX2_lane_ROUND`, `AVX512ROUND`, `AVX512_lane_ROUND`.
  - Constant tables in `.rodata`: sigma, rotate shuffle masks, lane increments (`.Linc/.Lincy/.Lincz`, `.Lfour/.Leight/.Lsixteen`).

- **Dependencies**
  - Requires translator `x86_64-xlate.pl`.
  - Uses external tool probing via `$ENV{CC}`, `nasm`, `ml64`.
  - Win64 path depends on `__imp_RtlVirtualUnwind` and emits `.pdata/.xdata` unwind metadata.

- **Integration role**
  - Primary high-performance ChaCha20 backend on x86_64 OpenSSL builds.
  - Supports diverse microarchitectures and message sizes with specialized kernels (notably TLS-sized and bulk-stream cases).

- **Risks / maintenance concerns**
  - Extremely complex dispatch and many specialized tails; high regression risk when touching length thresholds or lane reshuffles.
  - ABI-sensitive save/restore logic differs on Win64 vs SysV; unwind metadata must stay consistent with prologues.
  - AVX/AVX512 state transitions (`vzeroupper`/`vzeroall`) are correctness/perf critical.
  - Comment notes explicit suppression tradeoffs (e.g., AVX512F behavior on Skylake-X), implying non-obvious policy dependencies.

- **Study notes**
  - Start from dispatch tree in `ChaCha20_ctr32`, then inspect one backend at a time.
  - Focus on transpose/de-interlace sequences (`punpck*`, `vperm2i128`, `vshufi32x4`) since they dominate multi-lane complexity.
  - For Windows, verify SEH handlers (`se_handler`, `simd_handler`) against each function’s frame layout and saved-register set.


## FILE: `sources/security/openssl/crypto/chacha/asm/chachap10-ppc.pl`

- **Purpose**
  - Perl generator for PowerPC ChaCha20 AltiVec/VSX paths, including POWER10-oriented VSX implementations.
  - Provides two main routines: `.ChaCha20_ctr32_vsx_p10` (up to smaller ranges) and `.ChaCha20_ctr32_vsx_8x` (8-block parallel).

- **Important symbols / configuration**
  - Flavor-driven ABI/endian setup (`32` vs `64`, little vs big endian) controls opcodes, frame layout, and byte-permutation behavior.
  - Uses runtime constants via `Lconsts`/`Lsigma` and endian-dependent permutation tables.
  - Core generators: `VSX_lane_ROUND_4x`, `VSX_lane_ROUND_8x`.
  - 8x path aggressively uses full vector register file with explicit spill/restore of VMX and FPR callee-saved state.

- **Dependencies**
  - Requires `ppc-xlate.pl`.
  - Relies on perlasm endian rewrite post-processing (`be?` / `le?` prefixed instruction transformations).
  - Integrates with OpenSSL build-generated assembly pipeline for PPC targets.

- **Integration role**
  - Architecture-optimized ChaCha20 backend for PPC/POWER, especially POWER8/9/10 vector-heavy paths.
  - Supplies throughput-optimized parallel kernels for large buffers.

- **Risks / maintenance concerns**
  - Endianness-conditional instruction rewriting is subtle and error-prone.
  - 8x routine has very high register pressure and intricate temporary reuse; small edits can silently break lanes.
  - Complex prologue/epilogue with vrsave/FPR/VMX preservation must stay ABI-correct.
  - Tail handlers (`Ltail_vsx`, `Ltail_vsx_8x`, `Ltail_vsx_8x_1`) are repeated and branch-heavy, increasing edge-case risk.

- **Study notes**
  - Validate lane mapping logic first (how counters/key words are “smashed” and transposed).
  - Trace endian-specific `vperm`/`lvsl` handling carefully; correctness depends on final rewritten instruction stream.
  - Use comments around POWER8/9 behavior to understand why separate 4x vs 8x/vector-only strategy exists.

