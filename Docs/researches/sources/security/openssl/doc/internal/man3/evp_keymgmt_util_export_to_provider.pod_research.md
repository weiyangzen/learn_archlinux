# Research: sources/security/openssl/doc/internal/man3/evp_keymgmt_util_export_to_provider.pod

Source group: `group-026980-ee2a8954220d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/doc/internal/man3/DEFINE_LIST_OF.pod`
- **Purpose / integration:** Documents intrusive, type-safe doubly linked list helpers used in OpenSSL internals for embedding list links inside existing structs, not as standalone containers.
- **Important symbols / deps:** `OSSL_LIST()`, `OSSL_LIST_MEMBER()`, `DEFINE_LIST_OF()`, generated `ossl_list_<type>_*` APIs; include `"internal/list.h"`.
- **Risks / study notes:** Caller must initialize list and elements, avoid double-insert, and only remove members actually in the list; behavior is undefined on misuse.

## `sources/security/openssl/doc/internal/man3/DEFINE_PRIORITY_QUEUE_OF.pod`
- **Purpose / integration:** Describes typed wrappers for internal priority queues (min-heap semantics) used by subsystems needing ordered retrieval.
- **Important symbols / deps:** `PRIORITY_QUEUE_OF()`, `DEFINE_PRIORITY_QUEUE_OF()`, `ossl_pqueue_<type>_*`; include `"internal/priority_queue.h"`; comparator contract returns `-1/0/1`.
- **Risks / study notes:** Element indices returned by `push` are queue-specific and invalidated on remove/pop; ownership split between `free` and `pop_free` is easy to misuse.

## `sources/security/openssl/doc/internal/man3/OPENSSL_SA.pod`
- **Purpose / integration:** Internal sparse-array container API for mapping large integer indices to pointer values with typed front-end macros.
- **Important symbols / deps:** `SPARSE_ARRAY_OF()`, `DEFINE_SPARSE_ARRAY_OF()`, `OPENSSL_SA_*` backend; include `"crypto/sparse_array.h"`.
- **Risks / study notes:** `set()` may restructure internals; concurrent access needs external synchronization; docs explicitly discourage direct use of raw `OPENSSL_SA_*` APIs.

## `sources/security/openssl/doc/internal/man3/OPTIONS.pod`
- **Purpose / integration:** Central option parser for OpenSSL apps/tests, extending `getopt` with long options, type validation, and consistent help generation.
- **Important symbols / deps:** `OPTIONS`, `OPT_PAIR`, `OPT_COMMON/OPT_ERR/OPT_EOF/OPT_HELP`, `opt_init/opt_next/...`; include `"opt.h"` and global `bio_err`.
- **Risks / study notes:** Strongly coupled to enum/array conventions and shared macros; wildcard/unknown option handling can hide errors if misused; sample snippets show minor doc typos worth verifying against implementation.

## `sources/security/openssl/doc/internal/man3/OSSL_DEPRECATED.pod`
- **Purpose / integration:** Defines compiler-annotation macros for marking deprecated internal/public symbols with versioned messaging.
- **Important symbols / deps:** `OSSL_DEPRECATED(since)`, `OSSL_DEPRECATED_FOR(since,msg)` from `<openssl/macros.h>`.
- **Risks / study notes:** Behavior is compiler-dependent (may expand to nothing); messaging consistency depends on disciplined version tagging across headers.

## `sources/security/openssl/doc/internal/man3/OSSL_METHOD_STORE.pod`
- **Purpose / integration:** Method registry keyed by algorithm NID + property strings + provider, with separate query cache to accelerate fetch.
- **Important symbols / deps:** `OSSL_METHOD_STORE`, `ossl_method_store_*`, cache APIs; include `"internal/property.h"` and provider/property subsystems.
- **Risks / study notes:** Correct refcount callbacks are critical; cache coherency requires explicit flush/remove-all-by-provider; docs contain small signature/return-value inconsistencies to cross-check.

## `sources/security/openssl/doc/internal/man3/OSSL_SAFE_MATH_SIGNED.pod`
- **Purpose / integration:** Macro-generated safe integer arithmetic helpers that avoid undefined overflow behavior and signal errors via `int *err`.
- **Important symbols / deps:** `OSSL_SAFE_MATH_SIGNED/UNSIGNED`, `safe_add/sub/mul/div/mod/muldiv/neg/abs_*`; include `"internal/safe_math.h"`.
- **Risks / study notes:** Return value is undefined when `err` is set, so callers must check error flags; `safe_muldiv` is conservative and may reject computable cases.

