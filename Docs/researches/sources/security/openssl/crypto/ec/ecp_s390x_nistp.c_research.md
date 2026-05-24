# Research: sources/security/openssl/crypto/ec/ecp_s390x_nistp.c

Source group: `group-026860-759d438bf2c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/ec/ecp_nistp521.c`
- **Purpose:** Specialized `EC_METHOD` for NIST P-521 with 64-bit limb arithmetic, custom field/group ops, and scalar multiplication with precomputation.
- **Important symbols/config:**
  - Field representation: `felem[9]` with 58-bit spacing (last limb 57-bit), `largefelem` for widened intermediates.
  - Curve constants: `nistp521_curve_params`, `kPrime`, static generator table `gmul[16][3]`.
  - Core ops: `felem_*` (reduce, mul, square, inv, contract), `point_double`, `point_add`, `batch_mul`.
  - Method wiring: `EC_GFp_nistp521_method()`, precomp APIs `ossl_ec_GFp_nistp521_precompute_mult`, `...have_precompute_mult`.
  - Optional ASM dispatch: `ECP_NISTP521_ASM`, runtime selection in `felem_select()` (notably PPC path).
- **Dependencies:** `ec_local.h`, BN APIs, internal refcount/macros, optional PPC capability flags, shared scalar recoding (`ossl_ec_GFp_nistp_recode_scalar_bits` from util file).
- **Integration role:** High-performance backend for P-521 ECDH/ECDSA scalar multiplication while still plugging into generic EC key/sign/verify flow via `EC_METHOD`.
- **Risks/edge cases:**
  - Endianness/unaligned access assumptions in `bin66_to_felem`/`felem_to_bin66` (explicitly little-endian dependent).
  - Non-constant-time branch when points are equal in `point_add` (documented as practically negligible special case).
  - Complex manual bounds arithmetic is fragile to maintenance regressions.
  - Requires compiler support for `uint128_t`.
- **Study notes:** This file is the reference for how OpenSSL’s NIST fast-paths blend constant-time table selection, signed-digit recoding, mixed Jacobian/affine formulas, and optional per-arch assembly hooks.

### `sources/security/openssl/crypto/ec/ecp_nistputil.c`
- **Purpose:** Shared utility layer for NIST P-224/P-256/P-521 specialized implementations.
- **Important symbols/config:**
  - `ossl_ec_GFp_nistp_points_make_affine_internal`: batch inversion trick to convert many projective points to affine with one inversion.
  - `ossl_ec_GFp_nistp_recode_scalar_bits`: fixed-window modified Booth recoding (`5+1` bits -> signed digit/sign).
- **Dependencies:** Callback-based field operations supplied by each curve-specific file (`felem_mul`, `felem_inv`, etc.), `ec_local.h`.
- **Integration role:** Avoids duplicated affine-conversion and scalar recoding logic across specialized NIST curve backends.
- **Risks/edge cases:** Behavior for points-at-infinity is supported but noted as atypical; constant-time behavior depends on caller patterns and callback implementations.
- **Study notes:** This file is the conceptual bridge between math strategy (Booth/fixed windows, batch inversion) and curve-specific field representations.

### `sources/security/openssl/crypto/ec/ecp_nistz256.c`
- **Purpose:** Optimized P-256 backend (`nistz256`) with heavy assembly integration and specialized scalar multiplication paths.
- **Important symbols/config:**
  - Types: `P256_POINT`, `P256_POINT_AFFINE`, precomp container `NISTZ256_PRE_COMP`.
  - ASM contracts: modular add/sub/mul/sqr, Montgomery conversions, constant-time gather/scatter (`w5`, `w7`).
  - Scalar recoding: `_booth_recode_w5`, `_booth_recode_w7`.
  - Multiplication engines: `ecp_nistz256_points_mul`, `ecp_nistz256_windowed_mul`, generator precompute.
  - Optional fast order inversion: `ecp_nistz256_inv_mod_ord` on selected 64-bit architectures.
  - Method factory: `EC_GFp_nistz256_method()`.
- **Dependencies:** `crypto/bn.h`, `ec_local.h`, assembly modules, static precomputed table `ecp_nistz256_precomputed`.
- **Integration role:** Primary high-performance P-256 path used by EC operations when this method is selected.
- **Risks/edge cases:**
  - Some uncommon scalar inputs (negative/oversized) trigger non-constant-time normalization paths.
  - Equality/doubling branch in addition is explicitly non-constant-time but considered non-impacting for normal scalar-mul workflows.
  - Strong coupling to assembly ABI and limb layout.
