# Research: sources/security/gnutls/lib/accelerated/x86/macosx/sha1-ssse3-x86_64.s

Source group: `group-026647-e3b4499fe5ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/lib/accelerated/x86/macosx/ghash-x86_64.s`

- **Purpose:** Optimized GHASH/GCM primitives for x86_64 on macOS, with multiple backends: table-based (`4bit`), PCLMULQDQ (`clmul`), and AVX variants.
- **Important symbols:**
  - `_gcm_gmult_4bit`, `_gcm_ghash_4bit`: classic table/reduction implementation.
  - `_gcm_init_clmul`, `_gcm_gmult_clmul`, `_gcm_ghash_clmul`: carry-less multiply path.
  - `_gcm_init_avx`, `_gcm_gmult_avx`, `_gcm_ghash_avx`: AVX-encoded equivalents; `_gcm_gmult_avx` jumps to CLMUL core.
  - Tables/constants: `L$rem_4bit`, `L$rem_8bit`, `L$bswap_mask`, `L$0x1c2_polynomial`, `L$7_mask`.
- **Dependencies/configuration:** Uses x86 SIMD/PCLMUL instructions and runtime feature checks via `_GNUTLS_x86_cpuid_s` (notably in CLMUL GHASH path). Assumes caller passed precomputed key tables in expected layout.
- **Integration role:** Low-level hot path for AES-GCM authentication/tag computation in GnuTLS accelerated crypto layer.
- **Risks:**
  - Extremely fragile ABI/ISA-specific code; small calling convention or alignment mistakes are catastrophic.
  - Runtime dispatch correctness is critical; wrong feature gating can trigger illegal instructions.
  - High maintenance cost (auto-generated assembly, hard to patch manually).
- **Study notes:** Start by mapping each exported symbol to GHASH math stages (init/precompute, per-block multiply, streamed hash), then trace where key-table layout is produced/consumed.

---

## `sources/security/gnutls/lib/accelerated/x86/macosx/sha1-ssse3-x86.s`

- **Purpose:** 32-bit x86 SHA-1 compression routine (`_sha1_block_data_order`) for processing message blocks.
- **Important symbols/config:** Single exported function, fully unrolled 80 rounds, round constants embedded as immediates (`1518500249`, `1859775393`, `2400959708`, `3395469782`), stack-resident message schedule words.
- **Dependencies:** i386 SysV-style calling convention (cdecl on macOS), integer instructions (`bswap`, rotates, logical ops); no runtime cpuid dispatch inside this file.
- **Integration role:** Legacy/fallback accelerated path for SHA-1 block transform on 32-bit builds.
- **Risks:**
  - SHA-1 is cryptographically deprecated for collision resistance; safe only where protocol allows non-collision-critical use.
  - Fully unrolled hand-optimized assembly is difficult to audit for subtle state-update bugs.
- **Study notes:** Verify state variable rotation flow (`a,b,c,d,e`) against RFC 3174/6234 step equations; this file is easiest read as a direct round-by-round expansion.

---

## `sources/security/gnutls/lib/accelerated/x86/macosx/sha1-ssse3-x86_64.s`

- **Purpose:** Main x86_64 SHA-1 block transform with runtime dispatch to best available implementation.
- **Important symbols:**
  - Entry: `_sha1_block_data_order`.
  - Paths: `L$ialu` (scalar), `_ssse3_shortcut`, `_avx_shortcut`, `_avx2_shortcut`, `_shaext_shortcut`.
  - Feature source: `_GNUTLS_x86_cpuid_s` words at offsets `+0/+4/+8`.
  - Constant table: `K_XX_XX` (round constants + byte-shuffle masks).
- **Dependencies/configuration:** Requires accurate CPU feature detection; uses SSSE3/AVX/AVX2/SHA-NI instructions depending on dispatch result.
- **Integration role:** High-throughput SHA-1 compressor for 64-bit macOS builds; central fast path selected per CPU capability.
- **Risks:**
  - Dispatch bugs can silently pick suboptimal or invalid ISA path.
  - Multiple implementations increase verification burden (same digest correctness across all paths).
  - AVX/SSE transition hygiene (`vzeroupper`) must remain correct to avoid penalties/corruption on mixed code paths.
- **Study notes:** Treat it as five implementations sharing one API. Validate with cross-path test vectors and forced feature masks.

---

## `sources/security/gnutls/lib/accelerated/x86/macosx/sha256-avx-x86_64.s`

- **Purpose:** Multi-buffer SHA-256 compressor (`_sha256_multi_block`) processing 4 independent lanes in parallel with SIMD.
- **Important symbols/config:**
  - `_sha256_multi_block` only exported entry.
  - Uses `K256` round constants and `L$pbswap` byte-swap masks.
  - Maintains vectorized state words in `%xmm8..%xmm15`; builds/updates message schedule in stack workspace.
- **Dependencies:** x86_64 SIMD integer ops plus `pshufb`-style byte shuffles; expects specific descriptor layout in `rsi` (per-lane pointer/counter fields) and vectorized state layout at `rdi`.
- **Integration role:** Throughput-oriented SHA-256 backend for workloads with multiple independent buffers (e.g., batched hashing in TLS/PKI paths).
- **Risks:**
  - Interface/layout coupling is tight; descriptor/state struct mismatch will break correctness.
  - Large auto-generated loop body is hard to reason about and easy to regress when porting.
  - Constant-time is not a primary concern for hash compression, but memory safety/alignment assumptions are critical.
- **Study notes:** First reverse the lane descriptor contract (`rsi` stride/fields), then map one loop iteration to standard SHA-256 round equations and schedule recurrences.

