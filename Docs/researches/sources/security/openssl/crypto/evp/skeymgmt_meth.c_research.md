# Research: sources/security/openssl/crypto/evp/skeymgmt_meth.c

Source group: `group-026873-eab17497b9bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/evp/pmeth_lib.c`

**Purpose**
- Core lifecycle and parameter/control bridge for `EVP_PKEY_CTX`.
- Handles provider-era operations (signature/derive/KEM/asym-cipher/keygen), plus legacy ctrl compatibility paths outside `FIPS_MODULE`.

**Important symbols/configuration**
- Context state routing: `evp_pkey_ctx_state()` → `UNKNOWN` / `PROVIDER` / `LEGACY`.
- Construction: `int_ctx_new()`, `EVP_PKEY_CTX_new_from_name()`, `EVP_PKEY_CTX_new_from_pkey()`.
- Cleanup/dup: `evp_pkey_ctx_free_old_ops()`, `EVP_PKEY_CTX_free()`, `EVP_PKEY_CTX_dup()` (not for gen ctx).
- Param APIs: `EVP_PKEY_CTX_set_params/get_params`, strict helpers `evp_pkey_ctx_{set,get}_params_strict`.
- Legacy-compat wrappers for digest/KDF/scrypt/HKDF/TLS PRF setters (`evp_pkey_ctx_set_md`, `_set1_octet_string`, `_set_uint64`).
- Ctrl bridge + caching: `EVP_PKEY_CTX_ctrl`, `EVP_PKEY_CTX_ctrl_str`, `evp_pkey_ctx_store_cached_data()`, `evp_pkey_ctx_use_cached_data()`.
- `#ifndef FIPS_MODULE` gates legacy APIs and cached ctrl-data helpers.

**Dependencies**
- EVP provider objects: `EVP_KEYMGMT`, `EVP_SIGNATURE`, `EVP_KEYEXCH`, `EVP_ASYM_CIPHER`, `EVP_KEM`.
- Param framework: `OSSL_PARAM`, `core_names.h` constants (`OSSL_KDF_PARAM_*`, `OSSL_SIGNATURE_PARAM_*`, etc).
- Internal conversion helpers: `evp_pkey_ctx_*_to_param`, legacy name/NID mapping helpers.

**Integration role**
- Main “control plane” for all high-level key operation setup.
- Normalizes old ctrl-style knobs into provider params, preserving compatibility during legacy→provider transition.
- Supplies provider identity/properties via `EVP_PKEY_CTX_get0_provider/get0_propq/get0_libctx`.

**Risks**
- Many fallback branches (`algctx == NULL`) can mask provider-vs-legacy behavior differences.
- Cached ctrl replay is narrow (notably `SET1_ID`): unsupported controls may still fail later during init/use.
- Duplication semantics differ by op type; keygen contexts explicitly unsupported for dup.
- Mis-set `operation` bits cause `-1/-2` style API failures that may be hard to diagnose without error stack.

**Study notes**
- Trace one end-to-end flow: `EVP_PKEY_CTX_new_from_pkey` → `*_init` in op-specific file → `set_params`/`ctrl` replay.
- Pay attention to return-code conventions (`1` success, `0` generic failure, `-2` unsupported command).
- For migration analysis, this file is a key map of remaining legacy seams.

---

## `sources/security/openssl/crypto/evp/s_lib.c`

**Purpose**
- High-level `EVP_SKEY` object API: import/export/generate/raw-key access/reference/lifetime/provider transfer.

**Important symbols/configuration**
- Allocation/fetch: `evp_skey_alloc()`, `evp_skey_alloc_fetch()` (fallback to `OSSL_SKEY_TYPE_GENERIC`).
- Construction ops: `EVP_SKEY_import`, `EVP_SKEY_import_SKEYMGMT`, `EVP_SKEY_generate`, `EVP_SKEY_import_raw_key`.
- Export/read: `EVP_SKEY_export`, `EVP_SKEY_get0_raw_key` via callback `get_secret_key`.
- Ref/lifecycle: `EVP_SKEY_up_ref`, `EVP_SKEY_free`.
- Metadata/introspection: key id, skeymgmt name, provider name, `EVP_SKEY_is_a`.
- Cross-provider conversion: `EVP_SKEY_to_provider` with export→import transfer callback.

**Dependencies**
- `EVP_SKEYMGMT` backend methods (`import/export/generate/free/get_key_id`).
- OSSL params (`OSSL_SKEY_PARAM_RAW_BYTES`, selection bits like `OSSL_SKEYMGMT_SELECT_SECRET_KEY`).
- Provider fetch helpers: generic fetch and provider-specific fetch in lower layer.