## `sources/security/openssl/doc/internal/man3/OSSL_TIME.pod`
- **Purpose / integration:** Internal monotonic time/duration abstraction with saturating arithmetic and conversion helpers.
- **Important symbols / deps:** `OSSL_TIME`, `OSSL_TIME_SECOND/MS/US`, `ossl_time_now/add/subtract/muldiv/...`; include `"internal/time.h"`.
- **Risks / study notes:** Epoch is intentionally unspecified for `ossl_time_now`; good for deadlines/timeouts, not wall-clock semantics; saturation to zero/infinite must be accounted for.

## `sources/security/openssl/doc/internal/man3/bn_mul_words.pod`
- **Purpose / integration:** Reference manual for low-level BIGNUM internals (word arithmetic, recursive/comba multiplication, expansion/debug helpers).
- **Important symbols / deps:** `bn_mul_words`, `bn_mul_recursive`, `bn_expand2`, `bn_fix_top`, `bn_check_top`, macros `mul/mul_add/sqr`; include `<openssl/bn.h>` and `bn_local.h` context.
- **Risks / study notes:** Internal-only ABI and architecture-sensitive assembly/C paths; misuse can violate BIGNUM invariants (`top/dmax`), leading to subtle correctness/security bugs.

## `sources/security/openssl/doc/internal/man3/cms_add1_signing_cert.pod`
- **Purpose / integration:** Adds ESS signing-certificate attributes (v1/v2) to `CMS_SignerInfo` for CAdES-style compliance.
- **Important symbols / deps:** `cms_add1_signing_cert`, `cms_add1_signing_cert_v2`; include `<openssl/cms.h>`; aligns with RFC 5035/RFC 2634 update.
- **Risks / study notes:** Attribute correctness matters for interoperability/compliance (e.g., CAdES-BES); caller must provide proper ESS objects.

## `sources/security/openssl/doc/internal/man3/evp_generic_fetch.pod`
- **Purpose / integration:** Shared internal fetch/construct path for EVP method types using provider dispatch + method constructor callbacks.
- **Important symbols / deps:** `evp_generic_fetch`, `evp_generic_fetch_from_prov`; include `"evp_local.h"`; depends on `ossl_method_construct`.
- **Risks / study notes:** Correct `new/up_ref/free` callback contracts are mandatory for lifetime safety; provider-scoped fetch avoids cross-provider mismatches for associated methods.

## `sources/security/openssl/doc/internal/man3/evp_keymgmt_newdata.pod`
- **Purpose / integration:** Thin wrappers invoking provider KEYMGMT operations through `EVP_KEYMGMT`.
- **Important symbols / deps:** `evp_keymgmt_newdata/freedata/get_params/has/validate/import/export...`; include `"crypto/evp.h"`.
- **Risks / study notes:** Wrapper hides provider context plumbing but not semantic mismatches; `new_ex` vs `new` behavior depends on method availability.

## `sources/security/openssl/doc/internal/man3/evp_keymgmt_util_export_to_provider.pod`
- **Purpose / integration:** Utility layer for exporting/importing/caching provider-side keydata on `EVP_PKEY`.
- **Important symbols / deps:** `evp_keymgmt_util_export_to_provider`, operation-cache helpers, `evp_keymgmt_util_fromdata`; include `"crypto/evp.h"`.
- **Risks / study notes:** Requires locking discipline for cache access; selection bits control cache sufficiency; legacy key paths are intentionally separate.

## `sources/security/openssl/doc/internal/man3/evp_md_get_number.pod`
- **Purpose / integration:** Exposes dynamic per-provider algorithm identity numbers across EVP/encoder/decoder/store loader types.
- **Important symbols / deps:** `evp_md_get_number`, `evp_cipher_get_number`, `evp_keymgmt_get_number`, etc.; include `"crypto/evp.h"`.
- **Risks / study notes:** IDs are run-variant and only unique within provider+libctx scope; unsuitable for persistence/protocol encoding.

## `sources/security/openssl/doc/internal/man3/evp_pkey_export_to_provider.pod`
- **Purpose / integration:** Bridges `EVP_PKEY` origin key material into provider KEYMGMT caches, plus legacy downgrade/access helpers.
- **Important symbols / deps:** `evp_pkey_export_to_provider`, `evp_pkey_copy_downgraded`, `evp_pkey_get_legacy`; include `"evp_local.h"`.
- **Risks / study notes:** Provider/legacy copies can diverge after conversion; ownership and cache side effects should be treated as mutable state transitions.

