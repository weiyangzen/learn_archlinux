# Research: sources/security/openssl/crypto/bn/asm/rsaz-3k-avxifma.pl

Source group: `group-026831-8d1897c0760d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/bn/asm/rsaz-2k-avxifma.pl`
- **Purpose:** Perl perlasm generator for AVX-IFMA RSAZ 2K (20-limb radix-2^52) Montgomery kernels and constant-time table extraction.
- **Key symbols:** `ossl_rsaz_avxifma_eligible`, `ossl_rsaz_amm52x20_x1_avxifma256`, `ossl_rsaz_amm52x20_x2_avxifma256`, `ossl_extract_multiplier_2x20_win5_avx`.
- **Config/probing:** Detects assembler/compiler IFMA capability (`gas>=2.40`, `clang>=16`, `nasm>=2.16 final`); `win64` path adds nonvolatile XMM save/restore + SEH metadata/handler.
- **Dependencies:** `x86_64-xlate.pl`, toolchain via `$ENV{CC}`/`$ENV{ASM}`, runtime `OPENSSL_ia32cap_P`, Windows `RtlVirtualUnwind`.
- **Integration role:** Backend primitive provider for RSA-2048 style exponentiation flow in BN/RSAZ; emits fast path or UD2 stubs + ineligible probe.
- **Risks/notes:** Heavy stack scratch shifting for lane/qword alignment is complex and fragile; correctness depends on dispatcher never calling UD2 stubs when unsupported; normalization/carry mask LUT logic is a critical audit hotspot.

## `sources/security/openssl/crypto/bn/asm/rsaz-3k-avx512.pl`
- **Purpose:** AVX512-IFMA-enabled (using YMM width to avoid downclocking) 3K RSAZ (30-limb, zero-padded to 32) AMM and table extraction generator.
- **Key symbols:** `ossl_rsaz_amm52x30_x1_ifma256`, `ossl_rsaz_amm52x30_x2_ifma256`, `ossl_extract_multiplier_2x30_win5`.
- **Config/probing:** IFMA enabled for `gas>=2.26`, `nasm>=2.1108` (Win), clang/LLVM checks (special Apple clang handling), clang major fallback.
- **Dependencies:** Same perlasm pipeline + toolchain probing + Win64 SEH unwinding.
- **Integration role:** Supplies RSA-3072 Montgomery multiply/extract primitives used by higher-level exponentiation windows.
- **Risks/notes:** Assumes padded 32-qword inputs for 30-digit math; mask-register carry handling (`k1..k7`) is dense and hard to review; fallback is UD2, so feature gating must stay exact.

## `sources/security/openssl/crypto/bn/asm/rsaz-3k-avxifma.pl`
- **Purpose:** Newer AVX-IFMA (non-AVX512 encoding path with `{vex}` IFMA ops) generator for 3K RSAZ primitives.
- **Key symbols:** `ossl_rsaz_amm52x30_x1_avxifma256`, `ossl_rsaz_amm52x30_x2_avxifma256`, `ossl_extract_multiplier_2x30_win5_avx`.
- **Config/probing:** IFMA checks tuned for `gas>=2.40`, clang>=16, Win NASM version rules; Win64 has full SEH sections/handler.
- **Dependencies:** `x86_64-xlate.pl`, compiler/assembler probes, `RtlVirtualUnwind` on Windows.
- **Integration role:** Alternative fast path for RSA-3072 on CPUs/toolchains supporting AVX-IFMA without relying on AVX512 codegen flow.
- **Risks/notes:** `x2` implementation is serialized into two passes (not true parallel lanes), increasing complexity and potential perf variance; table extractor reuses register names (`t8..t15` mapped to `ymm0..7`) intentionally sequentially but easy to misread/maintain.

