# Research: sources/security/openssl/crypto/encode_decode/encoder_local.h

Source group: `group-026867-b96bd10ac0af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/encode_decode/build.info`
- **Purpose:** Build manifest wiring encode/decode sources into `libcrypto`.
- **Important symbols/configuration:** Adds decoder (`decoder_meth/lib/pkey/err`) and encoder (`encoder_meth/lib/pkey/err`) units via `SOURCE[../../libcrypto]`.
- **Dependencies:** OpenSSL build system (`build.info` aggregation).
- **Integration role:** Declares this directory as the core provider-based encode/decode subsystem in libcrypto.
- **Risks:** Missing/incorrect entries would silently drop API/functionality at link time.
- **Study notes:** Useful as the authoritative file list for tracing module boundaries.

### `sources/security/openssl/crypto/encode_decode/decoder_err.c`
- **Purpose:** Registers human-readable decoder error reason strings.
- **Important symbols/configuration:** `OSSL_DECODER_str_reasons[]`, `ossl_err_load_OSSL_DECODER_strings()`, gated by `OPENSSL_NO_ERR`.
- **Dependencies:** `ERR_*` framework, `decodererr` reason codes.
- **Integration role:** Enables meaningful `ERR_LIB_OSSL_DECODER` diagnostics across decoder codepaths.
- **Risks:** Generated file; manual edits are overwritten.
- **Study notes:** Maps specific reason constants (e.g., `DECODER_NOT_FOUND`) to text shown to callers.

### `sources/security/openssl/crypto/encode_decode/decoder_lib.c`
- **Purpose:** Runtime decoder-chain execution and `OSSL_DECODER_CTX` manipulation.
- **Important symbols/configuration:**  
  - Entry points: `OSSL_DECODER_from_bio/fp/data`.  
  - Chain expansion: `OSSL_DECODER_CTX_add_extra()` with sliding windows + depth cap (`<=10`).  
  - Recursive engine: `decoder_process()` (type/structure filtering, BIO rewinds, callback recursion).  
  - Context mutators guarded by `ctx->frozen`.
- **Dependencies:** BIO/core BIO bridge, provider decoders, property parsing/matching, passphrase cache/callbacks, namemap/type matching.
- **Integration role:** Core orchestration layer between raw input bytes and provider decoder implementations; drives object construction callback flow.
- **Risks:**  
  - Complex recursion/flags (`flag_next_level_called`, `flag_construct_called`) is easy to regress.  
  - Strong assumptions on `BIO_seek/tell` behavior across BIO types.  
  - Subtle string/structure transition logic can misroute chains if metadata is inconsistent.
- **Study notes:** Start with `OSSL_DECODER_from_bio()` then follow `decoder_process()` + `OSSL_DECODER_CTX_add_extra()` to understand selection and fallback behavior.

### `sources/security/openssl/crypto/encode_decode/decoder_meth.c`
- **Purpose:** Decoder method lifecycle: fetch, construct from provider dispatch tables, store/cache management, and base `OSSL_DECODER_CTX` APIs.
- **Important symbols/configuration:**  
  - Fetch path: `OSSL_DECODER_fetch()` → `inner_ossl_decoder_fetch()`.  
  - Provider materialization: `ossl_decoder_from_algorithm()`.  
  - Store hooks: `get/put_decoder_from_store`, temporary/permanent method stores, cache flush/remove helpers.
- **Dependencies:** `OSSL_METHOD_STORE`, `OSSL_NAMEMAP`, provider core, property parser, context-indexed libctx data.
- **Integration role:** Connects provider algorithm advertisements to reusable libcrypto decoder method objects.
- **Risks:**  
  - Dispatch validation is strict; missing mandatory provider fns yields runtime fetch failures.  
  - Caching behavior depends on property queries/global properties; hard to debug mismatches.
- **Study notes:** Compare to `encoder_meth.c`; it is the decoder-side mirror with near-identical method-store architecture.

### `sources/security/openssl/crypto/encode_decode/decoder_pkey.c`
- **Purpose:** EVP_PKEY-focused decoder setup, object construction, and decoder-template caching.
- **Important symbols/configuration:**  
  - Public setters for passphrase/UI callbacks.  
  - PKEY construct callback: `decoder_construct_pkey()` (object ref load/import via `EVP_KEYMGMT`).  
  - Setup path: `ossl_decoder_ctx_setup_for_pkey()` + `OSSL_DECODER_CTX_new_for_pkey()`.  
  - Cache: `DECODER_CACHE`, keyed by `(selection,input_type,input_structure,keytype,propquery)`.
- **Dependencies:** EVP keymgmt APIs, provider object references, namemap/property match scoring, thread locks + lhash cache infra.
- **Integration role:** Main bridge from generic decoder chain to concrete `EVP_PKEY` creation with provider interoperability and reuse via cached templates.
- **Risks:**  
  - Cross-provider import/export complexity; failures can be non-obvious.  
  - Cache correctness relies on proper flush during provider lifecycle (`ossl_decoder_cache_flush`).  
  - Concurrency paths (read/write lock upgrade race) are subtle but handled.
