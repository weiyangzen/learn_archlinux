# Research: sources/security/openssl/providers/implementations/asymciphers/rsa_enc.inc.in

Source group: `group-027041-5c015ee8ee6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/providers/implementations/asymciphers/build.info`
- **Purpose**: Build wiring for asymmetric cipher provider objects; separates algorithm targets so RSA/SM2 can be routed to different providers/libs.
- **Important symbols/config**:
  - `$RSA_GOAL=../../libdefault.a ../../libfips.a`
  - `$SM2_GOAL=../../libdefault.a`
  - `SOURCE[$RSA_GOAL]=rsa_enc.c`
  - `IF[{- !$disabled{"sm2"} -}] ... SOURCE[$SM2_GOAL]=sm2_enc.c`
- **Dependencies**: OpenSSL build system `build.info` conditionals and goal variables.
- **Integration role**: Ensures RSA code is compiled into both default and FIPS libraries; SM2 only into default and only when SM2 is enabled.
- **Risks**: Provider split is configuration-sensitive; disabling `sm2` or FIPS/default build variants changes algorithm availability.
- **Study notes**: This file expresses policy (which provider gets which algorithm) more than crypto logic.

### FILE: `sources/security/openssl/providers/implementations/asymciphers/rsa_enc.c`
- **Purpose**: Provider-side RSA asymmetric cipher implementation (encrypt/decrypt) with padding, OAEP/MGF1, TLS PKCS#1 mode, and FIPS indicator handling.
- **Important symbols/config**:
  - Context: `PROV_RSA_CTX` (`rsa`, `pad_mode`, `oaep_md`, `mgf1_md`, `oaep_label`, TLS versions, `implicit_rejection`, FIPS indicator state).
  - Dispatch table: `ossl_rsa_asym_cipher_functions`.
  - Core ops: `rsa_newctx`, `rsa_encrypt_init`, `rsa_decrypt_init`, `rsa_encrypt`, `rsa_decrypt`, ctx param getters/setters.
  - Padding map: `padding_item[]` supports PKCS#1 v1.5, none, OAEP (including `"oeap"` alias).
- **Dependencies**:
  - Low-level RSA APIs (`RSA_public_encrypt`, `RSA_private_decrypt`, `RSA_size`).
  - EVP digest fetch/refcount (`EVP_MD_fetch`, `EVP_MD_up_ref`).
  - Provider/FIPS internals (`ossl_prov_is_running`, `ossl_fips_ind_*`, security checks).
  - Generated param decoder definitions from included `rsa_enc.inc`.
- **Integration role**: Registered through OSSL dispatch for provider KEYMGMT-provided RSA keys; parameterized through OSSL params for digest/padding/TLS behavior; participates in FIPS policy enforcement.
- **Risks**:
  - Legacy low-level RSA API use (internal-only, but maintenance-sensitive).
  - OAEP default digest fallback to SHA-1 if unset.
  - PKCS#1 v1.5 behavior and `implicit_rejection` toggle are security-sensitive.
  - Error-path correctness depends on constant-time handling (`constant_time_select_*`) and pad-mode gating.
- **Study notes**:
  - `rsa_init` sets defaults and runs key/policy checks before operation.
  - OAEP path uses explicit pad/unpad with `RSA_NO_PADDING` raw RSA operation.
  - TLS-specific decrypt path enforces `SSL_MAX_MASTER_KEY_LENGTH` semantics and client version checks.

### FILE: `sources/security/openssl/providers/implementations/asymciphers/rsa_enc.inc.in`
- **Purpose**: Template that generates typed OSSL_PARAM decoder helpers/lists used by `rsa_enc.c`.
- **Important symbols/config**:
  - Generates `rsa_get_ctx_params` decoder for OAEP digest, pad mode (string/int), MGF1 digest, OAEP label, TLS versions, implicit rejection, FIPS approved indicator.
  - Generates `rsa_set_ctx_params` decoder with count for settable params plus FIPS key/padding controls.
- **Dependencies**: Perl helpers from `OpenSSL::paramnames` (`produce_param_decoder`, `produce_param_decoder_with_count`).
- **Integration role**: Centralizes parameter schema so runtime get/set logic in `rsa_enc.c` can decode safely and consistently.
- **Risks**: Schema drift between template and C handler logic can break param handling subtly.
- **Study notes**: The dual pad-mode entries (`utf8_string` and `int`) preserve compatibility with legacy numeric pad mode inputs.

### FILE: `sources/security/openssl/providers/implementations/asymciphers/sm2_enc.c`
- **Purpose**: Provider-side SM2 asymmetric encryption/decryption implementation with selectable digest.
- **Important symbols/config**:
  - Context: `PROV_SM2_CTX` (`EC_KEY *key`, `PROV_DIGEST md`, `libctx`).
  - Core ops: `sm2_newctx`, `sm2_init`, `sm2_asym_encrypt`, `sm2_asym_decrypt`, `sm2_get_md`.
  - Dispatch table: `ossl_sm2_asym_cipher_functions`.
- **Dependencies**:
  - SM2 crypto internals (`ossl_sm2_encrypt`, `ossl_sm2_decrypt`, size helpers).
  - Provider digest utilities (`ossl_prov_digest_*`).
  - Generated param decoder definitions from `sm2_enc.inc`.
- **Integration role**: Registers SM2 asym cipher implementation in provider framework; accepts key from KEYMGMT (EC key) and digest/property params.
- **Risks**:
  - Digest selection correctness depends on param loading; default fallback is SM3.
  - Output-size preflight and key validity are critical for caller safety.
  - No explicit FIPS gating logic here (availability is controlled upstream/build/provider composition).
- **Study notes**:
  - `out == NULL` paths implement OpenSSL two-pass size-query pattern.
  - `sm2_dupctx` carefully deep-copies digest state and key refcount.

### FILE: `sources/security/openssl/providers/implementations/asymciphers/sm2_enc.inc.in`
- **Purpose**: Template generating SM2 ctx param decoders.
- **Important symbols/config**:
  - `sm2_get_ctx_params`: `OSSL_ASYM_CIPHER_PARAM_DIGEST`.
  - `sm2_set_ctx_params`: `OSSL_ASYM_CIPHER_PARAM_DIGEST`, `OSSL_ASYM_CIPHER_PARAM_PROPERTIES`.
- **Dependencies**: Perl `OpenSSL::paramnames` `produce_param_decoder`.
- **Integration role**: Defines minimal parameter surface for SM2 digest configurability used by `sm2_enc.c`.
- **Risks**: Limited param surface means extensions require synchronized template/C updates.
- **Study notes**: Simpler than RSA template; no count-tracking or FIPS-specific params.

