# Research: sources/security/openssl/crypto/aes/asm/aesni-xts-avx512.pl

Source group: `group-026814-5b019ed8810c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/aes/asm/aesni-xts-avx512.pl`

- **Purpose**
  - Perl/perlasm generator for x86_64 AES-XTS assembly using AVX-512 (`VAES`, `VPCLMULQDQ`, `VBMI2`).
  - Emits 128-bit and 256-bit XTS encrypt/decrypt entry points plus a runtime eligibility probe.

- **Important symbols/config**
  - `aesni_xts_avx512_eligible`: checks `OPENSSL_ia32cap_P` feature bits (`avx512f/dq/bw/vl`, `vaes`, `vpclmulqdq`, `vbmi2`).
  - Generated functions: `aesni_xts_{128,256}_{encrypt,decrypt}_avx512`.
  - Compile-time gate: `$avx512vaes` decided via assembler/compiler version probes; fallback emits `ud2` stubs and eligibility returns 0.
  - Core helpers: `encrypt_by_four`, `encrypt_by_eight_zmm`, `encrypt_by_16_zmm`, decrypt counterparts, `initialize`, `decrypt_initial`, cipher-stealing paths.

- **Dependencies**
  - Depends on `x86_64-xlate.pl` (perlasm translation).
  - Uses toolchain detection via `$ENV{CC}` and possibly `nasm -v`.
  - Assumes OpenSSL key schedule layout and capability globals.

- **Integration role**
  - Backend implementation for OpenSSL AES-XTS fast path on capable Intel/AMD CPUs.
  - Length-tiered loops (`>=256`, `>=128`, tail path) integrate with XTS ciphertext-stealing semantics.

- **Risks**
  - Very high control-flow complexity (many length/tail/cipher-stealing branches).
  - Correctness sensitive to ABI save/restore (especially Win64 register/XMM handling).
  - Build-time feature detection is brittle across unusual toolchains.
  - `ud2` stubs require correct higher-level dispatch guarding.

- **Study notes**
  - Track tweak evolution first (GF(2^128) multiply-by-x logic), then round pipelines.
  - Compare encrypt/decrypt tail handling and stealing blocks carefully; most subtle bugs live there.

---

### `sources/security/openssl/crypto/aes/asm/aesp8-ppc.pl`

- **Purpose**
  - Perl/perlasm generator for POWER8 AES instruction backend (VMX/VSX), including key setup, block ops, CBC, CTR, and XTS.
  - Supports 32/64-bit and big-/little-endian flavors from one source.

- **Important symbols/config**
  - Flavor-derived ABI config: `$SIZE_T`, `$STU/$PUSH/$POP`, `$UCMP`, `$LITTLE_ENDIAN`.
  - Prefix namespace: `${prefix}` (`aes_p8_*` symbols).
  - Key APIs: `${prefix}_set_encrypt_key`, `${prefix}_set_decrypt_key`.
  - Mode APIs: `${prefix}_cbc_encrypt`, `${prefix}_ctr32_encrypt_blocks`, `${prefix}_xts_encrypt`, `${prefix}_xts_decrypt`.
  - Optimized internal kernels: `_aesp8_cbc_decrypt8x`, `_aesp8_ctr32_encrypt8x`, `_aesp8_xts_{en,de}crypt6x`.
  - Endian rewrite system (`le?`, `be?`, `?op`) and endian-aware constant emission at file end.

- **Dependencies**
  - Depends on `ppc-xlate.pl`.
  - Relies on POWER8 AES/vector instructions and VSX-enabled execution context (`MSR.VSX`).
  - Uses OpenSSL AES key schedule layout (`rounds` stored at offset `240`).

- **Integration role**
  - Primary PPC AES acceleration layer for multiple block modes.
  - Contains “tweak chaining” XTS behavior when `key2 == NULL` (processes full blocks only, updates tweak in-place).

- **Risks**
  - Extremely complex register/stack choreography; ABI mistakes are costly.
  - Endian transformation layer adds non-obvious maintenance risk.
  - Performance-oriented unaligned VSX accesses may still fault at page boundaries (noted in header rationale).
  - Large duplicated fast/slow/tail logic increases chance of mode-specific regressions.

- **Study notes**
  - Read in passes: key schedule -> single-block -> CBC/CTR -> XTS -> 8x/6x optimized paths.
  - The post-processing rewrite loop is essential; generated output differs materially by flavor/endian.

---

### `sources/security/openssl/crypto/aes/asm/aest4-sparcv9.pl`

- **Purpose**
  - Perl generator for SPARC T4 AES backend using hardware AES round instructions.
  - Produces key setup plus CBC/CTR/XTS mode implementations for 128/192/256-bit keys.

- **Important symbols/config**
  - Imports `sparcv9_modes.pl`; uses helpers like `alg_cbc_encrypt_implement`, `alg_ctr32_implement`, `alg_xts_implement`, `emit_assembler`.
  - Core entry points: `aes_t4_encrypt`, `aes_t4_decrypt`, `aes_t4_set_encrypt_key`, `aes_t4_set_decrypt_key`.
  - Internal round kernels: `_aes{128,192,256}_{encrypt,decrypt}_{1x,2x}` and loadkey helpers.
  - `$::evp` flag controls whether EVP-oriented module is generated vs direct `AES_*` compatibility wrappers.

- **Dependencies**
  - Depends on `sparcv9_modes.pl` and `arch/sparc_arch.h`.
  - Requires SPARC T4 AES instructions (`aes_eround*`, `aes_dround*`, key expand ops).

- **Integration role**
  - Supplies SPARC hardware-accelerated AES for OpenSSL EVP paths; optional direct `AES_*` symbol aliases when not EVP mode.
  - Handles unaligned input/output with alignment/faligndata/partial-store logic.

- **Risks**
  - Tight instruction scheduling and interleaving are performance-critical and hard to modify safely.
  - Alignment assumptions are subtle; comments note EVP layer is expected to satisfy key/IV alignment constraints.
  - Large generated mode surface means key schedule layout or round-count changes can cascade widely.

- **Study notes**
  - Start from header performance model to understand why 1x vs 2x kernels exist.
  - Follow one key size (128) end-to-end first, then map 192/256 diffs (extra rounds, loadkey ranges).