- **Study notes:** Focus on cache/template duplication logic and same-provider fast path vs cross-provider import path.

### `sources/security/openssl/crypto/encode_decode/encoder_err.c`
- **Purpose:** Registers human-readable encoder error reason strings.
- **Important symbols/configuration:** `OSSL_ENCODER_str_reasons[]`, `ossl_err_load_OSSL_ENCODER_strings()`, `OPENSSL_NO_ERR` guard.
- **Dependencies:** `ERR_*` system, `encodererr` constants.
- **Integration role:** Makes encoder failures diagnosable (e.g., unknown parameter name, encoder not found).
- **Risks:** Generated file; regenerated by build tooling.
- **Study notes:** Quick lookup for user-facing encoder error text.

### `sources/security/openssl/crypto/encode_decode/encoder_lib.c`
- **Purpose:** Encoder-chain execution and `OSSL_ENCODER_CTX` core mechanics.
- **Important symbols/configuration:**  
  - Entry points: `OSSL_ENCODER_to_bio/fp/data`.  
  - Recursive engine: `encoder_process()` (reverse-chain walk, type/structure matching, abstraction via `OSSL_PARAM`).  
  - Context APIs (`set_selection/output_type/output_structure`, construct/cleanup hooks, `frozen` guard).  
  - Utility printers for BIGNUM/buffers/FFC params.
- **Dependencies:** provider encoder ops, core BIO bridge, passphrase callback helpers, property-derived output metadata.
- **Integration role:** Converts app/provider objects into serialized outputs through one or more encoder instances.
- **Risks:**  
  - Recursion state (`running_output`, structure match counter) is intricate.  
  - `to_data()` buffer-size contract is easy for callers to misuse.  
  - Error-source attribution across chained encoders can be opaque.
- **Study notes:** Trace from `OSSL_ENCODER_to_bio()` into `encoder_process()` to understand top-level vs intermediate encoding stages.

### `sources/security/openssl/crypto/encode_decode/encoder_local.h`
- **Purpose:** Internal shared type definitions for encoder/decoder methods, instances, and contexts.
- **Important symbols/configuration:**  
  - Shared base: `ossl_endecode_base_st` (provider, id, name, property def, refcount).  
  - Method structs: `ossl_encoder_st`, `ossl_decoder_st` with provider dispatch function pointers.  
  - Context structs: `ossl_encoder_ctx_st`, `ossl_decoder_ctx_st` (`selection`, type/structure filters, instance stacks, callbacks, passphrase data, `frozen`).
- **Dependencies:** provider core types, property framework, passphrase internals, refcounting, decoder internal APIs.
- **Integration role:** Defines ABI-internal contract used by all `.c` files in this module.
- **Risks:** Any field layout/semantic drift breaks many callpaths; high coupling.
- **Study notes:** Read this first to decode meaning of most fields referenced in `*_lib.c`, `*_meth.c`, `*_pkey.c`.

### `sources/security/openssl/crypto/encode_decode/encoder_meth.c`
- **Purpose:** Encoder method fetch/construct/cache lifecycle and base encoder context utilities.
- **Important symbols/configuration:**  
  - Fetch path: `OSSL_ENCODER_fetch()` / `inner_ossl_encoder_fetch()`.  
  - Dispatch materialization: `encoder_from_algorithm()`.  
  - Method-store integration and cache maintenance.  
  - Context param APIs including `OSSL_ENCODER_CTX_ctrl_string()`.
- **Dependencies:** same method-store/namemap/property/provider stack as decoder side.
- **Integration role:** Converts provider encoder algorithm definitions into reusable libcrypto encoder methods.
- **Risks:**  
  - Provider dispatch sanity checks can reject partially implemented encoders.  
  - `ctrl_string` parameter conversion depends on accurate provider `settable_ctx_params`.
- **Study notes:** Structural mirror of `decoder_meth.c`; good file for understanding OpenSSL’s generic fetch architecture.

### `sources/security/openssl/crypto/encode_decode/encoder_pkey.c`
- **Purpose:** EVP_PKEY-specific encoder context setup and cross-provider object handoff.
- **Important symbols/configuration:**  
  - Public tuning APIs: cipher/properties and passphrase setters.  
  - Encoder discovery: `ossl_encoder_ctx_setup_for_pkey()` via keymgmt-name collection + two-pass provider preference.  
  - Construct/destruct callbacks: `encoder_construct_pkey()` / `encoder_destruct_pkey()`.
- **Dependencies:** EVP_PKEY + EVP_KEYMGMT export, provider APIs, namemap, encoder enumeration.
- **Integration role:** Primary path for serializing keys (PEM/DER/etc.) through provider encoders with provider-local fast path and import fallback.
- **Risks:**  
  - Cross-provider export/import relies on matching object semantics and `free_object` correctness.  
  - Selection flags influence what key material is exported; wrong flags can cause incomplete output.
- **Study notes:** Key logic is provider affinity ordering and fallback import path when keymgmt and encoder providers differ.

