# Research: sources/security/openssl/providers/implementations/signature/sm2_sig.inc.in

Source group: `group-027058-da8b8b84f0f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/providers/implementations/signature/sm2_sig.c`

**Purpose**
Implements the OpenSSL provider-side SM2 signature algorithm (raw sign/verify plus digest-sign/digest-verify), including SM2-specific `Z` prehash handling and provider dispatch registration.

**Important symbols/configuration**
- `PROV_SM2_CTX`: per-operation state (`EC_KEY`, digest objects, SM2 ID, AlgorithmIdentifier buffer, provider libctx/propq).
- `flag_compute_z_digest`: ensures SM2 `Z` is injected exactly once per digest operation.
- `sm2sig_newctx()`: defaults digest to SM3 (`mdname=SM3`, `mdsize=SM3_DIGEST_LENGTH`).
- `sm2sig_signature_init()`: binds/uprefs key and applies context params.
- `sm2sig_sign()` / `sm2sig_verify()`: call `ossl_sm2_internal_sign/verify`; enforce digest length match when `mdsize != 0`.
- `sm2sig_digest_signverify_init/update/final`: EVP digest pipeline + one-time `Z` computation.
- `sm2sig_set_ctx_params()`: handles digest/digest-size, `OSSL_PKEY_PARAM_DIST_ID`, and TLS1.3 SM2 ID override (`"TLSv1.3+GM+Cipher+Suite"` per RFC8998 usage note).
- `ossl_sm2_signature_functions[]`: exports all provider signature entry points.

**Dependencies**
- Crypto core: `EVP_MD*`, `EVP_MD_CTX*`, `OSSL_PARAM`, provider dispatch APIs.
- EC/SM2 internals: `EC_KEY`, `ECDSA_size()`, `ossl_sm2_compute_z_digest()`, `ossl_sm2_internal_sign/verify()`.
- DER helper: `ossl_DER_w_algorithmIdentifier_SM2_with_MD()` via `WPACKET`.
- Generated param-decoder structures from included `sm2_sig.inc`.

**Integration role**
This is the concrete SM2 signature backend wired into OpenSSL 3 provider framework; keymgmt hands in `EC_KEY*`, higher EVP/provider layers call through `OSSL_DISPATCH`.

**Risks / edge cases**
- Digest flexibility is intentionally narrow: size checks and `EVP_MD_is_a` logic effectively constrain behavior to SM3-compatible naming.
- `distid`/TLS version updates are rejected after `Z` has been computed (`flag_compute_z_digest` guard); late parameter setting can fail operations.
- AlgorithmIdentifier DER build failures are ignored (operation still succeeds), which can affect callers expecting populated `OSSL_SIGNATURE_PARAM_ALGORITHM_ID`.
- Uses deprecated low-level ECDSA sizing API internally (`ECDSA_size()`), acceptable here but a maintenance hotspot.

**Study notes**
- Lifecycle to trace: `newctx -> *_init -> (set params) -> update/final -> freectx/dupctx`.
- SM2-specific behavior is mostly in `sm2sig_compute_z_digest()` and `set_ctx_params` ID handling.
- Duplication path (`sm2sig_dupctx`) is careful about refcounts and deep copies (`id`, `propq`, `mdctx` state).

---

## `sources/security/openssl/providers/implementations/signature/sm2_sig.inc.in`

**Purpose**
Template that generates typed OSSL_PARAM decoders for SM2 signature ctx get/set parameters.

**Important symbols/configuration**
- Uses `OpenSSL::paramnames::produce_param_decoder`.
- Generates:
  - `sm2sig_get_ctx_params` decoder for:
    - `OSSL_SIGNATURE_PARAM_ALGORITHM_ID` (`algid`, octet string)
    - `OSSL_SIGNATURE_PARAM_DIGEST_SIZE` (`size`, size_t)
    - `OSSL_SIGNATURE_PARAM_DIGEST` (`digest`, utf8 string)
  - `sm2sig_set_ctx_params` decoder for:
    - `OSSL_SIGNATURE_PARAM_DIGEST_SIZE`
    - `OSSL_SIGNATURE_PARAM_DIGEST`
    - `OSSL_PKEY_PARAM_DIST_ID`
    - `OSSL_SIGNATURE_PARAM_TLS_VERSION`

**Dependencies**
- Perl-based OpenSSL codegen (`.inc.in` preprocessing) and `OpenSSL::paramnames`.

**Integration role**
Produces `sm2_sig.inc`, which `sm2_sig.c` includes to get strongly-typed decode helpers and static param descriptor lists (`*_list`).

**Risks / edge cases**
- Parameter ABI is effectively defined here; renaming/removing entries can silently break provider-API compatibility.
- Generator/template mismatch with C usage would surface as compile/runtime parameter decode issues.

**Study notes**
- Treat this as schema for SM2 provider params; C logic in `sm2_sig.c` is the policy layer on top of this decoded schema.