- **Study notes:** Compare this file with `ecp_nistp521.c` to see OpenSSL’s two performance styles: custom C big-limb math vs asm-centric Montgomery pipeline.

### `sources/security/openssl/crypto/ec/ecp_oct.c`
- **Purpose:** Generic point octet encoding/decoding and compressed-point recovery for prime-field curves.
- **Important symbols/config:**
  - `ossl_ec_GFp_simple_set_compressed_coordinates`: reconstruct `y` from `x` via `y^2 = x^3 + ax + b` and `BN_mod_sqrt`.
  - `ossl_ec_GFp_simple_point2oct` / `ossl_ec_GFp_simple_oct2point`: SEC1-like compressed/uncompressed/hybrid handling.
- **Dependencies:** BN arithmetic, curve method hooks (`field_mul/sqr/decode`), `ec_local.h`, error stack helpers.
- **Integration role:** Serialization/deserialization boundary for EC public points across protocols and key formats.
- **Risks/edge cases:** Strict encoding checks are critical; hybrid form support remains for compatibility; compressed decompression depends on square-root correctness and parity bit validation.
- **Study notes:** Good place to understand OpenSSL’s representation-aware code paths (`field_decode` present vs absent).

### `sources/security/openssl/crypto/ec/ecp_ppc.c`
- **Purpose:** PPC-specific Montgomery conversion helpers for P-256.
- **Important symbols/config:** `ecp_nistz256_to_mont`, `ecp_nistz256_from_mont`, hardcoded `RR` and `one` constants.
- **Dependencies:** `ecp_nistz256_mul_mont` assembly routine, PPC arch headers.
- **Integration role:** Thin adapter to keep nistz256 Montgomery domain operations consistent on PPC.
- **Risks/edge cases:** Small file but constant correctness is architecture-critical; wrong constants break all field arithmetic.
- **Study notes:** This is a glue layer, not a full backend.

### `sources/security/openssl/crypto/ec/ecp_s390x_nistp.c`
- **Purpose:** s390x hardware-accelerated EC methods for NIST P-256/P-384/P-521 (scalar multiply + ECDSA sign/verify) using PCC/KDSA instructions.
- **Important symbols/config:**
  - Parameter block sizing/offset macros (`S390X_OFF_*`, `S390X_SIZE_*`, `S390X_PAD`).
  - Core helpers: `ec_GFp_s390x_nistp_mul`, `ecdsa_s390x_nistp_sign_sig`, `ecdsa_s390x_nistp_verify_sig`.
  - Method generation macro: `EC_GFP_S390X_NISTP_METHOD(bits)`.
- **Dependencies:** `arch/s390x_arch.h` intrinsics/wrappers (`s390x_pcc`, `s390x_kdsa`), generic EC fallback (`ossl_ec_wNAF_mul`, `EC_GFp_mont_method`), RNG/BN.
- **Integration role:** Runtime capability-gated replacement method for supported hardware; otherwise transparently falls back.
- **Risks/edge cases:**
  - Strict parameter block layout must match CPU instruction ABI exactly.
  - Different nonce handling in FIPS/non-FIPS branches requires careful audit.
  - Fallback conditions can affect performance and side-channel posture if capabilities are absent.
- **Study notes:** This file is a hardware offload shim; most math is delegated to CPU instructions rather than software formulas.

### `sources/security/openssl/crypto/ec/ecp_sm2p256.c`
- **Purpose:** Specialized SM2 P-256 implementation with custom field arithmetic and scalar multiplication, plus optional static generator precomputation.
- **Important symbols/config:**
  - Arithmetic primitives `ecp_sm2p256_*` (asm-backed).
  - Point ops: `ecp_sm2p256_point_double`, `..._add`, `..._add_affine`.
  - Scalar-mul paths: generator precomp (`ecp_sm2p256_precomputed`) and generic windowed multiplication.
  - Method factory: `EC_GFp_sm2p256_method()`.