**Integration role**
- User-facing wrapper around provider-managed secret key material (`keydata`).
- Bridges high-level callers to pluggable `SKEYMGMT` implementations while preserving refcounted ownership.

**Risks**
- `EVP_SKEY_get0_raw_key` exposes raw bytes pointer semantics from provider export; caller must treat as borrowed/readonly.
- Provider transfer (`EVP_SKEY_to_provider`) depends on both sides supporting compatible export/import selections.
- Fallback to generic skeymgmt may hide algorithm-specific feature absence until later.

**Study notes**
- Compare this object model to `EVP_PKEY` for design parity/divergence.
- Inspect how selection masks are used by each provider implementation to understand portability of `to_provider`.

---

## `sources/security/openssl/crypto/evp/signature.c`

**Purpose**
- Provider method binding and runtime dispatch for `EVP_SIGNATURE` and `EVP_PKEY` signature operations.

**Important symbols/configuration**
- Method object creation/validation: `evp_signature_from_algorithm()`.
- Strict function-set validation:
  - required `newctx/freectx`,
  - required init(s),
  - paired get/gettable and set/settable param functions,
  - coherent update/final combinations.
- Fetch/ref APIs: `EVP_SIGNATURE_fetch`, `evp_signature_fetch_from_prov`, `EVP_SIGNATURE_free/up_ref`.
- Operation init core: `evp_pkey_signature_init()`:
  - resolves/fetches signature implementation,
  - ensures key export to compatible provider keymgmt,
  - checks key/signature compatibility (`query_key_types` + fallbacks),
  - builds provider `algctx`,
  - calls op-specific init (`sign_init`, `verify_init`, etc),
  - replays cached ctx ctrl data (non-FIPS).
- Runtime ops: `EVP_PKEY_sign/verify/verify_recover`, message init/update/final variants, and `EVP_PKEY_CTX_set_signature`.

**Dependencies**
- Generic fetch infrastructure (`evp_generic_fetch`, name-id registry, provider refs).
- `EVP_PKEY_CTX` op slots and key export helper `evp_pkey_export_to_provider`.
- Provider dispatch IDs `OSSL_FUNC_SIGNATURE_*`.

**Integration role**
- Central handshake between keymgmt and signature providers.
- Enforces provider contract quality early, so malformed provider implementations fail at fetch/init time instead of producing undefined runtime behavior.

**Risks**
- Compatibility negotiation is complex (two-pass fetch strategy); mismatched property queries/providers can surface as `OPERATION_NOT_SUPPORTED`.
- Reliance on provider-declared capabilities (`query_key_types`/fallback names) can fail if provider metadata is incomplete.
- Return-code split (`-1` misuse/internal, `-2` unsupported) must be handled carefully by callers.

**Study notes**
- This is the critical file for debugging “works with key X but not with provider Y” signature init failures.
- Follow `evp_pkey_signature_init()` control flow with error marks/pop to understand fallback boundaries.

---

## `sources/security/openssl/crypto/evp/skeymgmt_meth.c`

**Purpose**
- Method-layer implementation for `EVP_SKEYMGMT`: provider fetch, dispatch-table binding, mandatory function enforcement, wrappers for generate/import/export/free.

**Important symbols/configuration**
- Thin wrappers: `evp_skeymgmt_generate/import/export/freedata`.
- Method construction: `skeymgmt_from_algorithm()` maps `OSSL_FUNC_SKEYMGMT_*` dispatch entries.
- Mandatory provider callbacks: `free`, `import`, `export`; optional `generate`, `get_key_id`, settable-param query functions.
- Fetch/introspection APIs: `EVP_SKEYMGMT_fetch`, `evp_skeymgmt_fetch_from_prov`, `EVP_SKEYMGMT_is_a`, names iteration, get0 accessors.
- Refcounted lifecycle: `EVP_SKEYMGMT_up_ref/free`.

**Dependencies**
- Core provider dispatch and generic fetch framework (`OSSL_OP_SKEYMGMT`).
- Provider context access via `ossl_provider_ctx`.

**Integration role**
- Backend registry/adapter for all `EVP_SKEY` high-level operations in `s_lib.c`.
- Ensures only structurally valid provider secret-key managers are exposed upward.

**Risks**
- If providers omit any mandatory function, fetch fails hard (`EVP_R_INVALID_PROVIDER_FUNCTIONS`), affecting all dependent `EVP_SKEY` workflows.
- Optional `generate` may be absent even when import/export exist; callers must not assume generation support.

**Study notes**
- Use this file to understand what a custom provider must implement for secret-key support.
- Pair with `s_lib.c` to map API surface (`EVP_SKEY_*`) to underlying provider hooks.

