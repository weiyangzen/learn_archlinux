# Research: sources/security/openssl/crypto/ct/ct_sct_ctx.c

Source group: `group-026850-86e70886202e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/ct/build.info`
- **Purpose**: Registers CT module sources into `../../libcrypto`.
- **Important symbols/configuration**: `LIBS=../../libcrypto`; `SOURCE[../../libcrypto]=...` includes all CT implementation units.
- **Dependencies**: OpenSSL build system metadata; no runtime logic.
- **Integration role**: Build glue that ensures CT parsing/validation/log/policy/x509v3 code is linked into libcrypto.
- **Risks**: Missing file in this list silently drops CT functionality at link time.
- **Study notes**: Use as module boundary index; the listed `.c` files map directly to CT subsystem responsibilities.

## FILE: `sources/security/openssl/crypto/ct/ct_b64.c`
- **Purpose**: Base64 decoding helpers for CT objects; constructs `SCT` and `CTLOG` from base64 inputs.
- **Important symbols/configuration**:
  - `ct_base64_decode()` (`static`): alloc+decode wrapper around `EVP_DecodeBlock`.
  - `SCT_new_from_base64(...)`: populates version/log_id/extensions/signature/timestamp/entry_type.
  - `CTLOG_new_from_base64_ex(...)` / `_from_base64(...)`: decode DER public key and build `CTLOG`.
- **Dependencies**: `EVP_DecodeBlock`, `d2i_PUBKEY_ex`, CT setters (`SCT_set*`, `o2i_SCT_signature`), OpenSSL alloc/error APIs.
- **Integration role**: Ingress path for text-configured CT logs and externally encoded SCT fields.
- **Risks**:
  - Padding handling only checks trailing `=` count; malformed base64 edge cases rely on `EVP_DecodeBlock`.
  - Error code source mixes CT and X509 reason constants for decode failures.
  - Ownership-sensitive flow (`set0` transfers buffers) requires careful call ordering.
- **Study notes**: Track `set0` vs `set1` semantics; this file depends heavily on ownership transfer correctness.

## FILE: `sources/security/openssl/crypto/ct/ct_err.c`
- **Purpose**: Registers CT error reason strings.
- **Important symbols/configuration**:
  - `CT_str_reasons[]`: mapping of `CT_R_*` reason codes to human-readable strings.
  - `ossl_err_load_CT_strings()`: lazy-loads reason strings.
  - Compile guards: `OPENSSL_NO_CT`, `OPENSSL_NO_ERR`.
- **Dependencies**: OpenSSL ERR framework (`ERR_load_strings_const`, `ERR_reason_error_string`).
- **Integration role**: Human-readable diagnostics for all CT code paths.
- **Risks**: Generated file; manual edits are overwritten.
- **Study notes**: Use alongside `crypto/cterr.h` to map raised error codes to text.

## FILE: `sources/security/openssl/crypto/ct/ct_local.h`
- **Purpose**: Internal CT data structures, constants, byte-order macros, and private function declarations.
- **Important symbols/configuration**:
  - Limits: `MAX_SCT_SIZE`, `MAX_SCT_LIST_SIZE`.
  - Wire helpers: `n2s`, `s2n`, `l2n3`, `n2l8`, `l2n8`.
  - Core structs: `sct_st`, `sct_ctx_st`, `ct_policy_eval_ctx_st`.
  - Internal APIs: `SCT_CTX_*`, `SCT_*_complete`, `i2o/o2i_SCT_signature`, `ossl_v3_ct_scts`.
- **Dependencies**: `X509`, `EVP`, `X509V3`, `safestack`.
- **Integration role**: Shared internal contract across all CT `.c` files.
- **Risks**: Macro-based parsing/writing mutates pointers inline; easy to misuse in boundary checks.
- **Study notes**: Read first when tracing CT flows; it defines memory ownership and validation state model.

