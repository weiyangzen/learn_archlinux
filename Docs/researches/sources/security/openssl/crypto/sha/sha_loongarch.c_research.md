# Research: sources/security/openssl/crypto/sha/sha_loongarch.c

Source group: `group-026917-9cd642eb27dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/sha/build.info`
- **Purpose:** Build recipe for SHA/SHA-2/SHA-3 (Keccak) sources and per-architecture assembly in OpenSSL `crypto/sha`.
- **Important symbols/config:** `$SHA1ASM_*`, `$SHA1DEF_*`, `$KECCAK1600ASM_*`, `DEFINE[...]` propagate `SHA1_ASM/SHA256_ASM/SHA512_ASM/KECCAK1600_ASM`; `INCLUDE_C_SHA256/INCLUDE_C_SHA512` used on targets that keep C fallback alongside ASM.
- **Dependencies:** Perl asm generators under `asm/*.pl`, `../perlasm/*`, target metadata (`$target{asm_arch}`), build flags (`disabled{asm,module,shared}`).
- **Integration role:** Selects optimized objects and compile-time defines for `libcrypto`, `providers/libfips.a`, `libdefault.a`, and conditionally `liblegacy.a`; central switchboard for hash backend composition.
- **Risks:** Mis-set defines can create symbol mismatches (e.g., ASM selected without compatible C fallback); provider define divergence can break behavior parity; architecture-specific generation is high maintenance.
- **Study notes:** Start from `$SHA1ASM_{asm_arch}` resolution path, then `SOURCE[...]`/`DEFINE[...]`; RISC-V and LoongArch entries are useful examples of mixed ASM+C dispatch strategy.

### `sources/security/openssl/crypto/sha/keccak1600.c`
- **Purpose:** Core Keccak-f[1600] permutation plus generic `SHA3_absorb`/`SHA3_squeeze` implementation used by SHA-3/SHAKE.
- **Important symbols/config:** Variant macros `KECCAK_REF/1X/1X_ALT/2X/INPLACE`; `BIT_INTERLEAVE`; `KECCAK_COMPLEMENTING_TRANSFORM`; round constants `iotas`, rotation table `rhotates`; `ROL64`, `BitInterleave`, `BitDeinterleave`.
- **Dependencies:** `internal/nelem.h`, `assert`, compile-time architecture macros; optional exclusion when `KECCAK1600_ASM` and no `SELFTEST`.
- **Integration role:** Supplies canonical C fallback and selftest harness; exported absorb/squeeze are consumed by higher-level SHA3 context code (`sha3.c`).
- **Risks:** Heavy macro/config branching makes correctness auditing hard; endian/interleave paths are subtle; squeeze API contract (`next` and block-multiple behavior) can be misused by callers.
- **Study notes:** Read from `SHA3_absorb`/`SHA3_squeeze` first, then map back to selected `KeccakF1600` variant; `KECCAK_2X` is default optimization path.

### `sources/security/openssl/crypto/sha/sha1_one.c`
- **Purpose:** One-shot digest wrappers for SHA1/224/256/384/512 APIs.
- **Important symbols/config:** `ossl_sha1()` uses low-level `SHA1_Init/Update/Final`; public `SHA1/SHA224/...` wrappers use `EVP_Q_digest`.
- **Dependencies:** `<openssl/sha.h>`, `<openssl/evp.h>`, `OPENSSL_cleanse`.
- **Integration role:** Compatibility layer for legacy one-call functions while routing most algorithms through EVP/provider model.
- **Risks:** Static internal output buffer when `md==NULL` is not thread-safe/reentrant; low-level SHA-1 path is deprecated and legacy-sensitive.
- **Study notes:** Compare `ossl_sha1` vs `SHA1` behavior to understand transition from legacy low-level APIs to EVP dispatch.