## `sources/security/openssl/doc/internal/man3/evp_pkey_get1_ED25519.pod`
- **Purpose / integration:** Internal typed getters extracting ECX keys from generic `EVP_PKEY`.
- **Important symbols / deps:** `evp_pkey_get1_ED25519/ED448/X25519/X448`; include `"internal/evp.h"`.
- **Risks / study notes:** Type mismatch returns `NULL`; returned object is refcounted and must be freed by caller.

## `sources/security/openssl/doc/internal/man3/ossl_DER_w_begin_sequence.pod`
- **Purpose / integration:** Begin/end wrappers for DER constructed elements (sequence-like structures) in reverse-writing DER framework.
- **Important symbols / deps:** `ossl_DER_w_begin_sequence`, `ossl_DER_w_end_sequence`; include `"internal/der.h"` and `WPACKET`.
- **Risks / study notes:** Begin/end tag mismatch is a key failure mode; constrained by packet size and tag representability limits.

## `sources/security/openssl/doc/internal/man3/ossl_DER_w_bn.pod`
- **Purpose / integration:** Primitive DER element writers for booleans, integers, null, and octet strings.
- **Important symbols / deps:** `ossl_DER_w_boolean/uint32/bn/null/octet_string/...`; include `"internal/der.h"`.
- **Risks / study notes:** Writers prepend into reverse buffer semantics; tag/value validity and buffer capacity must be checked.

## `sources/security/openssl/doc/internal/man3/ossl_DER_w_precompiled.pod`
- **Purpose / integration:** Inserts already-DER-encoded blobs (e.g., OIDs or AlgorithmIdentifiers) into DER output stream.
- **Important symbols / deps:** `ossl_DER_w_precompiled`; include `"internal/der.h"`.
- **Risks / study notes:** Assumes input blob is valid DER for intended context; malformed precompiled blobs bypass structured encoding safeguards.

## `sources/security/openssl/doc/internal/man3/ossl_algorithm_do_all.pod`
- **Purpose / integration:** Enumerates discovered provider algorithms by operation/libctx/provider and invokes callback per match.
- **Important symbols / deps:** `ossl_algorithm_do_all`; uses `OSSL_PROVIDER`, `OSSL_ALGORITHM`.
- **Risks / study notes:** Discovery/introspection utility, not stable API contract for persistent identifiers; callback must honor `no_store` semantics.

## `sources/security/openssl/doc/internal/man3/ossl_bio_print_hex.pod`
- **Purpose / integration:** Internal helper for printing binary buffers as hexdump-like output to `BIO`.
- **Important symbols / deps:** `ossl_bio_print_hex`; include `<crypto/x509.h>`.
- **Risks / study notes:** Output formatting is human-oriented (not parser-stable); binary length/sign handling should be verified by callers.

## `sources/security/openssl/doc/internal/man3/ossl_cmp_X509_STORE_add1_certs.pod`
- **Purpose / integration:** CMP utility for bulk adding/extracting certificates from `X509_STORE`.
- **Important symbols / deps:** `ossl_cmp_X509_STORE_add1_certs`, `ossl_cmp_X509_STORE_get1_certs`; include `<openssl/cmp_util.h>`.
- **Risks / study notes:** Optional self-signed filtering affects trust material flow; returned stack is a copy and must be managed.

## `sources/security/openssl/doc/internal/man3/ossl_cmp_asn1_octet_string_set1.pod`
- **Purpose / integration:** CMP ASN.1 convenience setters that replace target octet strings with copied source data.
- **Important symbols / deps:** `ossl_cmp_asn1_octet_string_set1`, `_set1_bytes`; include `"cmp_local.h"`.
- **Risks / study notes:** Overwrites/free semantics require clear ownership expectations; `NULL` input intentionally clears target.

## `sources/security/openssl/doc/internal/man3/ossl_cmp_certreq_new.pod`
- **Purpose / integration:** Internal constructors for many CMP PKIMessage body types (requests, responses, polling, errors, confirmations).
- **Important symbols / deps:** `ossl_cmp_*_new` family and bodytype constants; include `"cmp_local.h"`; built atop `ossl_cmp_msg_create`.
- **Risks / study notes:** Message protection may be intentionally omitted for some error/rejected paths; bodytype/status combinations must match RFC behavior.