## FILE: `sources/security/openssl/crypto/ct/ct_log.c`
- **Purpose**: CT log object/store lifecycle, log ID derivation, and CONF-file loading.
- **Important symbols/configuration**:
  - Types: `ctlog_st`, `ctlog_store_st`, loader context.
  - `ct_v1_log_id_from_pkey()`: SHA-256 over DER `SubjectPublicKeyInfo`.
  - `CTLOG_STORE_load_file()`: loads `enabled_logs` and per-log sections (`description`, `key`).
  - `CTLOG_STORE_load_default_file()`: env override via `CTLOG_FILE_EVP`.
- **Dependencies**: CONF/NCONF parser, EVP digest fetch (`SHA2-256`), `CTLOG_new_from_base64_ex`.
- **Integration role**: Provides trust-anchor log metadata for SCT lookup and validation.
- **Risks**:
  - Any invalid log entry causes global config load failure (`invalid_log_entries > 0`).
  - `CTLOG_STORE_get0_log_by_id()` compares `memcmp(..., log_id_len)` without explicit length equality; callers must provide trusted lengths.
- **Study notes**: Log store is central to `SCT_validate`; understanding load-time constraints explains runtime “unknown log” results.

## FILE: `sources/security/openssl/crypto/ct/ct_oct.c`
- **Purpose**: SCT and SCT list wire encoding/decoding (TLS-style and ASN.1 OCTET wrapper forms).
- **Important symbols/configuration**:
  - `o2i_SCT_signature` / `i2o_SCT_signature`.
  - `o2i_SCT` / `i2o_SCT`.
  - `o2i_SCT_LIST` / `i2o_SCT_LIST`.
  - ASN.1 bridge: `d2i_SCT_LIST` / `i2d_SCT_LIST`.
  - Enforces `MAX_SCT_SIZE`, `MAX_SCT_LIST_SIZE`.
- **Dependencies**: ASN.1 OCTET APIs, CT internals/macros, memory utilities.
- **Integration role**: Core serializer/parser used by X509v3/OCSP extension handling and SCT ingestion.
- **Risks**:
  - Length arithmetic is careful but complex; regression risk around signed/unsigned conversion and overflow checks.
  - Unknown SCT versions are accepted as opaque cached bytes (intentional forward-compat path).
- **Study notes**: Follow pointer advancement (`*in`, `*pp`) closely; that drives parser correctness.

## FILE: `sources/security/openssl/crypto/ct/ct_policy.c`
- **Purpose**: Policy evaluation context lifecycle and setters/getters.
- **Important symbols/configuration**:
  - `SCT_CLOCK_DRIFT_TOLERANCE = 300` seconds.
  - `CT_POLICY_EVAL_CTX_new_ex()`: default eval time = now + tolerance.
  - `set1_cert`, `set1_issuer`, shared `CTLOG_STORE` setter, time setter/getters.
- **Dependencies**: `internal/time.h`, X509 refcount ops.
- **Integration role**: Supplies common inputs to `SCT_validate` / `SCT_LIST_validate`.
- **Risks**:
  - `set1_cert`/`set1_issuer` up-ref but do not free previously set pointers before overwrite (caller misuse can leak).
  - Shared `CTLOG_STORE` is non-owning; lifetime must outlive ctx usage.
- **Study notes**: Default future tolerance explains why slight clock skew does not immediately invalidate SCTs.

## FILE: `sources/security/openssl/crypto/ct/ct_prn.c`
- **Purpose**: Human-readable formatting for SCTs and SCT lists.
- **Important symbols/configuration**:
  - `SCT_validation_status_string()`.
  - `SCT_print()` and `SCT_LIST_print()`.
  - `timestamp_print()` renders milliseconds with fractional generalized time.
- **Dependencies**: BIO formatting, ASN.1 generalized time, CT log lookup for names.
- **Integration role**: Debug/diagnostic output layer, including log-name resolution from `CTLOG_STORE`.
- **Risks**: Unknown/non-v1 SCTs print raw hex only; interpretation is limited.
- **Study notes**: Useful for manual troubleshooting when validation fails (status + log ID + signature algorithm visibility).

## FILE: `sources/security/openssl/crypto/ct/ct_sct.c`
- **Purpose**: SCT object lifecycle, field setters/getters, completeness checks, and per-SCT/list validation orchestration.
- **Important symbols/configuration**:
  - Lifecycle: `SCT_new`, `SCT_free`, `SCT_LIST_free`.
  - Setters enforce invariants: version, entry type, log ID length for v1, signature NID mapping.
  - `SCT_validate()` and `SCT_LIST_validate()`.