### `sources/security/openssl/crypto/sha/sha1dgst.c`
- **Purpose:** SHA-1 digest support glue plus SHA1 control hook for SSLv3 handshake MAC behavior.
- **Important symbols/config:** `ossl_sha1_ctrl(..., EVP_CTRL_SSL3_MASTER_SECRET, ...)`; enforces `mslen == 48`; uses pad1 `0x36` and pad2 `0x5c`.
- **Dependencies:** `sha_local.h` (pulls shared md32 machinery), `<openssl/evp.h>`, `<openssl/sha.h>`.
- **Integration role:** Provides legacy SSLv3-specific SHA1 control path needed by EVP internals for old protocol compatibility.
- **Risks:** Security-sensitive legacy surface (SSLv3); strict parameter assumptions; easy to break if refactoring low-level SHA1 lifecycle.
- **Study notes:** This file relies on `crypto/md32_common.inc` via `sha_local.h` for core SHA1 transform/update/final behavior.

### `sources/security/openssl/crypto/sha/sha256.c`
- **Purpose:** SHA-224/SHA-256 core implementation, init/finalization glue, and optional C compression function fallback.
- **Important symbols/config:** `SHA224_Init`, `SHA256_Init`, `ossl_sha256_192_init`; `HASH_MAKE_STRING` handles variable digest lengths; `SHA256_ASM`/`INCLUDE_C_SHA256`; `K256` constants; `OPENSSL_SMALL_FOOTPRINT`.
- **Dependencies:** `crypto/md32_common.inc`, `internal/endian.h`, optional inline asm/intrinsics (notably RISC-V crypto extensions).
- **Integration role:** Shared engine behind low-level SHA2 APIs; build-time can swap compression routine to ASM while keeping common update/final framework.
- **Risks:** Macro-heavy code is hard to audit; endian/alignment fast paths are bug-prone; mixed ASM/C fallback paths must stay ABI-compatible.
- **Study notes:** Separate concerns: md32 framework (buffering/padding) vs `sha256_block_data_order` (compression); then inspect arch-specific overrides selected in `build.info`.

### `sources/security/openssl/crypto/sha/sha3.c`
- **Purpose:** Stateful SHA3/SHAKE context operations and platform-method dispatch around absorb/final/squeeze.
- **Important symbols/config:** `KECCAK1600_CTX`, `xof_state` transitions (`INIT/ABSORB/SQUEEZE/FINAL`), method table `PROV_SHA3_METHOD`; defaults plus s390x and ARMv8.2 SHA3 paths.
- **Dependencies:** `internal/sha3.h`, `internal/common.h`, optional `arch/s390x_arch.h`, `arch/arm_arch.h`, external `SHA3_absorb/SHA3_squeeze`.
- **Integration role:** Provider-facing orchestration layer that enforces buffering, padding, XOF multi-call semantics, and CPU-capability-based acceleration.
- **Risks:** State-machine misuse can cause invalid call sequences; squeeze buffering logic is subtle; platform-specific methods must preserve exact semantics of default path.
- **Study notes:** Focus on `ossl_sha3_absorb`, `ossl_sha3_final_default`, `ossl_shake_squeeze_default`, then hardware method overrides; `ossl_shake256_new()` shows full initialization pattern.

### `sources/security/openssl/crypto/sha/sha3_encode.c`
- **Purpose:** SP800-185 encoding primitives used by SHA3-derived constructions (e.g., cSHAKE/KMAC).
- **Important symbols/config:** `ossl_sp800_185_right_encode`, `ossl_sp800_185_encode_string`, `ossl_sp800_185_bytepad`; helper `get_encode_size`.
- **Dependencies:** `crypto/sha.h`, provider error stack (`ERR_raise`, `PROV_R_LENGTH_TOO_LARGE`), `ossl_assert`.
- **Integration role:** Utility layer for NIST framing/padding formats; supports provider implementations that need domain separation encodings.
- **Risks:** Length accounting errors can cause truncation/overflow bugs; `w <= 255` assertion and output-size contracts must be respected by callers.
- **Study notes:** Verify each function against SP800-185 equations; test edge cases (`in == NULL`, `out == NULL`, `bits == 0`, max `size_t` lengths).