## `sources/security/openssl/doc/internal/man3/ossl_cmp_ctx_set1_caPubs.pod`
- **Purpose / integration:** Internal mutators updating CMP client context state (cert caches, status, fail info, nonce, etc.).
- **Important symbols / deps:** `ossl_cmp_ctx_set1_caPubs`, `_set0_validatedSrvCert`, `_set_status`, `_set1_recipNonce`, etc.; include `<openssl/cmp.h>`.
- **Risks / study notes:** Mix of `set0` and `set1` ownership conventions is easy to misuse; reference-count side effects are central.

## `sources/security/openssl/doc/internal/man3/ossl_cmp_hdr_init.pod`
- **Purpose / integration:** Header composition and query helpers for CMP PKIHeader fields, including transaction/nonce/generalInfo management.
- **Important symbols / deps:** `ossl_cmp_hdr_init`, setters/getters for pvno, sender/recipient, senderKID, implicitConfirm, transactionID; include `"cmp_local.h"`.
- **Risks / study notes:** Correct nonce/transaction handling is protocol-critical; NULL-DN sender fallback must still ensure alternate identity signaling.

## `sources/security/openssl/doc/internal/man3/ossl_cmp_mock_srv_new.pod`
- **Purpose / integration:** Test-only mock CMP server configuration APIs for deterministic integration tests.
- **Important symbols / deps:** `ossl_cmp_mock_srv_new/free` and numerous `set1_*` scenario setters; include `"apps/cmp_mock_srv.h"`.
- **Risks / study notes:** Not production server logic; response reuse (same cert output) can mask real-world issuance behaviors in tests.

## `sources/security/openssl/doc/internal/man3/ossl_cmp_msg_check_update.pod`
- **Purpose / integration:** Central receive-path validator/updater for CMP messages, including protection checks and context nonce/transaction updates.
- **Important symbols / deps:** `ossl_cmp_msg_check_update`, `ossl_cmp_allow_unprotected_cb_t`; include `"cmp_local.h"`.
- **Risks / study notes:** Callback policy for unprotected/invalid protection is security-sensitive; extraCert caching changes later validation behavior.

## `sources/security/openssl/doc/internal/man3/ossl_cmp_msg_create.pod`
- **Purpose / integration:** Core CMP message creation primitives and body-type helpers used by higher-level message constructors.
- **Important symbols / deps:** `ossl_cmp_msg_create`, `ossl_cmp_msg_get/set_bodytype`, `ossl_cmp_msg_gen_ITAV*`; include `"cmp_local.h"`.
- **Risks / study notes:** May mutate context by generating transaction IDs; ITAV helpers require body-type consistency (GenMsg/GenRep).

## `sources/security/openssl/doc/internal/man3/ossl_cmp_msg_protect.pod`
- **Purpose / integration:** CMP protection generation (PBMAC or signature) and population of extra certificates.
- **Important symbols / deps:** `ossl_cmp_calc_protection`, `ossl_cmp_msg_protect`, `ossl_cmp_msg_add_extraCerts`; include `"cmp_local.h"`.
- **Risks / study notes:** Protection mode auto-selection depends on context secrets/certs; chain caching mutates context and affects future behavior.

## `sources/security/openssl/doc/internal/man3/ossl_cmp_pkisi_get_status.pod`
- **Purpose / integration:** Accessors/parsers for CMP status info and cert response extraction.
- **Important symbols / deps:** `ossl_cmp_pkisi_get_status`, `_get_pkifailureinfo`, `_check_pkifailureinfo`, `ossl_cmp_certresponse_get1_cert`; failure-info bit constants.
- **Risks / study notes:** Bit-index handling must stay within defined max; returned status-string pointer is internal (non-owning).

## `sources/security/openssl/doc/internal/man3/ossl_cmp_print_log.pod`
- **Purpose / integration:** CMP logging and error text plumbing around context callbacks and optional trace metadata.
- **Important symbols / deps:** `ossl_cmp_print_log`, severity macros (`ossl_cmp_err/info/...`), `ossl_cmp_log_parse_metadata`, `ERR_add_error_txt` wrappers.
- **Risks / study notes:** Macro-heavy interface can hide formatting mistakes (doc shows a macro typo); metadata parsing assumes specific prefix format.