- **Dependencies:** BN internals (`bn_copy_words`, `bn_set_words`), constant-time helpers, optional precomp table gated by `OPENSSL_NO_SM2_PRECOMP`.
- **Integration role:** Fast method for SM2 curve operations in EC framework.
- **Risks/edge cases:**
  - Inversion macro `BN_MOD_INV` is branch-heavy and not obviously constant-time for secret inputs.
  - Several branches on point/scalar structure may leak patterns if used in sensitive contexts without higher-level mitigations.
- **Study notes:** Architecture resembles nistz256, but with SM2-specific parameters and different precomputation/window choices.

### `sources/security/openssl/crypto/ec/ecp_smpl.c`
- **Purpose:** Generic prime-field EC backend (`EC_GFp_simple_method`) and foundational Jacobian/group operations used broadly and as fallback.
- **Important symbols/config:**
  - Group/point lifecycle: `...group_init/finish`, `...point_init/finish`.
  - Core ops: add/double/invert/on-curve/compare/affine conversion/make-affine.
  - Field ops: generic `BN_mod_mul/sqr`, blinded inverse `ossl_ec_GFp_simple_field_inv`.
  - Ladder/blinding hooks: `...blind_coordinates`, `...ladder_pre/step/post`.
- **Dependencies:** BN library, method hooks (`field_encode/decode`, custom field ops), generic EC key/sign/verify helpers.
- **Integration role:** Baseline correctness implementation and compatibility layer for methods without specialized arithmetic.
- **Risks/edge cases:**
  - Performance is lower than specialized paths.
  - Security relies on correct use of blinding/ladder paths by callers.
  - Representation transitions (Montgomery decode/encode) are subtle and error-prone if method hooks are inconsistent.
- **Study notes:** This is the best file for understanding OpenSSL’s canonical EC abstractions and control flow.

### `sources/security/openssl/crypto/ec/ecx_backend.c`
- **Purpose:** Shared backend helpers for ECX key types (X25519/X448/Ed25519/Ed448) usable by legacy and provider codepaths.
- **Important symbols/config:**
  - Public derivation: `ossl_ecx_public_from_private`.
  - Parameter import: `ossl_ecx_key_fromdata`.
  - Duplication: `ossl_ecx_key_dup`.
  - Non-FIPS helpers for ASN.1/PKCS#8: `ossl_ecx_key_op`, `ossl_ecx_key_from_pkcs8`.
- **Dependencies:** `crypto/ecx.h`, `ecx_backend.h`, OSSL_PARAM APIs, ASN.1/X509 (non-FIPS), RNG.
- **Integration role:** Centralizes key material handling and encoding checks across multiple API frontends.
- **Risks/edge cases:** Strict key-length validation is essential; mixed public/private import modes can fail if caller passes inconsistent params.
- **Study notes:** This is key-management plumbing, separate from curve arithmetic.

### `sources/security/openssl/crypto/ec/ecx_backend.h`
- **Purpose:** Macro utilities mapping EVP key IDs to ECX key lengths/types.
- **Important symbols/config:** `KEYLENID`, `KEYNID2TYPE`, `IS25519`, `ISX448`, `KEYLEN`.
- **Dependencies:** EVP key ID constants and ECX type constants.
- **Integration role:** Compile-time normalization shared by backend code.
- **Risks/edge cases:** Macro misuse with unexpected IDs can propagate wrong sizing/type assumptions.
- **Study notes:** Small but central to avoiding duplicated ID/type mapping logic.

### `sources/security/openssl/crypto/ec/ecx_key.c`
- **Purpose:** ECX key object lifecycle, refcounting, secure private key allocation/free, and X25519/X448 shared-secret computation.
- **Important symbols/config:**
  - Constructors/refcount: `ossl_ecx_key_new`, `ossl_ecx_key_free`, `ossl_ecx_key_up_ref`.
  - Private storage: `ossl_ecx_key_allocate_privkey` (`OPENSSL_secure_zalloc`).
  - Derivation: `ossl_ecx_compute_key` with optional s390x hardware acceleration.
- **Dependencies:** `crypto/ecx.h`, provider error codes, optional s390x arch hooks, X25519/X448 core primitives.
- **Integration role:** Runtime key container and derivation primitive used by higher-level provider/legacy ECX operations.
- **Risks/edge cases:** Caller must provide compatible key types/lengths; missing private key or short output buffer is explicitly rejected.
- **Study notes:** Clean separation between key object management and parsing/import logic (in `ecx_backend.c`).

