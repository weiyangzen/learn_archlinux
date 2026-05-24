# Research: sources/security/openssl/doc/man3/OSSL_LIB_CTX_set_conf_diagnostics.pod

Source group: `group-026992-e45b071c7951`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/doc/man3/OSSL_CRMF_pbmp_new.pod`
- **Purpose:** Documents CRMF Password-Based MAC helpers for generating PBM params and computing MACs.
- **Key symbols/config:** `OSSL_CRMF_pbm_new()`, `OSSL_CRMF_pbmp_new()`, `owfnid`, `macnid`, `saltlen`, `itercnt`, optional `OSSL_LIB_CTX`/`propq`.
- **Dependencies:** `<openssl/crmf.h>`, NIDs from `<openssl/objects.h>`, provider fetch behavior (`crypto(7)`), RFC 4210/4211/9045 guidance.
- **Integration role:** Used in CMP/CRMF enrollment flows where PBM protects protocol messages.
- **Risks / study notes:** Iteration count bounded (min 100, max 100000) to avoid weak settings and DoS; salt length should be adequate; caller owns allocated `mac`.

### FILE: `sources/security/openssl/doc/man3/OSSL_DECODER.pod`
- **Purpose:** Defines decoder method objects and provider-fetch lifecycle APIs.
- **Key symbols/config:** `OSSL_DECODER_fetch/free/up_ref`, `*_get0_*`, `OSSL_DECODER_do_all_provided`, `OSSL_DECODER_names_do_all`, `OSSL_DECODER_get_params`.
- **Dependencies:** `<openssl/decoder.h>`, provider framework, property query strings.
- **Integration role:** Core discovery/introspection layer used by higher-level decode workflows.
- **Risks / study notes:** Reference-count correctness is critical; fetch result depends on active providers/properties; unknown params should be ignored by implementations.

### FILE: `sources/security/openssl/doc/man3/OSSL_DECODER_CTX.pod`
- **Purpose:** Describes decoder context orchestration, decoder chaining, and constructor callbacks.
- **Key symbols/config:** `OSSL_DECODER_CTX_new/free`, `set_input_type/structure/selection`, `add_decoder/add_extra`, `set_construct/set_cleanup`, `OSSL_DECODER_export`.
- **Dependencies:** `<openssl/decoder.h>`, `OSSL_PARAM`, provider-native object abstraction.
- **Integration role:** Runtime pipeline builder (e.g., PEM→DER→key object) for decode operations.
- **Risks / study notes:** Chaining behavior depends on input type/structure hints; frozen contexts (from `_new_for_pkey`) reject many mutators; callback ownership/lifetime must be managed carefully.

### FILE: `sources/security/openssl/doc/man3/OSSL_DECODER_CTX_new_for_pkey.pod`
- **Purpose:** Convenience API to build a decoder context targeting `EVP_PKEY`.
- **Key symbols/config:** `OSSL_DECODER_CTX_new_for_pkey`, passphrase APIs (`set_passphrase`, `set_pem_password_cb`, `set_passphrase_ui`, `set_passphrase_cb`), `input_type`, `input_struct`, `keytype`, `selection`.
- **Dependencies:** Decoder APIs, `EVP_KEYMGMT`, passphrase callback framework.
- **Integration role:** Main “one-call setup” for key import from PEM/DER/etc.
- **Risks / study notes:** `*pkey` must start as `NULL`; resulting context is partially frozen; zero decoders is a valid “none found” state distinct from allocation failure.

### FILE: `sources/security/openssl/doc/man3/OSSL_DECODER_from_bio.pod`
- **Purpose:** Executes decoding from BIO, FILE, or memory buffer.
- **Key symbols/config:** `OSSL_DECODER_from_bio`, `OSSL_DECODER_from_fp`, `OSSL_DECODER_from_data`.
- **Dependencies:** Decoder context prepared via `OSSL_DECODER_CTX*`; BIO/stdio.
- **Integration role:** Actual decode execution step after context configuration.
- **Risks / study notes:** `from_data` mutates `*pdata`/`*pdata_len`; choose binary mode where relevant; ensure context has matching decoders before call.

### FILE: `sources/security/openssl/doc/man3/OSSL_DISPATCH.pod`
- **Purpose:** Defines core function-dispatch tuple used between libcrypto and providers.
- **Key symbols/config:** `OSSL_DISPATCH { function_id, function }`, `OSSL_DISPATCH_END`.
- **Dependencies:** `<openssl/core.h>`, IDs/signatures in `openssl-core_dispatch.h(7)`.
- **Integration role:** ABI-level contract for provider/core callbacks.
- **Risks / study notes:** Function pointer must match `function_id` signature exactly; unknown IDs are ignored for version compatibility.

### FILE: `sources/security/openssl/doc/man3/OSSL_ENCODER.pod`
- **Purpose:** Encoder method equivalent of decoder method APIs.
- **Key symbols/config:** `OSSL_ENCODER_fetch/free/up_ref`, `*_get0_*`, `is_a`, `do_all_provided`, `names_do_all`, `get_params`.
- **Dependencies:** `<openssl/encoder.h>`, provider/property system.
- **Integration role:** Method discovery/introspection for object serialization.
- **Risks / study notes:** Same refcount/fetch caveats as decoder; output behavior depends on provider properties and algorithm naming.

### FILE: `sources/security/openssl/doc/man3/OSSL_ENCODER_CTX.pod`
- **Purpose:** Builds encoder chains and controls output type/structure/selection.
- **Key symbols/config:** `OSSL_ENCODER_CTX_new/free`, `set_output_type/structure`, `add_encoder/add_extra`, `set_construct`, `ctrl_string`.
- **Dependencies:** Encoder methods, `OSSL_PARAM`.
- **Integration role:** Pipeline controller for serializing provider-native objects into DER/PEM/TEXT.
- **Risks / study notes:** Output type is mandatory for complete chains; doc notes chain mechanism is not fully implemented (explicit bug/limitation).

### FILE: `sources/security/openssl/doc/man3/OSSL_ENCODER_CTX_new_for_pkey.pod`
- **Purpose:** Convenience constructor for key export contexts.
- **Key symbols/config:** `OSSL_ENCODER_CTX_new_for_pkey`, `set_cipher`, passphrase callback APIs, `selection`, `output_type`, `output_structure`.
- **Dependencies:** `EVP_KEYMGMT` names from source key, encoder fetch with `propquery`.
- **Integration role:** Standard path for exporting keys (PEM/DER/TEXT), optionally encrypted.
- **Risks / study notes:** Context is frozen for structural mutators; no encoders found yields valid empty context; cipher semantics are implementation-dependent.

### FILE: `sources/security/openssl/doc/man3/OSSL_ENCODER_to_bio.pod`
- **Purpose:** Runs encoding and writes to memory, BIO, or FILE.
- **Key symbols/config:** `OSSL_ENCODER_to_data`, `OSSL_ENCODER_to_bio`, `OSSL_ENCODER_to_fp`.
- **Dependencies:** Prepared `OSSL_ENCODER_CTX`; BIO/stdio.
- **Integration role:** Execution endpoint for encoder pipeline.
- **Risks / study notes:** `to_data` pointer/length semantics differ for NULL vs preallocated buffer; caller must free allocated output; ensure output sink mode matches format.

### FILE: `sources/security/openssl/doc/man3/OSSL_ERR_STATE_save.pod`
- **Purpose:** Save/restore thread-local OpenSSL error queues.
- **Key symbols/config:** `OSSL_ERR_STATE_new/save/save_to_mark/restore/free`.
- **Dependencies:** `<openssl/err.h>`, ERR mark APIs (`ERR_pop_to_mark`, `ERR_clear_last_mark`).
- **Integration role:** Error isolation across nested operations/threads/subsystems.
- **Risks / study notes:** `restore` is best-effort on allocation failure; `save_to_mark` keeps marked entry in thread queue and mark must be cleared explicitly.

### FILE: `sources/security/openssl/doc/man3/OSSL_ESS_check_signing_certs.pod`
- **Purpose:** ESS SigningCertificate( v1/v2 ) creation and validation helpers.
- **Key symbols/config:** `OSSL_ESS_signing_cert_new_init`, `_v2_new_init`, `OSSL_ESS_check_signing_certs`, `_ex` (`libctx`, `propq`).
- **Dependencies:** `<openssl/ess.h>`, X509 chains, digest fetch, RFC 2634/5035.
- **Integration role:** CMS/TSP/CAdES certificate-binding verification.
- **Risks / study notes:** First ESS identifier must map to signer cert (`chain[0]`); `issuerSerial` must match if present; returns `-1` for non-match errors vs `0` for required cert missing.

### FILE: `sources/security/openssl/doc/man3/OSSL_GENERAL_NAMES_print.pod`
- **Purpose:** Pretty-print `GENERAL_NAMES`.
- **Key symbols/config:** `OSSL_GENERAL_NAMES_print(BIO*, GENERAL_NAMES*, indent)`.
- **Dependencies:** `<openssl/x509v3.h>`, BIO.
- **Integration role:** Diagnostics/logging of SAN-like structures.
- **Risks / study notes:** Always returns 1 per doc, so caller cannot use return for print-failure detection.

### FILE: `sources/security/openssl/doc/man3/OSSL_HPKE_CTX_new.pod`
- **Purpose:** Full HPKE API surface (RFC 9180): context, keygen, encap/decap, seal/open, export, mode helpers.
- **Key symbols/config:** `OSSL_HPKE_CTX_new/free`, `encap/decap`, `seal/open`, `export`, `set1_psk`, `set1_authpriv/authpub`, `set1_ikme`, `get/set_seq`, suite helpers and size calculators.
- **Dependencies:** `<openssl/hpke.h>`, EVP keys, provider fetch (`libctx/propq`), RFC 9180.
- **Integration role:** Base cryptographic primitive for protocols like ECH.
- **Risks / study notes:** Strict sender/receiver role gating; one encap/decap per context; nonce sequence misuse is dangerous; deterministic IKM APIs increase key leakage/predictability risk; parameter length limits enforced.

### FILE: `sources/security/openssl/doc/man3/OSSL_HTTP_REQ_CTX.pod`
- **Purpose:** Low-level HTTP request/response state machine APIs.
- **Key symbols/config:** `OSSL_HTTP_REQ_CTX_new/free`, `set_request_line`, `add1_header`, `set_expected`, `set1_req`, `nbio`, `exchange`, limits (`set_max_response_length`, `set_max_response_hdr_lines`), `OSSL_HTTP_is_alive`.
- **Dependencies:** `<openssl/http.h>`, BIO, ASN.1 decode helpers, tracing.
- **Integration role:** Foundation under high-level HTTP transfer APIs.
- **Risks / study notes:** Call order matters; CR/LF injection blocked in key string inputs; keep-alive + ASN.1/body length checks can trigger failures; retry handling (`-1`) required for nonblocking loops.

### FILE: `sources/security/openssl/doc/man3/OSSL_HTTP_parse_url.pod`
- **Purpose:** URL parsing and proxy adaptation utilities.
- **Key symbols/config:** `OSSL_HTTP_adapt_proxy`, `OSSL_parse_url`, `OSSL_HTTP_parse_url`, deprecated `OCSP_parse_url`.
- **Dependencies:** `<openssl/http.h>`, environment variables (`http_proxy`, `no_proxy`, etc.).
- **Integration role:** Normalization and proxy decision layer for HTTP clients.
- **Risks / study notes:** Caller must free parsed components; subtle behavior for relative paths and IPv6 bracket handling; environment fallback order matters.

### FILE: `sources/security/openssl/doc/man3/OSSL_HTTP_transfer.pod`
- **Purpose:** High-level HTTP client orchestration API set.
- **Key symbols/config:** `OSSL_HTTP_open`, `OSSL_HTTP_set1_request`, `OSSL_HTTP_exchange`, `OSSL_HTTP_get`, `OSSL_HTTP_transfer`, `OSSL_HTTP_close`, `OSSL_HTTP_proxy_connect`, `OSSL_HTTP_bio_cb_t`.
- **Dependencies:** HTTP req ctx, BIO connect, optional TLS callback, proxy settings.
- **Integration role:** One-stop HTTP/HTTPS request execution, including persistent connection reuse.
- **Risks / study notes:** HTTPS requires `bio_update_fn`; proxy handling differs for HTTP vs HTTPS (CONNECT path); wrong host/proxy/header combinations can produce unexpected responses.

### FILE: `sources/security/openssl/doc/man3/OSSL_IETF_ATTR_SYNTAX.pod`
- **Purpose:** Accessors/mutators for RFC 5755 `IetfAttrSyntax` attribute values.
- **Key symbols/config:** `get/set0_policyAuthority`, `get_value_num`, `get0_value`, `add1_value`; value types `OSSL_IETFAS_OCTETS/OID/STRING`.
- **Dependencies:** `<openssl/x509_acert.h>`, ASN.1 object/string types.
- **Integration role:** Attribute certificate extension/value manipulation.
- **Risks / study notes:** Mixed ownership model (`set0` transfers pointer ownership semantics); correct value type tagging is required for safe retrieval.

### FILE: `sources/security/openssl/doc/man3/OSSL_IETF_ATTR_SYNTAX_print.pod`
- **Purpose:** Pretty-printer for `OSSL_IETF_ATTR_SYNTAX`.
- **Key symbols/config:** `OSSL_IETF_ATTR_SYNTAX_print(BIO*, ..., indent)`.
- **Dependencies:** `<openssl/x509_acert.h>`, BIO.
- **Integration role:** Human-readable AC attribute inspection.
- **Risks / study notes:** Returns success/failure (unlike some always-1 print APIs), so callers can enforce output checks.

### FILE: `sources/security/openssl/doc/man3/OSSL_INDICATOR_set_callback.pod`
- **Purpose:** Register callback for non-approved FIPS indicator events.
- **Key symbols/config:** `OSSL_INDICATOR_set_callback/get_callback`, `OSSL_INDICATOR_CALLBACK(type, desc, params)`.
- **Dependencies:** `<openssl/indicator.h>`, `OSSL_LIB_CTX`.
- **Integration role:** Compliance telemetry/testing hook for FIPS-approved mode diagnostics.
- **Risks / study notes:** Callback may fire multiple times per operation; returning 0 forces operation error (useful for tests, risky in production).

### FILE: `sources/security/openssl/doc/man3/OSSL_ITEM.pod`
- **Purpose:** Generic `(id, ptr)` tuple for core/provider interchange.
- **Key symbols/config:** `OSSL_ITEM { unsigned int id; void *ptr; }`.
- **Dependencies:** `<openssl/core.h>`.
- **Integration role:** Lightweight descriptor arrays (notably provider reason-string tables).
- **Risks / study notes:** Arrays must terminate with `{0,NULL}`; semantics are context-defined, so mismatched interpretation is a frequent integration hazard.

### FILE: `sources/security/openssl/doc/man3/OSSL_LIB_CTX.pod`
- **Purpose:** Library context lifecycle and default-context management.
- **Key symbols/config:** `OSSL_LIB_CTX_new/free`, `_new_from_dispatch`, `_new_child`, `load_config`, `get0_global_default`, `set0_default`, `get_data`.
- **Dependencies:** `<openssl/crypto.h>`, provider load/unload, thread stop APIs, async jobs.
- **Integration role:** Isolation boundary for providers, properties, config, callbacks, and algorithm fetch behavior.
- **Risks / study notes:** Thread-local cleanup and async lifetime issues are critical; child contexts mirror parent providers/properties with nuanced override semantics.

### FILE: `sources/security/openssl/doc/man3/OSSL_LIB_CTX_set_conf_diagnostics.pod`
- **Purpose:** Controls strictness of config parsing/application diagnostics.
- **Key symbols/config:** `OSSL_LIB_CTX_set_conf_diagnostics`, `OSSL_LIB_CTX_get_conf_diagnostics`.
- **Dependencies:** `OSSL_LIB_CTX`, config load path, SSL config module behavior.
- **Integration role:** Hardens configuration failure visibility (especially SSL config issues).
- **Risks / study notes:** Config file `config_diagnostics` can override programmatic setting during load.

### FILE: `sources/security/openssl/doc/man3/OSSL_PARAM.pod`
- **Purpose:** Core typed key/value parameter transport structure.
- **Key symbols/config:** `OSSL_PARAM { key, data_type, data, data_size, return_size }`, terminator (`key == NULL`), type set (`INTEGER`, `UTF8_STRING`, `OCTET_PTR`, etc.).
- **Dependencies:** `<openssl/core.h>`, helper APIs in params subsystem.
- **Integration role:** Universal interop contract between libcrypto, providers, and apps.
- **Risks / study notes:** Pointer variants (`*_PTR`) are fragile lifetime-wise; requester/responder rules around `data=NULL` and `return_size` are easy to misuse.

### FILE: `sources/security/openssl/doc/man3/OSSL_PARAM_BLD.pod`
- **Purpose:** Builder utilities to assemble `OSSL_PARAM[]` safely.
- **Key symbols/config:** `OSSL_PARAM_BLD_new/free/to_param`, `push_*` for scalars, BN, UTF8/OCTET string/pointer.
- **Dependencies:** `<openssl/param_build.h>`, `OSSL_PARAM_free/clear_free`.
- **Integration role:** Reduces manual construction errors for large parameter sets (e.g., key import/export).
- **Risks / study notes:** Reference-lifetime rules differ by push variant; doc notes BN push behavior/history nuances and secure allocation propagation.

### FILE: `sources/security/openssl/doc/man3/OSSL_PARAM_allocate_from_text.pod`
- **Purpose:** Converts textual CLI-style values into typed allocated `OSSL_PARAM` entries.
- **Key symbols/config:** `OSSL_PARAM_allocate_from_text(to, paramdefs, key, value, value_n, found)`, `hex` key prefix semantics.
- **Dependencies:** `<openssl/params.h>`, parameter definition arrays (`settable/gettable` descriptors).
- **Integration role:** Bridge from legacy `ctrl_str` patterns to OpenSSL 3 param APIs.
- **Risks / study notes:** Caller must free allocated `to->data`; conversion rules differ by type and `hex` prefix; invalid numeric formats are hard failures.

### FILE: `sources/security/openssl/doc/man3/OSSL_PARAM_dup.pod`
- **Purpose:** Duplicate/merge/free `OSSL_PARAM` arrays.
- **Key symbols/config:** `OSSL_PARAM_dup`, `OSSL_PARAM_merge`, `OSSL_PARAM_free`, `OSSL_PARAM_clear_free`.
- **Dependencies:** `<openssl/params.h>`.
- **Integration role:** Parameter composition for provider import/export and policy overlays.
- **Risks / study notes:** Merge is shallow and duplicate-key semantics can be unpredictable with repeated keys; cleanse effectiveness depends on array provenance.

### FILE: `sources/security/openssl/doc/man3/OSSL_PARAM_int.pod`
- **Purpose:** Strongly-typed macros/functions for constructing, locating, getting, setting params.
- **Key symbols/config:** `OSSL_PARAM_*` macros, `construct_*`, `locate`, `get_*`, `set_*`, modified-state helpers.
- **Dependencies:** `<openssl/params.h>`, `OSSL_PARAM`.
- **Integration role:** Primary ergonomic layer for safe typed param access.
- **Risks / study notes:** Coercion only when exact representability holds; distinction between string vs pointer string APIs is critical; size/termination behavior must be handled deliberately.

### FILE: `sources/security/openssl/doc/man3/OSSL_PARAM_print_to_bio.pod`
- **Purpose:** Prints parameter keys and optionally values for inspection.
- **Key symbols/config:** `OSSL_PARAM_print_to_bio(const OSSL_PARAM *p, BIO *bio, int print_values)`.
- **Dependencies:** `<openssl/params.h>`, BIO.
- **Integration role:** Debugging and observability tool for dynamic parameter sets.
- **Risks / study notes:** Input must be a correctly terminated param array; printing values can leak sensitive material if used carelessly.

### FILE: `sources/security/openssl/doc/man3/OSSL_PROVIDER.pod`
- **Purpose:** Provider load/query/configuration/self-test management APIs.
- **Key symbols/config:** load APIs (`load`, `try_load`, `_ex`), `unload`, `available`, `do_all`, `query_operation`, conf parameter APIs, capability APIs, self-test API.
- **Dependencies:** `<openssl/provider.h>`, `OSSL_LIB_CTX`, `OSSL_PARAM`, provider dispatch/algorithm tables.
- **Integration role:** Central runtime control plane for algorithm implementations.
- **Risks / study notes:** `load_ex` params replace config-file provider params; fallback-provider behavior differs between load/try_load; provider pointers invalid after owning libctx free.

### FILE: `sources/security/openssl/doc/man3/OSSL_QUIC_client_method.pod`
- **Purpose:** Exposes `SSL_METHOD` constructors for QUIC client/server/generic operation.
- **Key symbols/config:** `OSSL_QUIC_client_method`, `_client_thread_method`, `_server_method`, `_method`.
- **Dependencies:** `<openssl/quic.h>`, SSL context creation/listener APIs.
- **Integration role:** Entry-point method selection for QUIC-enabled TLS stack usage.
- **Risks / study notes:** Server method requires `SSL_new_listener`; thread vs non-thread client method affects event-loop model and blocking behavior.

### FILE: `sources/security/openssl/doc/man3/OSSL_SELF_TEST_new.pod`
- **Purpose:** Provider-side helper object and phase callbacks for self-test instrumentation.
- **Key symbols/config:** `OSSL_SELF_TEST_new/free`, `onbegin`, `oncorrupt_byte`, `onend`.
- **Dependencies:** `<openssl/self_test.h>`, `OSSL_CALLBACK`, `OSSL_PARAM`.
- **Integration role:** FIPS/provider self-test diagnostics and fault-injection path.
- **Risks / study notes:** Callback may alter pass/fail flow; corruption hook is explicitly for test scenarios and can invalidate KATs by design.

### FILE: `sources/security/openssl/doc/man3/OSSL_SELF_TEST_set_callback.pod`
- **Purpose:** Registers application callback used during self-tests.
- **Key symbols/config:** `OSSL_SELF_TEST_set_callback`, `OSSL_SELF_TEST_get_callback`.
- **Dependencies:** `<openssl/self_test.h>`, `OSSL_LIB_CTX`.
- **Integration role:** App-level hook consumed by provider self-test machinery.
- **Risks / study notes:** Context-scoped callback state means multi-context apps must set/get per context intentionally.

### FILE: `sources/security/openssl/doc/man3/OSSL_STORE_INFO.pod`
- **Purpose:** Container APIs for objects returned by STORE loaders.
- **Key symbols/config:** type query, `get0/get1_*` accessors, constructors (`new_*`), generic `new(type,data)`.
- **Dependencies:** `<openssl/store.h>`, X509/EVP object types.
- **Integration role:** Common envelope for heterogeneous objects loaded from URIs/BIO.
- **Risks / study notes:** `get0` lifetime tied to `OSSL_STORE_INFO`; `get1` requires caller free; custom type numbers can cause undefined behavior if conflicting with reserved ones.

### FILE: `sources/security/openssl/doc/man3/OSSL_STORE_LOADER.pod`
- **Purpose:** Provider-era STORE loader fetching plus deprecated legacy loader registration APIs.
- **Key symbols/config:** modern `OSSL_STORE_LOADER_fetch/.../settable_ctx_params`; legacy `OSSL_STORE_LOADER_new/set_*`, register/unregister.
- **Dependencies:** `<openssl/store.h>`, providers, property queries, deprecated ENGINE-era patterns.
- **Integration role:** Scheme-based pluggable object loading backend abstraction.
- **Risks / study notes:** New code should prefer provider `storemgmt`; many legacy APIs are deprecated/removed over versions, so migration planning is important.

### FILE: `sources/security/openssl/doc/man3/OSSL_STORE_SEARCH.pod`
- **Purpose:** Constructs search criteria objects for STORE queries.
- **Key symbols/config:** constructors by subject name, issuer+serial, key fingerprint, alias; getters for criterion data.
- **Dependencies:** `<openssl/store.h>`, X509 name/serial, EVP_MD.
- **Integration role:** Enables targeted retrieval beyond URI-only scanning.
- **Risks / study notes:** Criteria reference caller-owned inputs (no deep copy); must outlive STORE operations using them.

### FILE: `sources/security/openssl/doc/man3/OSSL_STORE_attach.pod`
- **Purpose:** Opens STORE context from an existing BIO instead of URI.
- **Key symbols/config:** `OSSL_STORE_attach(bio, scheme, libctx, propq, ...)`.
- **Dependencies:** `<openssl/store.h>`, scheme loader resolution.
- **Integration role:** Integrates STORE processing with pre-established transport/storage BIOs.
- **Risks / study notes:** BIO refcount is incremented on success; caller must still manage overall BIO/context lifetime correctly.

### FILE: `sources/security/openssl/doc/man3/OSSL_STORE_expect.pod`
- **Purpose:** Declares expected object type and search criteria before loading.
- **Key symbols/config:** `OSSL_STORE_expect`, `OSSL_STORE_supports_search`, `OSSL_STORE_find`.
- **Dependencies:** STORE context, `OSSL_STORE_INFO`/`OSSL_STORE_SEARCH`.
- **Integration role:** Loader-side optimization/filter hints during object enumeration.
- **Risks / study notes:** Must be called before first `OSSL_STORE_load`; expectation/search after load start fails.

### FILE: `sources/security/openssl/doc/man3/OSSL_STORE_open.pod`
- **Purpose:** Main URI-based STORE open/load/eof/error/close API, plus `_open_ex` and delete.
- **Key symbols/config:** `OSSL_STORE_open`, `OSSL_STORE_open_ex`, `OSSL_STORE_load`, `OSSL_STORE_eof`, `OSSL_STORE_error`, `OSSL_STORE_close`, `OSSL_STORE_delete`.
- **Dependencies:** `<openssl/store.h>`, UI passphrase methods, optional libctx/propq/params.
- **Integration role:** High-level ingest path for keys/certs/CRLs/other store objects.
- **Risks / study notes:** `load` returning NULL is ambiguous until checked with `error/eof`; implicit `file:` scheme for non-URI strings; passphrase encoding behavior depends on loader/file type.

### FILE: `sources/security/openssl/doc/man3/OSSL_sleep.pod`
- **Purpose:** Cross-platform millisecond sleep convenience wrapper.
- **Key symbols/config:** `OSSL_sleep(uint64_t millis)`.
- **Dependencies:** `<openssl/crypto.h>`, underlying OS sleep behavior.
- **Integration role:** Utility for timing/backoff where OpenSSL portability matters.
- **Risks / study notes:** Delay is approximate and platform-limited (granularity/max duration constraints).