## `sources/security/openssl/doc/internal/man3/ossl_cms_sign_encrypt.pod`
- **Purpose / integration:** Internal helper to build CMS signed-then-encrypted envelopes in one flow.
- **Important symbols / deps:** `ossl_cms_sign_encrypt`; include `<openssl/cms.h>`; uses `libctx/propq` for provider fetches.
- **Risks / study notes:** Combines semantics of `CMS_sign_ex` and `CMS_encrypt_ex`; signer/recipient/cert-chain inputs must be coherent for interoperability.

## `sources/security/openssl/doc/internal/man3/ossl_ends_with_dirsep.pod`
- **Purpose / integration:** Platform-agnostic path classification helpers.
- **Important symbols / deps:** `ossl_ends_with_dirsep`, `ossl_is_absolute_path`; include `"internal/cryptlib.h"`.
- **Risks / study notes:** Useful for cross-platform module/config path assembly; callers should not assume POSIX-only separators.

## `sources/security/openssl/doc/internal/man3/ossl_global_properties_no_mirrored.pod`
- **Purpose / integration:** Property subsystem helpers for stringifying property lists and controlling parent->child global-property mirroring.
- **Important symbols / deps:** `ossl_property_list_to_string`, `ossl_global_properties_no_mirrored`; include `"internal/property.h"`.
- **Risks / study notes:** Synopsis appears to contain a naming/signature typo (same function declared as getter and setter); verify header for true API split.

## `sources/security/openssl/doc/internal/man3/ossl_ht_new.pod`
- **Purpose / integration:** Internal RCU-aware hash table framework with typed key/value macros and optional lockless modes.
- **Important symbols / deps:** `ossl_ht_*`, key-definition macros, `IMPLEMENT_HT_VALUE_TYPE_FNS`; depends on RCU and refcounted `HT_VALUE`.
- **Risks / study notes:** Lockless modes impose strict behavioral constraints; callback/ownership rules (especially replacement and list handling) are easy to get wrong; doc has a few sample typos worth checking.

## `sources/security/openssl/doc/internal/man3/ossl_init_thread_deregister.pod`
- **Purpose / integration:** Registers and deregisters per-thread stop handlers for cleanup on thread termination.
- **Important symbols / deps:** `ossl_init_thread_start`, `ossl_init_thread_deregister`, `OSSL_thread_stop_handler_fn`; includes `"crypto/cryptlib.h"` and `<openssl/core.h>`.
- **Risks / study notes:** `index` groups handlers across threads; deregistration scope is broad and can unintentionally remove handlers if indices are reused.

## `sources/security/openssl/doc/internal/man3/ossl_lib_ctx_get_data.pod`
- **Purpose / integration:** Internal per-`OSSL_LIB_CTX` data retrieval and one-time init/cleanup registration utilities.
- **Important symbols / deps:** `ossl_lib_ctx_get_data`, `ossl_lib_ctx_run_once`, `ossl_lib_ctx_onfree`, `ossl_lib_ctx_is_child`; include `"internal/cryptlib.h"`.
- **Risks / study notes:** Correct index allocation is required to avoid collisions; run-once/onfree pattern centralizes lifecycle but can hide init-order dependencies.

## `sources/security/openssl/doc/internal/man3/ossl_method_construct.pod`
- **Purpose / integration:** Generic provider-method construction engine shared across libcrypto subsystems.
- **Important symbols / deps:** `ossl_method_construct`, `OSSL_METHOD_CONSTRUCT_METHOD` callback table (`get_tmp_store/get/put/construct/destruct`); include `"internal/core.h"`.
- **Risks / study notes:** Subsystem callbacks must enforce coherent refcount semantics; method identity depends on operation + name + properties, so cache keys must match this triad.

## `sources/security/openssl/doc/internal/man3/ossl_namemap_new.pod`
- **Purpose / integration:** Dynamic name↔number mapping service (many names per number) scoped to a library context.
- **Important symbols / deps:** `ossl_namemap_stored/new/free/add_name/add_names/name2num/num2name/doall_names`; include `"internal/cryptlib.h"`.
- **Risks / study notes:** `num2name` results are not thread-stable without locking; IDs are runtime dynamic and should not be serialized externally.

## `sources/security/openssl/doc/internal/man3/ossl_print_attribute_value.pod`
- **Purpose / integration:** Internal pretty-printer for ASN.1 X.500 attribute values (DN/AC/extension contexts).
- **Important symbols / deps:** `ossl_print_attribute_value`; include `<crypto/x509.h>`.
- **Risks / study notes:** Formatting is informational and may change; unsupported syntaxes can emit multiline output, so consumers should treat as display-only.