### `sources/security/openssl/crypto/sha/sha512.c`
- **Purpose:** SHA-384/SHA-512 family core implementation, including SHA-512/224 and SHA-512/256 variants.
- **Important symbols/config:** init vectors (`SHA512_Init`, `SHA384_Init`, `sha512_224_init`, `sha512_256_init`); `SHA512_Update_thunk`; `SHA512_Final` variable output handling; `SHA512_ASM`/`INCLUDE_C_SHA512`; `K512`.
- **Dependencies:** `openssl/byteorder.h`, `crypto/sha.h`, optional inline asm for x86/ARM/PPC/RISC-V and endian helpers.
- **Integration role:** Primary low-level SHA-512 compression/update/final engine; architecture-specific compression can replace or complement C path.
- **Risks:** Very complex preprocessor matrix across compilers/architectures; endian conversion paths and alignment assumptions are high-risk areas.
- **Study notes:** Understand dataflow via `SHA512_Update_thunk` + `sha512_block_data_order`; `SHA512_Final` truncation logic is important for variant correctness.

### `sources/security/openssl/crypto/sha/sha_local.h`
- **Purpose:** Internal SHA-1 implementation header combining init/update/final scaffolding and compression logic templates.
- **Important symbols/config:** md32 macro contract (`HASH_*`), initial constants `INIT_DATA_h*`, round constants `K_*`, boolean functions `F_*`, `HASH_BLOCK_DATA_ORDER`.
- **Dependencies:** `internal/endian.h`, `crypto/md32_common.inc`, optional `SHA1_ASM` override.
- **Integration role:** Supplies actual SHA1 core used by `sha1dgst.c`; consolidates low-level logic in one internal header for inlining/template reuse.
- **Risks:** Header-defined function bodies and macro indirection increase maintenance burden; easy to introduce subtle behavior changes during refactors.
- **Study notes:** Treat as two layers: md32 generic framework + SHA1 round macros; compare `OPENSSL_SMALL_FOOTPRINT` and default paths for perf/size tradeoffs.

### `sources/security/openssl/crypto/sha/sha_loongarch.c`
- **Purpose:** LoongArch runtime dispatch for SHA-256/SHA-512 block functions.
- **Important symbols/config:** `OPENSSL_loongarch_hwcap_P & LOONGARCH_HWCAP_LSX`; routes to `_lsx` or `_la64v100` implementations.
- **Dependencies:** `arch/loongarch_arch.h`, external architecture-specific compression symbols.
- **Integration role:** Thin CPU-feature selector bridging generic API symbol names to optimized LoongArch backends.
- **Risks:** Wrong capability detection or missing symbols leads to runtime failure/perf regression; requires build/link consistency with generated ASM/C objects.
- **Study notes:** Keep dispatch minimal and side-effect free; verify fallback path availability on non-LSX systems.

### `sources/security/openssl/crypto/sha/sha_ppc.c`
- **Purpose:** PPC runtime dispatch for SHA-256/SHA-512 compression.
- **Important symbols/config:** `OPENSSL_ppccap_P & PPC_CRYPTO207` selects POWER8 crypto path (`*_p8`) vs generic PPC path.
- **Dependencies:** `arch/ppc_arch.h`, exported `sha256_block_p8/sha512_block_p8` and `*_ppc`.
- **Integration role:** Dynamic backend selection without changing higher-level SHA2 code paths.
- **Risks:** Capability bit assumptions must match platform probe code; function signatures use `void *` so type safety is weak.
- **Study notes:** Similar dispatch pattern to other arch files; good reference for minimal runtime feature gating.

### `sources/security/openssl/crypto/sha/sha_riscv.c`
- **Purpose:** RISC-V runtime dispatch for SHA-256/SHA-512 compression across scalar/vector crypto extension sets.
- **Important symbols/config:** Checks `RISCV_HAS_ZVKB`, `RISCV_HAS_ZVKNHA/ZVKNHB`, `RISCV_HAS_ZBB`, `riscv_vlen() >= 128`; SHA-512 fallback can call C path `sha512_block_data_order_c`.
- **Dependencies:** `arch/riscv_arch.h`, multiple specialized backends (`zbb`, vector crypto, baseline risc-v).
- **Integration role:** Chooses fastest available implementation at runtime while preserving correctness fallback.
- **Risks:** Complex feature matrix increases test burden; vector-length threshold is correctness/perf sensitive; mismatch with compile-time availability can break linking.
- **Study notes:** Pair this file with `build.info` RISC-V defines (`INCLUDE_C_SHA256/SHA512`) to understand why C fallback symbols are explicitly retained.

