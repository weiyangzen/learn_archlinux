# Research: sources/security/openssl/crypto/ml_kem/build.info

Source group: `group-026890-8470e28ed5c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/ml_kem/build.info`

**Purpose**
- Build recipe for OpenSSL’s ML-KEM implementation inside `crypto/ml_kem`.
- Decides whether to include optional PPC64 assembly NTT/INTT sources and propagates required preprocessor defines.

**Important symbols/configuration**
- `LIBS = ../../libcrypto`: target library context.
- `IF[{- !$disabled{asm} -}]`: only consider asm when global asm is enabled.
- `MLKEM_NTT_PPC_ASM` define is prepared for `ppc64`.
- Assembly sources:
  - `asm/mlkem_ntt_ppc64le.S`
  - `asm/mlkem_intt_ppc64le.S`
- OS guard excludes AIX and macOS for PPC asm path.
- `IF[{- !$disabled{'ml-kem'} -}]`: gates ML-KEM object inclusion entirely.
- `SOURCE[...]=$COMMON` adds C+asm sources to both:
  - `../../libcrypto`
  - `../../providers/libfips.a`
- `DEFINE[...]=$MLKEMDEF` applies architecture define to both libraries/modules.

**Dependencies**
- Depends on OpenSSL unified build variable expansion (`$target{asm_arch}`, `$target{sys_id}`).
- Depends on architecture-specific asm files existing for eligible PPC64LE builds.

**Integration role**
- Ensures the same ML-KEM implementation (and defines) is built consistently for core crypto and FIPS provider.
- Enables runtime C/asm dispatch in C code by setting compile-time macro(s) when appropriate.

**Risks**
- Platform condition mismatch could silently disable asm optimizations.
- Divergence risk if defines/sources were applied to one library but not the other (this file explicitly avoids that).

**Study notes**
- Cross-check with `ml_kem.c` runtime init (`ml_kem_ntt_init`) to see how compile-time `MLKEM_NTT_PPC_ASM` is consumed.
- For performance investigations, verify whether target triplet selects `ppc64` asm arch and passes OS filters.


## `sources/security/openssl/crypto/ml_kem/ml_kem.c`

**Purpose**
- Full ML-KEM (FIPS 203) implementation in OpenSSL: keygen, encapsulation, decapsulation, key parse/encode, math/NTT, and provider-facing key API.
- Includes constant-time hardening and optional PPC64LE accelerated NTT backend.

**Important symbols/configuration**
- Compile-time invariants:
  - Seed/shared-secret/random-byte size relationships.
  - `UINT_MAX >= UINT32_MAX`.
- Core numeric constants/macros:
  - `DEGREE`, `INVERSE_DEGREE`, `ML_KEM_PRIME`, Barrett constants.
- Variant metadata table:
  - `vinfo_map` for 512/768/1024 (`rank`, `du/dv`, byte sizes, security category, EVP type).
- Key storage layout macros:
  - Public alloc has `t` and expanded matrix `m`.
  - Private alloc has `s` and `z` (+ optional `d` handling).
- Precomputed arrays:
  - `kNTTRoots`, `kInverseNTTRoots`, `kModRoots`.
- Runtime NTT dispatch:
  - `CRYPTO_THREAD_run_once` + `ml_kem_ntt_init`.
  - Optional PPC path controlled by `MLKEM_NTT_PPC_ASM`, `_ARCH_PPC64`, endian/capability checks.

**Dependencies**
- OpenSSL EVP digest API (`EVP_MD_CTX`, SHAKE128/256, SHA3-256/512 fetch/use).
- OpenSSL random API (`RAND_priv_bytes_ex`, `RAND_bytes_ex`).
- OpenSSL constant-time helpers (`constant_time_*`, `constish_time_true`, classify/declassify macros).
- OpenSSL memory/security primitives (`OPENSSL_secure_malloc/free`, cleanse).
- Provider error system (`ERR_raise_data`, `PROV_R_INVALID_KEY`).
- Internal ML-KEM types/macros from `"crypto/ml_kem.h"`.

**Integration role**
- Exports provider-consumable key lifecycle and operations:
  - `ossl_ml_kem_key_new/free/dup`
  - parse/encode pub/private/seed
  - `ossl_ml_kem_genkey`
  - `ossl_ml_kem_encap_seed`, `ossl_ml_kem_encap_rand`, `ossl_ml_kem_decap`
  - public-key comparison
- Bridges NIST wire formats and internal expanded representations (`t`, `m`, `s`, `z`, optional `d`).
- Used by both normal and FIPS provider builds (per `build.info`).

**Security and correctness design highlights**
- Constant-time modular arithmetic (`reduce_once`, `reduce`, constant-time selection on decap).
- Explicit commentary and mitigations around “clangover” timing concerns.
- FO-transform behavior in decapsulation: compute failure key and select in constant time based on ciphertext re-encryption match.
- Key material cleansing/reset paths are explicit and centralized (`ossl_ml_kem_key_reset`).
- Parsing validates 12-bit decoded coefficients are `< q`; private key parse checks embedded pubkey hash consistency.

**Risks / review hotspots**
- Side-channel sensitivity is concentrated in decode/decompress, NTT math, and decap compare/select paths.
- Large stack temporaries in `encap/decap` macro cases are bounded but non-trivial; platform stack constraints matter.
- Correctness depends heavily on precomputed root tables and reduction bounds; any accidental edits are high risk.
- `vector_decode_decompress_ntt` intentionally ignores decode validity in decrypt path (documented as acceptable for malformed ciphertext timing model); this is a deliberate threat-model choice worth revalidating.
- Digest fetch failure path can make key creation fail if SHA3/SHAKE algorithms unavailable in provider/property context.

**Study notes**
- Best reading order:
  1. `vinfo_map` + size macros (object model),
  2. scalar/vector ops (encode/decode/compress/NTT),
  3. `genkey`, `encap`, `decap`,
  4. provider API wrappers.
- Map functions directly to FIPS 203 references in comments (Algorithms 5–20 are annotated inline).
- For performance study: compare generic `scalar_ntt_generic` vs PPC asm dispatch path and call frequency in `genkey/encrypt/decrypt`.
- For security study: focus on constant-time annotations/classification macros and failure-handling logic in `decap`.