## `sources/security/openssl/doc/internal/man3/ossl_provider_add_conf_module.pod`
- **Purpose / integration:** Registers standard provider configuration module for OpenSSL config-file processing.
- **Important symbols / deps:** `ossl_provider_add_conf_module`; include `"internal/provider.h"`.
- **Risks / study notes:** No return status; callers rely on broader config subsystem error paths for diagnostics.

## `sources/security/openssl/doc/internal/man3/ossl_provider_new.pod`
- **Purpose / integration:** Comprehensive internal provider object lifecycle/control API (find/create/store/activate/query/child-provider coordination).
- **Important symbols / deps:** `ossl_provider_new/find/activate/deactivate/query_operation/...`, provider store, DSO loading, dispatch tables, `OSSL_LIB_CTX`.
- **Risks / study notes:** Refcount and activation count are separate; config auto-loading (`noconfig`) and fallback-provider behavior can change startup/runtime semantics.

## `sources/security/openssl/doc/internal/man3/ossl_punycode_decode.pod`
- **Purpose / integration:** Internal punycode/IDN helpers for decoding ASCII labels to Unicode/UTF-8.
- **Important symbols / deps:** `ossl_punycode_decode`, `ossl_a2ulabel`; include `"crypto/punycode.h"`.
- **Risks / study notes:** `ossl_a2ulabel` distinguishes buffer-too-small vs invalid input (`0` vs `-1`); callers should preserve this for robust validation.

## `sources/security/openssl/doc/internal/man3/ossl_rand_get_entropy.pod`
- **Purpose / integration:** Entropy/nonce acquisition and cleanup hooks for providers/DRBG seed sources.
- **Important symbols / deps:** `ossl_rand_get_entropy/get_user_entropy/get_nonce/...cleanup...`; include `"crypto/rand.h"`; tied to core handle and seed source config.
- **Risks / study notes:** Ownership of returned buffers requires matching cleanup call; notes mention FIPS 3.0.x handle misuse edge case, so providers must avoid dereferencing opaque handle assumptions.

## `sources/security/openssl/doc/internal/man3/ossl_random_add_conf_module.pod`
- **Purpose / integration:** Registers config module for random subsystem/provider RNG setup.
- **Important symbols / deps:** `ossl_random_add_conf_module`; include `"crypto/rand.h"`.
- **Risks / study notes:** Configuration-driven RNG behavior can materially alter security posture; review config defaults in deployment.

## `sources/security/openssl/doc/internal/man3/ossl_rcu_lock_new.pod`
- **Purpose / integration:** Internal RCU locking API enabling nonblocking reads with synchronized reclamation.
- **Important symbols / deps:** `ossl_rcu_lock_new/read_lock/write_lock/synchronize_rcu/call`, pointer assign/deref helpers, callback-item allocation.
- **Risks / study notes:** Correct publish/free choreography is essential; callback ownership transfers on `ossl_rcu_call`; writer serialization still required.

## `sources/security/openssl/doc/internal/man3/ossl_rsa_get0_all_params.pod`
- **Purpose / integration:** Internal RSA helpers for bulk set/get of multi-prime CRT parameter stacks.
- **Important symbols / deps:** `ossl_rsa_set0_all_params`, `ossl_rsa_get0_all_params`; include `"crypto/rsa.h"`.
- **Risks / study notes:** Stack cardinality constraints (primes == exps, coeffs == primes-1) must hold; ownership differs between set0/get0 paths.

## `sources/security/openssl/doc/internal/man3/ossl_serial_number_print.pod`
- **Purpose / integration:** Internal certificate serial-number formatter for human-readable output.
- **Important symbols / deps:** `ossl_serial_number_print`; include `<crypto/x509.h>`.
- **Risks / study notes:** Return convention here is unusual (`0` success, `-1` failure) compared with many OpenSSL helpers; callers must not assume `1/0`.

## `sources/security/openssl/doc/internal/man3/x509v3_cache_extensions.pod`
- **Purpose / integration:** Caches parsed X.509v3 extension state and derived certificate metadata to speed repeated checks.
- **Important symbols / deps:** `x509v3_cache_extensions(X509*, OSSL_LIB_CTX*, propq)`; include `<openssl/x509v3.h>`.
- **Risks / study notes:** Failure marks flags like `EXFLAG_NO_FINGERPRINT`; many paths call this implicitly, so extension/algorithm parse failures can surface indirectly.

