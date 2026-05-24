# Research: sources/security/openssl/crypto/ec/ec2_smpl.c

Source group: `group-026856-fd902b6153cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/ec/build.info`

- **Purpose**
  - Build manifest for EC crypto sources: chooses per-arch assembly/C fast paths, defines feature macros, and assigns EC sources to `libcrypto` and provider archives.

- **Important symbols/config**
  - Arch source selectors: `$ECASM_<arch>`, `$ECDEF_<arch>`, resolved via `$target{asm_arch}`.
  - Feature gates: `asm`, `ecx`, `sm2`, `sm2-precomp`, `ec_nistp_64_gcc_128`, `module`, `shared`.
  - Macros propagated to multiple outputs: `DEFINE[...]=$ECDEF` for `libcrypto`, `libfips`, `libdefault`, and conditional `liblegacy`.
  - Generated asm outputs (Perl scripts under `asm/`), e.g. `ecp_nistz256-*.S/.s`, `x25519-*.s`, `ecp_sm2p256-*.S`.

- **Dependencies**
  - Depends on OpenSSL Configure template logic (`IF[...]`, `$disabled{...}`, `$target{...}`).
  - Depends on generated assembly toolchain and platform assembler syntax differences (`.S` vs `.s`).

- **Integration role**
  - Central wiring point that determines which EC/ECX implementation objects exist and which compile-time defines activate corresponding code paths in sources like `curve25519.c`.

- **Risks**
  - Feature/arch combinatorics are complex; mis-gated defines can cause missing symbol/perf regressions.
  - Conditional include lines are easy to misread; unusual entries (e.g., cross-arch-looking includes) merit build-matrix validation.

- **Study notes**
  - Trace one target end-to-end: selected `$ECASM/$ECDEF` -> generated asm -> `SOURCE[...]` membership -> runtime fast-path macros.

---

## `sources/security/openssl/crypto/ec/curve25519.c`

- **Purpose**
  - Core X25519/Ed25519 implementation file: field arithmetic, scalar multiplication, EdDSA sign/verify, key derivation, and scalar reduction/mod-arithmetic helpers.

- **Important symbols/config**
  - Multi-backend field math:
    - `BASE_2_64_IMPLEMENTED` (x86_64 + `X25519_ASM` eligible path).
    - `BASE_2_51_IMPLEMENTED` (asm or `INT128_MAX` path).
    - Reference fallback `fe[10]` (base 2^25.5).
  - X25519 entrypoints: `ossl_x25519`, `ossl_x25519_public_from_private`.
  - Ed25519 entrypoints: `ossl_ed25519_sign`, `ossl_ed25519_verify`, `ossl_ed25519_public_from_private`, `ossl_ed25519_pubkey_verify`.
  - Domain separation helper: `hash_init_with_dom` (`dom2flag`, `phflag`, `csflag`, optional context).
  - Large precompute tables (`k25519Precomp`, `Bi`) for base-point scalar ops.

- **Dependencies**
  - Internal ECX/EC internals: `crypto/ecx.h`, `ec_local.h`.
  - Digest/provider layer: `EVP_MD_fetch`, `EVP_MD_CTX`, `SN_sha512`.
  - Constant-time utilities: `CRYPTO_memcmp`, `OPENSSL_cleanse`.
  - Optional asm symbols exported elsewhere (`x25519_fe*_...`, `x25519_fe64_eligible`).

- **Integration role**
  - Implements the ECX algorithmic core used by higher-level key/method/provider glue (selected into build when `ecx` enabled in `build.info`).

- **Risks**
  - Mix of constant-time and explicit var-time routines (`*_vartime`); correctness relies on using var-time only with public inputs (as done in verify paths).
  - Extremely large static tables increase footprint and audit burden.
  - Multiple arithmetic backends increase test surface; backend-specific divergence bugs are possible.
  - Ed25519 verification’s strict scalar range checks are critical; any change here is high risk.

- **Study notes**
  - Start from public APIs, then descend: API -> scalar mult/signature flow -> field backend chosen by macros.
  - Compare the three field representations to understand invariant/carry assumptions and reduction boundaries.

---

## `sources/security/openssl/crypto/ec/ec2_oct.c`

- **Purpose**
  - GF(2^m) point encoding/decoding: compressed/uncompressed/hybrid SEC1/X9.62 octet conversions and compressed-coordinate decompression.

- **Important symbols/config**
  - `ossl_ec_GF2m_simple_set_compressed_coordinates` (solves quadratic in binary field to recover `y`).
  - `ossl_ec_GF2m_simple_point2oct` / `ossl_ec_GF2m_simple_oct2point`.
  - Compile guard: `#ifndef OPENSSL_NO_EC2M`.
  - Non-FIPS behavior uses temporary `BN_CTX` allocation and nuanced BN error translation (e.g., `BN_R_NO_SOLUTION` -> `EC_R_INVALID_COMPRESSED_POINT`).

- **Dependencies**
  - Binary-field BN helpers (`BN_GF2m_*`), EC method hooks (`group->meth->field_div`), affine coordinate getters/setters.
  - Error stack handling via `ERR_*`.

- **Integration role**
  - Serialization boundary for binary-field EC points, used by key/ASN.1/interop paths.

- **Risks**
  - Hybrid encoding acceptance is legacy-compatible but expands parsing surface.
  - Strict length/form checks are security-sensitive; regressions can create malleability or parsing bugs.
  - Behavior differs slightly across FIPS/non-FIPS branches due to context/error-handling paths.

- **Study notes**
  - Validate encode/decode round-trip across all point forms and infinity.
  - Focus on compressed decode branch and hybrid parity checks.

---

## `sources/security/openssl/crypto/ec/ec2_smpl.c`

- **Purpose**
  - “Simple” GF(2^m) EC method implementation: group/point lifecycle, affine arithmetic, curve checks, field wrappers, scalar multiplication strategy, and ladder hooks.

- **Important symbols/config**
  - Method factory: `EC_GF2m_simple_method()` with full function table.
  - Group operations: init/copy/set/get curve, discriminant check (`b != 0 mod p`).
  - Point ops: set/get affine, add/dbl/invert/on-curve/cmp, make affine.
  - Field wrappers: `ossl_ec_GF2m_simple_field_mul/sqr/div`, private `ec_GF2m_simple_field_inv`.
  - Scalar multiplication routing:
    - Ladder-based for limited cases (fixed-point, single variable-point, and double-point form).
    - Falls back to `ossl_ec_wNAF_mul` for broader multi-point cases.

- **Dependencies**
  - `crypto/bn.h` and `BN_GF2m_*` arithmetic.
  - Generic EC helpers (`ossl_ec_scalar_mul_ladder`, `ossl_ec_wNAF_mul`, ECDH/ECDSA helpers in method table).

- **Integration role**
  - Provides the EC_METHOD backend for characteristic-two curves when EC2M is enabled; `ec2_oct.c` complements it for point encoding/decoding.

- **Risks**
  - Predominantly affine/simple formulas: slower and potentially more leakage-prone if misused in secret-dependent contexts.
  - Many operations rely on correct `Z_is_one`/affine assumptions; misuse can trigger `SHOULD_NOT_HAVE_BEEN_CALLED` paths.
  - Binary-field curves are niche/deprecated in many deployments, so regression coverage may be weaker than prime-field paths.

- **Study notes**
  - Read alongside `ec2_oct.c`: method table sets point2oct/oct2point slots to `0`, so understand where wrappers dispatch those functions.
  - For security review, concentrate on scalar-mul path selection and ladder pre/step/post blinding logic.

