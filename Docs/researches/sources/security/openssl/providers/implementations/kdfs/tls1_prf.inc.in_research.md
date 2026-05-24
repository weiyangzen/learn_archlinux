# Research: sources/security/openssl/providers/implementations/kdfs/tls1_prf.inc.in

Source group: `group-027050-46ad6900f548`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/providers/implementations/kdfs/sskdf.c`
- **Purpose**: Implements provider-side Single Step KDF (SP800-56C one-step) and ANSI X9.63 KDF, sharing core context/state but differing in counter placement and allowed primitives.
- **Important symbols/configuration**:
  - `KDF_SSKDF`: core state (`digest`, optional `macctx`, `secret`, concatenated `info`, optional `salt`, `out_len`, `is_kmac`, FIPS indicator state).
  - `SSKDF_hash_kdm()`: hash-based loop with 32-bit counter; supports prepend/append counter via `append_ctr` (0 for SSKDF, 1 for X9.63).
  - `SSKDF_mac_kdm()`: MAC-based derivation (HMAC/KMAC), including KMAC custom string `"KDF"` and optional configurable output size.
  - `sskdf_set_ctx_params()` / `x963kdf_set_ctx_params()`: load digest/MAC and parse params; includes FIPS settable indicators.
  - `ossl_kdf_sskdf_functions` / `ossl_kdf_x963_kdf_functions`: provider dispatch entry points.
  - Compile guards: `OPENSSL_NO_SSKDF`, `OPENSSL_NO_X963KDF`, `FIPS_MODULE`.
- **Dependencies**:
  - EVP digest/MAC APIs (`EVP_MD_CTX_*`, `EVP_MAC_CTX_*`, `EVP_MAC_is_a`).
  - Provider helpers (`ossl_prov_digest_load`, `ossl_prov_macctx_load`, param helpers, FIPS indicator macros).
  - Generated decoder headers from `sskdf.inc` and `x963kdf.inc`.
- **Integration role**: This is the concrete KDF implementation backing `EVP_KDF` fetch names for SSKDF and X9.63 in provider dispatch tables; parameter decoding and policy checks are coupled to generated `.inc` code.
- **Risks**:
  - Mutable context behavior: missing salt triggers in-place zero-salt allocation inside `derive`, which mutates persistent state.
  - KMAC size constraints are strict (equal to output length or fixed approved sizes); misconfiguration hard-fails.
  - X9.63 path rejects MAC mode entirely; callers must set digest-only params.
  - FIPS behavior can be policy-dependent (`OSSL_FIPS_IND_ON_UNAPPROVED` can allow/deny based on config).
- **Study notes**:
  - Counter placement is the main algorithmic switch between SSKDF and X9.63.
  - `SSKDF_MAX_INFOS` plus concat helper means repeated `INFO` params are merged before derivation.
  - `sskdf_size()` returns `SIZE_MAX` for KMAC (variable-length behavior), digest size otherwise.

## `sources/security/openssl/providers/implementations/kdfs/sskdf.inc.in`
- **Purpose**: Template to generate parameter decoders/lists for SSKDF set/get context params.
- **Important symbols/configuration**:
  - `produce_param_decoder('sskdf_set_ctx_params', ...)` maps public params to internal fields (`secret`, repeated `info`, `propq`, `digest`, `mac`, `salt`, `size`, FIPS key-check indicator).
  - Accepts both `OSSL_KDF_PARAM_SECRET` and `OSSL_KDF_PARAM_KEY` aliases.
  - `sskdf_get_ctx_params` exposes `SIZE` and FIPS approved indicator.
- **Dependencies**:
  - Perl generator utility `OpenSSL::paramnames::produce_param_decoder`.
  - Consumed by `sskdf.c` via generated include.
- **Integration role**: Defines the ABI-facing parameter schema for provider KDF controls.
- **Risks**:
  - Schema drift risk: code expectations in `sskdf.c` must remain aligned with generated struct fields/order.
- **Study notes**:
  - `INFO` supports multiplicity (`SSKDF_MAX_INFOS`), enabling segmented fixed info assembly.

## `sources/security/openssl/providers/implementations/kdfs/tls1_prf.c`
- **Purpose**: Implements TLS PRF KDF for TLS 1.0/1.1 (`MD5+SHA1` split/XOR) and TLS 1.2 (`P_hash` with chosen digest).
- **Important symbols/configuration**:
  - `TLS1_PRF` context: `P_hash` MAC ctx, optional `P_sha1` ctx (legacy combined mode), `sec`, concatenated `seed`, FIPS indicator state.
  - `kdf_tls1_prf_set_ctx_params()`: digest selection logic; special-case `MD5-SHA1` to initialize dual HMAC contexts.
  - `tls1_prf_P_hash()`: iterative A(i) chain and output expansion.
  - `tls1_prf_alg()`: TLS version behavior split (dual-hash XOR vs single hash).
  - `TLSPRF_MAX_SEEDS`: repeated seed params concatenated safely using `safe_add_size_t`.
  - FIPS checks: EMS label restriction, digest allowlist (SHA-256/384/512), key-size check.
- **Dependencies**:
  - EVP MAC/HMAC APIs and provider helper loaders.
  - Generated decoders from `tls1_prf.inc`.
  - FIPS indicator/policy machinery.
- **Integration role**: Provider KDF endpoint for TLS PRF derivations used by EVP_KDF consumers and policy-controlled FIPS flows.
- **Risks**:
  - Seed concatenates across multiple `set_ctx_params` calls; callers can accidentally accumulate stale seed material.
  - Legacy `MD5-SHA1` path is intentionally supported; compliance depends on FIPS policy gating.
  - Output length is unbounded (`SIZE_MAX`), so caller-side allocation discipline matters.
- **Study notes**:
  - EMS enforcement check is label-based (`"master secret"` prefix in seed); this is a subtle compliance hook, not a generic PRF property.
  - XOF digests are explicitly rejected.

## `sources/security/openssl/providers/implementations/kdfs/tls1_prf.inc.in`
- **Purpose**: Template for generated TLS PRF parameter decoder metadata.
- **Important symbols/configuration**:
  - Set params include `properties`, `digest`, `secret`, repeated `seed`, and three FIPS indicators (`EMS`, `digest`, `key` checks).
  - Get params expose `SIZE` and FIPS approved indicator.
- **Dependencies**:
  - `produce_param_decoder` generator path.
- **Integration role**: Locks the public param contract used by `kdf_tls1_prf_set_ctx_params()` / `get_ctx_params()`.
- **Risks**:
  - Multi-seed support (`TLSPRF_MAX_SEEDS`) can be misused by callers expecting overwrite semantics.
- **Study notes**:
  - This file is schema-only; core behavior is entirely in `tls1_prf.c`.

## `sources/security/openssl/providers/implementations/kdfs/x942kdf.c`
- **Purpose**: Implements ANSI X9.42/RFC2631-style KDF with DER-encoded `OtherInfo` and hash-based counter loop for key wrapping use cases.
- **Important symbols/configuration**:
  - `KDF_X942` context: digest, secret, CEK algorithm OID/length, derived-key length, optional `acvpinfo` or decomposed party/supp fields, `use_keybits`, FIPS state.
  - `kek_algs[]`: supported CEK wrap algorithms mapped to DER OIDs and KEK sizes (AES wraps; DES3 only outside FIPS).
  - `find_alg_id()`: validates CEK algorithm by fetching cipher and matching aliases.
  - `x942_encode_otherinfo()`: DER encodes key info + optional party/supp fields; returns pointer to embedded counter bytes for in-place incrementing.
  - `x942kdf_hash_kdm()`: iterative hash derivation over `Z || OtherInfo` with counter patched into encoded buffer.
  - `x942kdf_set_ctx_params()`: loads digest, secret/info fields, CEK alg, keybits/public-info behavior.
- **Dependencies**:
  - EVP digest/cipher fetch APIs.
  - DER/WPACKET helpers (`ossl_DER_*`, `WPACKET_*`, precompiled OIDs).
  - Generated param decoder include `x942kdf.inc`.
  - Provider/FIPS utility helpers.
- **Integration role**: Provider KDF backend for X9.42 derivation; particularly ties cryptographic output profile to selected wrapping algorithm metadata.
- **Risks**:
  - Mutual exclusion rules are strict: `acvpinfo` cannot coexist with individual party/supp fields; `use_keybits` conflicts with explicit `suppPubInfo`.
  - CEK algorithm selection failure blocks derive; supported set is intentionally narrow.
  - DER counter-location assumptions (`04 04` header) are hard-coded sanity checks.
  - UKM length check keeps backward-compatible behavior (comment notes stricter normative expectation).
- **Study notes**:
  - `suppPubInfo` may either be explicit bytes or auto-encoded key length in bits; this switch is central to interoperability.
  - Counter is updated by mutating already-encoded DER bytes each round, avoiding re-encoding cost.

## `sources/security/openssl/providers/implementations/kdfs/x942kdf.inc.in`
- **Purpose**: Template for generated parameter decoders for X9.42 KDF (`sshkdf_*` naming retained historically).
- **Important symbols/configuration**:
  - Set params map includes aliases (`SECRET`/`KEY`, `UKM`/`PARTYUINFO`) plus ACVP blob, party fields, supp fields, `USE_KEYBITS`, `CEK_ALG`, and FIPS key-check indicator.
  - Get params expose output `SIZE` and FIPS approved indicator.
- **Dependencies**:
  - Perl param decoder generator.
- **Integration role**: Defines accepted provider params for `x942kdf_set_ctx_params()` and output metadata query.
- **Risks**:
  - Alias overlap can hide caller mistakes if both legacy and new names are passed inconsistently.
- **Study notes**:
  - The generated struct names use `sshkdf_*`, which is easy to misread when tracing X9.42 logic.

## `sources/security/openssl/providers/implementations/kdfs/x963kdf.inc.in`
- **Purpose**: Template for generated parameter decoding for X9.63 KDF interface implemented in `sskdf.c`.
- **Important symbols/configuration**:
  - Set params: `secret/key`, repeated `info`, `properties`, `digest`, plus FIPS digest/key check indicators.
  - Get params: `SIZE` and FIPS approved indicator.
- **Dependencies**:
  - `produce_param_decoder` generation pipeline.
- **Integration role**: Supplies the X9.63-specific parameter schema consumed by shared SSKDF/X9.63 code paths.
- **Risks**:
  - No MAC parameter is exposed here; callers expecting SSKDF MAC-style controls will fail on X9.63.
- **Study notes**:
  - Shares `SSKDF_MAX_INFOS` behavior, so fixed info composition rules mirror SSKDF even though derive path is digest-only.

