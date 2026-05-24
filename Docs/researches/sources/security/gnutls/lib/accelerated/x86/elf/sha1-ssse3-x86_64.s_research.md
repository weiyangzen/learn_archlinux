# Research: sources/security/gnutls/lib/accelerated/x86/elf/sha1-ssse3-x86_64.s

Source group: `group-026643-07e341e104c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/lib/accelerated/x86/elf/ghash-x86_64.s`

- **Purpose:** x86_64 GHASH/GCM core for AES-GCM, with multiple implementations: table-based (`gcm_gmult_4bit`, `gcm_ghash_4bit`), PCLMULQDQ (`gcm_init_clmul`, `gcm_gmult_clmul`, `gcm_ghash_clmul`), and AVX wrappers (`gcm_init_avx`, `gcm_gmult_avx`, `gcm_ghash_avx`).
- **Important symbols/config:** reduction and byte-swap constants (`.L0x1c2_polynomial`, `.Lbswap_mask`, `.L7_mask`, `.L7_mask_poly`), nibble/byte reduction tables (`.Lrem_4bit`, `.Lrem_8bit`), and heavy use of encoded `.byte` opcodes for CLMUL/SHA-era instructions.
- **Dependencies:** runtime CPU feature state via `GNUTLS_x86_cpuid_s`; this file assumes callers route to compatible entry points and uses cpuid bits internally in `gcm_ghash_clmul` for loop strategy.
- **Integration role:** performance backend for GCM authentication in GnuTLS accelerated x86 path; `init_*` builds precomputed hash subkey tables, then `gmult`/`ghash` consume them during record/tag processing.
- **Risks:** high complexity and hand-unrolled math over GF(2^128) make maintenance/regression risk high; cpuid gating errors can cause illegal instructions; table/index arithmetic and endianness transforms are correctness-sensitive.
- **Study notes:** start from `gcm_init_*` table layout, then trace one block through `gcm_gmult_*`; verify how `.Lrem_4bit/.Lrem_8bit` implement reduction polynomial `x^128 + x^7 + x^2 + x + 1`.

## `sources/security/gnutls/lib/accelerated/x86/elf/sha1-ssse3-x86.s`

- **Purpose:** 32-bit x86 SHA-1 compression function `sha1_block_data_order`, fully unrolled over 80 rounds.
- **Important symbols/config:** only one exported symbol (`sha1_block_data_order`); round constants are inlined as immediates (`1518500249`, `1859775393`, `2400959708`, `3395469782`).
- **Dependencies:** 32-bit ABI/calling convention and SHA-1 state layout at `ctx[0..4]`; no runtime feature dispatch inside this file.
- **Integration role:** accelerated low-level SHA-1 block transform for 32-bit builds in GnuTLS/OpenSSL-derived crypto backend.
- **Risks:** extremely long hand-unrolled integer sequence is hard to audit; tiny edit mistakes can silently corrupt digests; stack-slot message schedule reuse is fragile for manual changes.
- **Study notes:** map registers to SHA-1 working vars (A/B/C/D/E), then track how stack words `0(%esp)..60(%esp)` evolve into message schedule `W[t]`.

## `sources/security/gnutls/lib/accelerated/x86/elf/sha1-ssse3-x86_64.s`

- **Purpose:** x86_64 SHA-1 backend with runtime dispatch plus multiple implementations: scalar (`.Lialu`), SSSE3, AVX, AVX2, and SHA extensions (`sha1_block_data_order_shaext`).
- **Important symbols/config:** dispatcher in `sha1_block_data_order` reads `GNUTLS_x86_cpuid_s` and jumps to `_shaext_shortcut`, `_avx2_shortcut`, `_avx_shortcut`, or `_ssse3_shortcut`; constants table `K_XX_XX` includes SHA-1 K values and byte-shuffle masks.
- **Dependencies:** correctness of cpuid capability bits prepared by GnuTLS; per-path assumptions about instruction availability (SSSE3/AVX/AVX2/BMI2/SHA-NI).
- **Integration role:** primary SHA-1 compression entrypoint on x86_64, selecting best microarchitecture path at runtime while preserving one API symbol.
- **Risks:** dispatch-condition mistakes can route to unsupported instructions; multiple large codepaths increase test matrix burden; AVX paths require `vzeroupper` discipline (present).
- **Study notes:** read in order: dispatch logic, scalar baseline semantics, then compare SSSE3/AVX/AVX2 against baseline for functional equivalence.

## `sources/security/gnutls/lib/accelerated/x86/elf/sha256-avx-x86_64.s`

- **Purpose:** `sha256_multi_block` multi-buffer SHA-256 compression for x86_64, processing up to 4 independent streams in parallel.
- **Important symbols/config:** exported `sha256_multi_block`; huge replicated constant table `K256`; byte-swap vector `.Lpbswap`; lane control/counts stored on stack (`(%rbx)` area) and masked with SIMD comparisons.
- **Dependencies:** expected caller-provided lane descriptor layout in `%rsi` (pointer/count pairs per lane); SHA-256 state layout in `%rdi`; SIMD instruction availability consistent with how this object is selected.
- **Integration role:** high-throughput backend for parallel SHA-256 workloads in accelerated crypto paths (hash/HMAC style batching).
- **Risks:** lane masking and dummy-pointer substitution (`cmovle` to constants base) are subtle; descriptor layout mismatch can cause invalid reads/writes; large unrolled loop is difficult to modify safely.
- **Study notes:** first decode the per-lane descriptor format and count update logic, then trace one major loop iteration (`.Loop` + `.Loop_16_xx`) to understand schedule generation and per-lane state accumulation.