## `sources/security/openssl/crypto/bn/asm/rsaz-4k-avx512.pl`
- **Purpose:** AVX512-IFMA-based (YMM execution) 4K RSAZ AMM and constant-time extractor generator for 40-limb radix-2^52.
- **Key symbols:** `ossl_rsaz_amm52x40_x1_ifma256`, `ossl_rsaz_amm52x40_x2_ifma256`, `ossl_extract_multiplier_2x40_win5`.
- **Config/probing:** Same AVX512 IFMA toolchain gating style as 3k-avx512; Win64 SEH emitted.
- **Dependencies:** perlasm translator, compiler/assembler capabilities, `RtlVirtualUnwind`/PE unwind sections on Windows.
- **Integration role:** Core RSA-4096 Montgomery backend for high-throughput private-key ops.
- **Risks/notes:** Large carry-propagation state (10 YMM limbs + mask chains) is high-risk for subtle off-by-one carry bugs; constant-time table scan is robust but expensive and sensitive to accidental control-flow edits.

## `sources/security/openssl/crypto/bn/asm/rsaz-4k-avxifma.pl`
- **Purpose:** AVX-IFMA variant of 4K RSAZ kernels (40-limb) with manual lane-shift/normalize logic using stack temporaries and blend masks.
- **Key symbols:** `ossl_rsaz_amm52x40_x1_avxifma256`, `ossl_rsaz_amm52x40_x2_avxifma256`, `ossl_extract_multiplier_2x40_win5_avx`.
- **Config/probing:** `gas>=2.40`, clang>=16, Win NASM checks; emits Win64 SEH where needed.
- **Dependencies:** xlate pipeline, assembler/compiler probing, Windows unwind APIs.
- **Integration role:** Non-AVX512 IFMA fast path for RSA-4096.
- **Risks/notes:** Very large stack scratch regions (`-328`, `-640`) and push/pop juggling in normalization increase maintenance risk; x2 is sequentialized into two independent loops; fallback UD2 requires reliable runtime dispatch.

## `sources/security/openssl/crypto/bn/asm/rsaz-avx2.pl`
- **Purpose:** Legacy/highly optimized AVX2 RSAZ backend for 1024-bit reduced-radix arithmetic and exponentiation helpers.
- **Key symbols:** `rsaz_1024_sqr_avx2`, `rsaz_1024_mul_avx2`, `rsaz_1024_red2norm_avx2`, `rsaz_1024_norm2red_avx2`, `rsaz_1024_scatter5_avx2`, `rsaz_1024_gather5_avx2`, `rsaz_avx2_eligible`.
- **Config/probing:** Detects AVX/AVX2 and ADX support across gas/nasm/ml64/clang; emits different eligibility behavior when ADX present; has old-assembler fallback stubs.
- **Dependencies:** `OPENSSL_ia32cap_P`, perlasm translator, optional Win64 SEH handler (`rsaz_se_handler`).
- **Integration role:** Provides RSA-2048-era arithmetic primitives and window-table scatter/gather used by BN exponentiation.
- **Risks/notes:** Extremely hand-scheduled mixed scalar+SIMD code and page-boundary workarounds are performance-critical but fragile; constant-time gather depends on mask-and-OR logic staying branchless; fallback stubs `ud2` if incorrectly dispatched.

## `sources/security/openssl/crypto/bn/asm/rsaz-x86_64.pl`
- **Purpose:** Scalar/ADX-capable x86_64 RSAZ 512-bit backend (targeting RSA1024 signing path) with gather/scatter and Montgomery reduction helpers.
- **Key symbols:** Public `rsaz_512_sqr`, `rsaz_512_mul`, `rsaz_512_mul_gather4`, `rsaz_512_mul_scatter4`, `rsaz_512_mul_by_one`, `rsaz_512_scatter4`, `rsaz_512_gather4`; internal `__rsaz_512_reduce`, `__rsaz_512_reducex`, `__rsaz_512_mul`, `__rsaz_512_mulx`, `__rsaz_512_subtract`.
- **Config/probing:** ADX/MULX toolchain detection (gas/nasm/ml64/clang) selects `reducex/mulx` paths; uses `OPENSSL_ia32cap_P` runtime checks.
- **Dependencies:** perlasm translator, assembler feature support, Win64 SEH support with unwind tables.
- **Integration role:** Baseline and fallback implementation for smaller RSAZ operations; modular assembly functions are called from BN/RSA code rather than monolithic exponentiation.
- **Risks/notes:** Mixed classic and ADX codepaths must remain behavior-identical; gather/scatter masking must stay constant-time; many ABI/SEH-specific prologue variants make regression risk high during refactors.