- **Dependencies**: CT context APIs, CTLOG store lookup, X509 pubkey wrapping, signature verify path via `SCT_CTX_verify`.
- **Integration role**: Main control flow for deciding SCT status (`VALID`, `INVALID`, `UNKNOWN_LOG`, etc.).
- **Risks**:
  - Validation loop aborts early on internal error (`<0`) and otherwise aggregates boolean validity.
  - Heavy cert preprocessing repeated per SCT (explicit TODO in comments).
- **Study notes**: Status transitions are explicit and critical for callers implementing soft-fail vs hard-fail policy.

## FILE: `sources/security/openssl/crypto/ct/ct_sct_ctx.c`
- **Purpose**: Build verification context material (cert/precert DER, issuer hash, log key hash, verify-time inputs).
- **Important symbols/configuration**:
  - `SCT_CTX_set1_cert()`: strips poison/SCT extensions and prepares proper TBS/precert encoding.
  - `ct_x509_cert_fixup()`: issuer/AKID consistency handling for precert flow.
  - `ct_public_key_hash()`: SHA-256 hash of DER `X509_PUBKEY`.
  - `SCT_CTX_set1_pubkey`, `SCT_CTX_set1_issuer_pubkey`, `SCT_CTX_set_time`.
- **Dependencies**: X509 extension APIs, DER encode APIs, EVP digest fetch.
- **Integration role**: Prepares exact bytes/hash inputs that `ct_vfy.c` signs/verifies against RFC6962 format.
- **Risks**:
  - Precert/cert extension rules are strict; malformed duplicate extensions fail hard.
  - Correctness depends on subtle certificate transformation before hashing/signature verification.
- **Study notes**: This is the highest-complexity preprocessing stage; study with RFC6962 precert model in parallel.

## FILE: `sources/security/openssl/crypto/ct/ct_vfy.c`
- **Purpose**: Cryptographic verification of SCT signatures against reconstructed signed input.
- **Important symbols/configuration**:
  - `sct_ctx_update()`: emits RFC6962 “digitally-signed” structure into digest context.
  - `SCT_CTX_verify()`: structural checks, log ID match, future timestamp check, `EVP_DigestVerify*` with `SHA2-256`.
- **Dependencies**: EVP signing/verification APIs, `ct_local.h` byte-order macros, prepared `SCT_CTX`.
- **Integration role**: Final truth function for SCT validity.
- **Risks**:
  - Strict dependency on precomputed context fields (`certder`, `preder`, `ihash`, `pkeyhash`); partial setup yields `CT_R_SCT_NOT_SET`.
  - Uses fixed digest algorithm string `"SHA2-256"` per RFC6962 v1 expectations.
- **Study notes**: Pair this with `SCT_CTX_set1_cert` and `SCT_set_source/entry_type` to understand full verification pipeline.

## FILE: `sources/security/openssl/crypto/ct/ct_x509v3.c`
- **Purpose**: X509v3/OCSP extension method table for CT extensions and SCT-list decode/print hooks.
- **Important symbols/configuration**:
  - `ossl_v3_ct_scts[3]` for:
    - `NID_ct_precert_scts` (certificate SCT list),
    - `NID_ct_precert_poison` (precert poison),
    - `NID_ct_cert_scts` (OCSP SCT list).
  - Source tagging helpers: `set_sct_list_source`, `x509_ext_d2i_SCT_LIST`, `ocsp_ext_d2i_SCT_LIST`.
- **Dependencies**: X509V3 extension framework, SCT list encode/decode functions.
- **Integration role**: Bridges raw cert/OCSP extension bytes to typed SCT stacks with provenance (`SCT_SOURCE_*`).
- **Risks**: If source tagging fails, decoding result is discarded; callers get NULL and must handle parse failure.
- **Study notes**: Source tagging drives default `entry_type` assignment later via `SCT_set_source`, affecting verification behavior.

