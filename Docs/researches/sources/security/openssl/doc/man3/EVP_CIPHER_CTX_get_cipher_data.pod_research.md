# Research: sources/security/openssl/doc/man3/EVP_CIPHER_CTX_get_cipher_data.pod

Source group: `group-026988-eb2e286d8e94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/doc/man3/CT_POLICY_EVAL_CTX_new.pod`
- **Purpose:** Documents `CT_POLICY_EVAL_CTX` lifecycle and fields used to evaluate SCTs against Certificate Transparency policy.
- **Important symbols/config:** `CT_POLICY_EVAL_CTX_new_ex/new/free`, `set1_cert`, `set1_issuer`, `set_shared_CTLOG_STORE`, `set_time`; default time is `now + 5 min` (ms epoch) for clock drift.
- **Dependencies:** `X509`, `CTLOG_STORE`, `OSSL_LIB_CTX`, `propq`, RFC6962 future-timestamp rule.
- **Integration role:** Input context object consumed by CT validation logic; centralizes cert, issuer, trusted logs, and evaluation time.
- **Risks:** Ownership asymmetry (`set1_*` bumps refcount; log store is shared pointer and must outlive ctx); missing issuer breaks precert SCT validation.

### `sources/security/openssl/doc/man3/DEFINE_STACK_OF.pod`
- **Purpose:** Type-safe stack API layer over generic `OPENSSL_sk_*`.
- **Important symbols/config:** `STACK_OF(TYPE)`, `DEFINE_STACK_OF(_CONST)`, `DEFINE_SPECIAL_STACK_OF`; rich ops (`push`, `find`, `sort`, `dup`, `deep_copy`, reserve/new_reserve).
- **Dependencies:** `openssl/safestack.h`; comparison/copy/free callbacks; underlying `OPENSSL_sk_*`.
- **Integration role:** Ubiquitous container pattern for OpenSSL object collections with compile-time type wrappers.
- **Risks:** Thread-unsafety on shared mutable stacks; null/invalid-index calls are often non-errors (can mask bugs); behavioral changes across versions (`find` read-only in 3.2, `push(NULL)` return change in 3.3).

### `sources/security/openssl/doc/man3/DES_random_key.pod`
- **Purpose:** Legacy low-level DES/3DES APIs (keying, modes, checksums, crypt compatibility).
- **Important symbols/config:** `DES_set_key_checked`, `DES_is_weak_key`, many mode functions (`ecb`, `cbc`, `cfb`, `ofb`, `ede*`), `DES_fcrypt/crypt`.
- **Dependencies:** `openssl/des.h`, RAND seeding/CSPRNG state.
- **Integration role:** Backward compatibility for historical codebases (Kerberos/Unix crypt style paths).
- **Risks:** Entire surface deprecated since 3.0; single DES insecure, ECB unsafe, legacy key derivation/checksum helpers discouraged; tricky mode semantics and IV mutation footguns.

### `sources/security/openssl/doc/man3/DH_generate_key.pod`
- **Purpose:** Legacy DH keypair generation and shared-secret derivation.
- **Important symbols/config:** `DH_generate_key`, `DH_compute_key` (strips leading zeros), `DH_compute_key_padded` (fixed size, constant-time).
- **Dependencies:** `DH` params (`p`,`g`), peer `BIGNUM` public key, `DH_size`, ERR queue.
- **Integration role:** Old DH flow replaced by `EVP_PKEY_derive*`.
- **Risks:** Deprecated since 3.0; non-padded variant is not constant-time and can leak shape of secret output length.

### `sources/security/openssl/doc/man3/DH_generate_parameters.pod`
- **Purpose:** Legacy DH parameter generation and validation.
- **Important symbols/config:** `DH_generate_parameters_ex`, `DH_check`, `DH_check_params`, `DH_check_pub_key`, `_ex` variants; bit flags like `DH_CHECK_P_NOT_PRIME`.
- **Dependencies:** `BN_GENCB`, prime generation routines, RAND seeding.
- **Integration role:** Validates domain parameters before DH use; now superseded by EVP checks.
- **Risks:** Deprecated since 3.0; lightweight vs full checks can be misunderstood; unsafe params directly degrade key exchange security.

### `sources/security/openssl/doc/man3/DH_get0_pqg.pod`
- **Purpose:** Legacy getters/setters for DH internals (params, keys, flags, private exponent length).
- **Important symbols/config:** `DH_get0/set0_pqg`, `DH_get0/set0_key`, flag APIs, `DH_get/set_length`.
- **Dependencies:** `BIGNUM`, ownership transfer semantics, known safe-prime group detection.
- **Integration role:** Internal state wiring for classic DH object APIs; replaced by EVP param APIs.
- **Risks:** Deprecated since 3.0; pointer ownership mistakes are common (`get0` returns borrowed internals); `set0` transfers ownership.

### `sources/security/openssl/doc/man3/DH_get_1024_160.pod`
- **Purpose:** Access standardized DH groups/primes and RFC/NIST prime constants.
- **Important symbols/config:** Deprecated `DH_get_1024_160/2048_224/2048_256`; `BN_get0_nist_prime_*`; `BN_get_rfc2409_*`, `BN_get_rfc3526_*`.
- **Dependencies:** `dh.h`, `bn.h`, named group mapping.
- **Integration role:** Group bootstrap for interoperability; modern replacement is EVP group-name params.
- **Risks:** RFC5114 DH object constructors deprecated; small/legacy groups may be policy-incompatible.

### `sources/security/openssl/doc/man3/DH_meth_new.pod`
- **Purpose:** Build custom `DH_METHOD` vtables (legacy method override mechanism).
- **Important symbols/config:** `DH_meth_new/dup/free`, setter/getter hooks for keygen, compute, modexp, init/finish, paramgen.
- **Dependencies:** `DH`, `BIGNUM`, `BN_CTX`, optional app data.
- **Integration role:** Hardware/custom implementation injection in pre-provider model.
- **Risks:** Deprecated since 3.0; hook completeness/consistency errors can create subtle failures.

### `sources/security/openssl/doc/man3/DH_new.pod`
- **Purpose:** Allocate/free legacy `DH` object.
- **Important symbols/config:** `DH_new`, `DH_free`.
- **Dependencies:** ERR queue for allocation failure.
- **Integration role:** Base object lifecycle in old DH APIs.
- **Risks:** Deprecated since 3.0; direct object use should migrate to EVP_PKEY.

### `sources/security/openssl/doc/man3/DH_new_by_nid.pod`
- **Purpose:** Create/get DH named safe-prime parameters by NID.
- **Important symbols/config:** `DH_new_by_nid`, `DH_get_nid`; supports FFDHE/MODP NIDs listed.
- **Dependencies:** Built-in safe-prime group tables.
- **Integration role:** Named-group interop shortcut.
- **Risks:** Deprecated since 3.0; `NID_undef` result requires robust fallback logic.

### `sources/security/openssl/doc/man3/DH_set_method.pod`
- **Purpose:** Select global/per-object DH methods in legacy architecture.
- **Important symbols/config:** `DH_set_default_method`, `DH_get_default_method`, `DH_set_method`, `DH_new_method`, `DH_OpenSSL`.
- **Dependencies:** `DH_METHOD`; historical ENGINE path (now constrained).
- **Integration role:** Method dispatch control before providers.
- **Risks:** Deprecated since 3.0; `set_default_method` is explicitly not thread-safe.

### `sources/security/openssl/doc/man3/DH_size.pod`
- **Purpose:** Report DH key/parameter sizing and estimated security bits.
- **Important symbols/config:** `DH_bits`, `DH_size`, `DH_security_bits`.
- **Dependencies:** `dh->p` presence.
- **Integration role:** Buffer sizing and policy checks in legacy code.
- **Risks:** Deprecated since 3.0; returns `-1` for missing params, so unchecked usage can break allocations.

### `sources/security/openssl/doc/man3/DSA_SIG_new.pod`
- **Purpose:** Manage `DSA_SIG` object and its `(r,s)` components.
- **Important symbols/config:** `DSA_SIG_new/free/get0/set0`.
- **Dependencies:** `BIGNUM`, ERR queue.
- **Integration role:** Signature representation bridge (especially decoding/encoding flows).
- **Risks:** `set0` transfers ownership; freeing or reusing passed `BIGNUM`s after transfer is unsafe.

### `sources/security/openssl/doc/man3/DSA_do_sign.pod`
- **Purpose:** Raw low-level DSA sign/verify over digest bytes.
- **Important symbols/config:** `DSA_do_sign`, `DSA_do_verify`.
- **Dependencies:** `DSA` keys, `DSA_SIG`, optional `DSA_sign_setup`.
- **Integration role:** Legacy primitive-level signing path.
- **Risks:** Deprecated since 3.0; low-level API bypasses modern EVP policy/provider controls.

### `sources/security/openssl/doc/man3/DSA_dup_DH.pod`
- **Purpose:** Convert DSA params/keys into DH structure.
- **Important symbols/config:** `DSA_dup_DH`.
- **Dependencies:** `DSA`, `DH`.
- **Integration role:** Legacy compatibility bridge between algorithm object models.
- **Risks:** Deprecated; `q` is lost (only length retained), and doc explicitly warns about small subgroup attack concerns.

### `sources/security/openssl/doc/man3/DSA_generate_key.pod`
- **Purpose:** Generate DSA keypair from existing DSA params.
- **Important symbols/config:** `DSA_generate_key`.
- **Dependencies:** RAND/CSPRNG health.
- **Integration role:** Legacy keygen path; replaced by EVP keygen.
- **Risks:** Deprecated; RNG failure conditions must be handled.

### `sources/security/openssl/doc/man3/DSA_generate_parameters.pod`
- **Purpose:** Generate DSA domain parameters (`p,q,g`).
- **Important symbols/config:** `DSA_generate_parameters_ex` and old `DSA_generate_parameters`; callback progress protocol via `BN_GENCB_call`.
- **Dependencies:** `BN_GENCB`, prime generation, seed handling.
- **Integration role:** Parameter bootstrap in legacy DSA workflows.
- **Risks:** Deprecated; seed-length and old callback behavior are brittle compatibility points.

### `sources/security/openssl/doc/man3/DSA_get0_pqg.pod`
- **Purpose:** Legacy accessors/mutators for DSA params/keys/flags.
- **Important symbols/config:** `DSA_get0/set0_pqg`, `DSA_get0/set0_key`, `DSA_{set,test,clear}_flags`.
- **Dependencies:** `BIGNUM`; ownership transfer semantics.
- **Integration role:** Fine-grained state wiring for old DSA object API.
- **Risks:** Deprecated; first `DSA_set0_key` requires non-NULL pubkey; `get0` pointers are borrowed, not transferable.

### `sources/security/openssl/doc/man3/DSA_meth_new.pod`
- **Purpose:** Build custom `DSA_METHOD` implementations (legacy).
- **Important symbols/config:** `DSA_meth_new/dup/free`; hook setters for sign/verify/modexp/init/finish/paramgen/keygen.
- **Dependencies:** `DSA`, `BN_CTX`, callback signatures.
- **Integration role:** Pre-provider extensibility layer.
- **Risks:** Deprecated since 3.0; partial hook implementations can cause runtime mismatches.

### `sources/security/openssl/doc/man3/DSA_new.pod`
- **Purpose:** Allocate/free legacy `DSA` object.
- **Important symbols/config:** `DSA_new`, `DSA_free`.
- **Dependencies:** ERR queue.
- **Integration role:** Base lifecycle in old DSA API stacks.
- **Risks:** Deprecated; use EVP_PKEY object model.

### `sources/security/openssl/doc/man3/DSA_set_method.pod`
- **Purpose:** Configure default/per-key DSA method (legacy).
- **Important symbols/config:** `DSA_set_default_method`, `DSA_get_default_method`, `DSA_set_method`, `DSA_new_method`, `DSA_OpenSSL`.
- **Dependencies:** `DSA_METHOD`; engine argument must be `NULL`.
- **Integration role:** Method dispatch override before provider era.
- **Risks:** Deprecated; global default setter is not thread-safe.

### `sources/security/openssl/doc/man3/DSA_sign.pod`
- **Purpose:** High-level (but legacy) DSA sign/verify wrappers with DER encoding.
- **Important symbols/config:** `DSA_sign`, `DSA_verify`, `DSA_sign_setup` (kept only for compatibility).
- **Dependencies:** `DSA_size` buffer sizing; RAND/CSPRNG.
- **Integration role:** Common pre-EVP signing entrypoint.
- **Risks:** Deprecated; `type` ignored; misuse of `sigret` size and reliance on obsolete setup API.

### `sources/security/openssl/doc/man3/DSA_size.pod`
- **Purpose:** Report DSA key bits, signature max size, and security bits.
- **Important symbols/config:** `DSA_bits`, `DSA_size`, `DSA_security_bits`.
- **Dependencies:** DSA parameters present.
- **Integration role:** Buffer/policy helpers in legacy code.
- **Risks:** Deprecated; `-1` on missing params requires explicit checks.

### `sources/security/openssl/doc/man3/DTLS_get_data_mtu.pod`
- **Purpose:** DTLS MTU management APIs at payload/link/record levels.
- **Important symbols/config:** `DTLS_get_data_mtu`, `DTLS_set_link_mtu`, `DTLS_get_link_min_mtu`, `SSL_set_mtu`.
- **Dependencies:** `SSL` DTLS state and active cipher overhead.
- **Integration role:** Controls handshake fragmentation and application record sizing.
- **Risks:** Confusing link-MTU vs record-MTU units (IP/UDP header inclusion differs); bad MTU tuning can cause loss/fragmentation failures.

### `sources/security/openssl/doc/man3/DTLS_set_timer_cb.pod`
- **Purpose:** Allow custom DTLS retransmission timer progression.
- **Important symbols/config:** `DTLS_timer_cb` signature, `DTLS_set_timer_cb`; callback gets previous timeout in microseconds.
- **Dependencies:** DTLS retransmission engine.
- **Integration role:** Integrates DTLS timing with application-specific network behavior.
- **Risks:** Wrong callback policy can cause aggressive retransmit storms or excessive latency.

### `sources/security/openssl/doc/man3/DTLSv1_get_timeout.pod`
- **Purpose:** Query next timeout deadline for DTLS/QUIC SSL object.
- **Important symbols/config:** `DTLSv1_get_timeout`.
- **Dependencies:** DTLS/QUIC-only objects; `struct timeval`.
- **Integration role:** Event-loop integration for timeout-driven protocol progress.
- **Risks:** Returns 0 both on failure and “no timeout”; docs note superseded by `SSL_get_event_timeout()`.

### `sources/security/openssl/doc/man3/DTLSv1_handle_timeout.pod`
- **Purpose:** Process pending timeout events for DTLS/QUIC object.
- **Important symbols/config:** `DTLSv1_handle_timeout`.
- **Dependencies:** Should be paired with timeout query APIs.
- **Integration role:** Drives retransmission/timeout internal state transitions.
- **Risks:** Return tri-state (`1/0/-1`) must be handled; superseded by `SSL_handle_events()`.

### `sources/security/openssl/doc/man3/DTLSv1_listen.pod`
- **Purpose:** Stateless cookie-based pre-handshake for DTLS (`DTLSv1_listen`) and TLS1.3 (`SSL_stateless`).
- **Important symbols/config:** Requires cookie generate/verify callbacks; `DTLSv1_listen` fills `BIO_ADDR peer`.
- **Dependencies:** Datagram BIO behavior, socket connection semantics, TLS1.3/DTLS cookie mechanisms.
- **Integration role:** DoS/amplification mitigation before stateful handshake allocation.
- **Risks:** Critical warning: failing to connect socket after listen can redirect outgoing DTLS packets to attacker-chosen hosts; fragmented ClientHello limitations.

### `sources/security/openssl/doc/man3/ECDSA_SIG_new.pod`
- **Purpose:** Create/destroy and inspect/set ECDSA signature `(r,s)` object.
- **Important symbols/config:** `ECDSA_SIG_new/free/get0/get0_r/get0_s/set0`.
- **Dependencies:** `BIGNUM`, DER encode/decode (`i2d/d2i_ECDSA_SIG`).
- **Integration role:** Signature component extraction/injection, especially tests and interoperability tooling.
- **Risks:** `set0` ownership transfer; low-level signing APIs are deprecated even if object remains useful.

### `sources/security/openssl/doc/man3/ECDSA_sign.pod`
- **Purpose:** Legacy low-level ECDSA sign/verify APIs, including `_ex` precomputation forms.
- **Important symbols/config:** `ECDSA_size`, `ECDSA_sign/do_sign`, `ECDSA_verify/do_verify`, `ECDSA_sign_setup`, `*_ex`.
- **Dependencies:** `EC_KEY`, `ECDSA_SIG`, DER encoding.
- **Integration role:** Historic direct ECDSA operations; modern path is EVP.
- **Risks:** Deprecated since 3.0; manual buffer sizing and legacy precompute flows are error-prone.

### `sources/security/openssl/doc/man3/ECPKParameters_print.pod`
- **Purpose:** Print human-readable EC group public parameters.
- **Important symbols/config:** `ECPKParameters_print`, `_fp`.
- **Dependencies:** `BIO`/`FILE`, `EC_GROUP`.
- **Integration role:** Diagnostics/inspection of EC params.
- **Risks:** Deprecated since 3.0; replacement is `EVP_PKEY_print_params()`.

### `sources/security/openssl/doc/man3/EC_GFp_simple_method.pod`
- **Purpose:** Retrieve legacy `EC_METHOD` implementations and query field type.
- **Important symbols/config:** `EC_GFp_*_method`, `EC_GF2m_simple_method`, `EC_METHOD_get_field_type`.
- **Dependencies:** `EC_GROUP_new` legacy method-based construction.
- **Integration role:** Historical selection of curve arithmetic backend.
- **Risks:** `EC_METHOD` no longer public concept (deprecated); portability caveats for nistp* optimized methods.

### `sources/security/openssl/doc/man3/EC_GROUP_copy.pod`
- **Purpose:** Comprehensive EC_GROUP manipulation and validation API surface.
- **Important symbols/config:** generator/order/cofactor access, ASN.1 flags, point conversion form, seed, checks (`check`, `check_named_curve`, discriminant), compare.
- **Dependencies:** `EC_POINT`, `BIGNUM`, `BN_CTX`, provider behavior differences (default vs FIPS check behavior).
- **Integration role:** Core domain-parameter management for EC cryptography.
- **Risks:** Mixed legacy/new semantics; deprecated `EC_GROUP_method_of`; explicit vs named-curve encoding can impact interoperability/security policy.

### `sources/security/openssl/doc/man3/EC_GROUP_new.pod`
- **Purpose:** Construct/destroy EC_GROUP via explicit parameters, named curves, or provider params.
- **Important symbols/config:** `EC_GROUP_new_from_params`, `EC_GROUP_to_params`, `EC_GROUP_new_by_curve_name_ex`, curve set/get APIs, curve-name conversion helpers.
- **Dependencies:** `OSSL_LIB_CTX`, `propq`, `OSSL_PARAM`, built-in curve catalog.
- **Integration role:** Primary EC domain-parameter entrypoint in modern OpenSSL.
- **Risks:** Deprecated legacy constructors/method-specific APIs still present; explicit-parameter handling and named-curve mapping need consistent policy.

### `sources/security/openssl/doc/man3/EC_KEY_get_enc_flags.pod`
- **Purpose:** Get/set encoding flags controlling what `i2d_ECPrivateKey()` emits.
- **Important symbols/config:** `EC_KEY_get_enc_flags`, `EC_KEY_set_enc_flags`, flags `EC_PKEY_NO_PARAMETERS`, `EC_PKEY_NO_PUBKEY`.
- **Dependencies:** EC private key ASN.1 encode/decode behavior.
- **Integration role:** Controls compactness vs self-containment of serialized EC private keys.
- **Risks:** Omitting parameters/public key can break downstream loading or interoperability (`d2i_ECPrivateKey` limitations documented).

### `sources/security/openssl/doc/man3/EC_KEY_new.pod`
- **Purpose:** Legacy EC_KEY lifecycle and key/group/serialization manipulation.
- **Important symbols/config:** constructors (`*_new*`, `*_by_curve_name*`), group/key getters/setters, keygen/check, octet conversions, flags/method APIs.
- **Dependencies:** `EC_GROUP`, `EC_POINT`, `BIGNUM`, `OSSL_LIB_CTX`, `EC_KEY_METHOD`.
- **Integration role:** Old central EC key object API, now replaced by EVP keymgmt/keygen.
- **Risks:** Broad deprecation since 3.0; many footguns (ownership, curve association before keygen, legacy return quirks such as `set_private_key(NULL)`).

### `sources/security/openssl/doc/man3/EC_POINT_add.pod`
- **Purpose:** Point arithmetic and checks on EC points.
- **Important symbols/config:** `EC_POINT_add/dbl/invert/is_on_curve/cmp/mul`; deprecated multi-point/precompute helpers.
- **Dependencies:** `EC_GROUP`, `BIGNUM`, `BN_CTX`.
- **Integration role:** Fundamental ECC math used by higher-level protocols/algorithms.
- **Risks:** Deprecated helpers (`EC_POINTs_mul`, precompute APIs); constant-time guarantees are conditional on scalar range assumptions.

### `sources/security/openssl/doc/man3/EC_POINT_new.pod`
- **Purpose:** EC point lifecycle plus coordinate/encoding conversions.
- **Important symbols/config:** `EC_POINT_new/free/copy/dup`, affine/compressed setters/getters, octet/hex conversions, deprecated GFp/GF2m/Jacobian-specific APIs.
- **Dependencies:** `EC_GROUP`, `BIGNUM`, `BN_CTX`, SEC1 encoding rules.
- **Integration role:** Serialization/deserialization and point representation glue.
- **Risks:** Deprecated method/format-specific APIs; conversion buffers must be sized correctly; ownership of allocated outputs (`OPENSSL_free`) required.

### `sources/security/openssl/doc/man3/ENGINE_add.pod`
- **Purpose:** Historical ENGINE subsystem API catalog.
- **Important symbols/config:** Massive set of `ENGINE_*` APIs; removed in OpenSSL 4.0; optional `OPENSSL_ENGINE_STUB` macro for stubs.
- **Dependencies:** Legacy engine framework and env var `OPENSSL_ENGINES` (removed).
- **Integration role:** Former pluggable crypto module mechanism; replaced by providers.
- **Risks:** APIs removed in 4.0; stubs always fail, so lingering engine-dependent code paths become nonfunctional.

### `sources/security/openssl/doc/man3/ERR_GET_LIB.pod`
- **Purpose:** Decode error code fields and fatality hint.
- **Important symbols/config:** `ERR_GET_LIB`, `ERR_GET_REASON`, `ERR_FATAL_ERROR`.
- **Dependencies:** Error codes from `ERR_get_error`.
- **Integration role:** Lightweight error introspection.
- **Risks:** Docs explicitly warn against using specific error codes for control flow unless guaranteed.

### `sources/security/openssl/doc/man3/ERR_clear_error.pod`
- **Purpose:** Clear current thread’s OpenSSL error queue.
- **Important symbols/config:** `ERR_clear_error`.
- **Dependencies:** Thread-local error stack.
- **Integration role:** Reset stale errors before/after known-failing probes.
- **Risks:** Overuse can hide meaningful diagnostics if called too early.

### `sources/security/openssl/doc/man3/ERR_error_string.pod`
- **Purpose:** Convert error codes to human-readable text.
- **Important symbols/config:** `ERR_error_string`, `ERR_error_string_n`, `ERR_lib_error_string`, `ERR_reason_error_string`; `ERR_func_error_string` deprecated.
- **Dependencies:** Registered error strings and error code format.
- **Integration role:** Logging and operator-visible diagnostics.
- **Risks:** `ERR_error_string` static buffer path is not thread-safe; prefer `_n`.

### `sources/security/openssl/doc/man3/ERR_get_error.pod`
- **Purpose:** Read/peek error queue entries, with optional metadata (file/line/func/data).
- **Important symbols/config:** `ERR_get_error`, `ERR_peek_*`, `ERR_get_error_all`, deprecated `_line_data` variants.
- **Dependencies:** Thread-local queue entries, flags like `ERR_TXT_STRING`.
- **Integration role:** Canonical error retrieval for robust diagnostics.
- **Risks:** Pointer lifetimes tied to queue slots; do not free returned pointers; deprecations can produce confusing behavior if older APIs used.

### `sources/security/openssl/doc/man3/ERR_load_crypto_strings.pod`
- **Purpose:** Historical manual loading/freeing of error string tables.
- **Important symbols/config:** `ERR_load_crypto_strings`, `SSL_load_error_strings`, `ERR_free_strings`.
- **Dependencies:** Old initialization model.
- **Integration role:** Legacy startup/shutdown routines.
- **Risks:** Deprecated since 1.1.0; modern init APIs auto-handle this.

### `sources/security/openssl/doc/man3/ERR_load_strings.pod`
- **Purpose:** Register custom library error strings and pack error codes.
- **Important symbols/config:** `ERR_load_strings`, `ERR_get_next_error_library`, `ERR_PACK`.
- **Dependencies:** Custom library numbering and `ERR_STRING_DATA` arrays.
- **Integration role:** Extensible error taxonomy for non-core components/providers/apps.
- **Risks:** Must terminate table with `{0,0}`; collisions/poor reason-code discipline degrade diagnostics.

### `sources/security/openssl/doc/man3/ERR_new.pod`
- **Purpose:** Low-level primitives to construct error records.
- **Important symbols/config:** `ERR_new`, `ERR_set_debug`, `ERR_set_error`, `ERR_vset_error`.
- **Dependencies:** library IDs, reason codes, optional dynamic library number allocation.
- **Integration role:** Foundation under higher-level macros like `ERR_raise`.
- **Risks:** `ERR_set_debug` stores pointers, not copies; caller must provide stable string storage.

### `sources/security/openssl/doc/man3/ERR_print_errors.pod`
- **Purpose:** Dump and clear queued OpenSSL errors to BIO/FILE/callback.
- **Important symbols/config:** `ERR_print_errors`, `_fp`, `_cb`.
- **Dependencies:** Error queue content and registered string tables.
- **Integration role:** Standard “flush diagnostics” utility.
- **Risks:** Consumes the queue; later handlers lose those errors.

### `sources/security/openssl/doc/man3/ERR_put_error.pod`
- **Purpose:** Record errors (`ERR_raise*`) and append contextual text.
- **Important symbols/config:** `ERR_raise`, `ERR_raise_data`, deprecated `ERR_put_error`, `ERR_add_error_*`.
- **Dependencies:** library/reason code schemes, optional custom libraries via `ERR_get_next_error_library`.
- **Integration role:** Main error production path across OpenSSL and extensions.
- **Risks:** Legacy/deprecated API mix; total appended text per error limited (4096 chars), with spill behavior.

### `sources/security/openssl/doc/man3/ERR_set_mark.pod`
- **Purpose:** Mark/pop/count stack positions in error queue.
- **Important symbols/config:** `ERR_set_mark`, `ERR_pop_to_mark`, `ERR_clear_last_mark`, `ERR_count_to_mark`, `ERR_pop`.
- **Dependencies:** Thread-local error stack.
- **Integration role:** Scoped error handling where probe errors should be discarded selectively.
- **Risks:** If no mark exists, `pop_to_mark` clears whole stack; misuse can remove unrelated errors.

### `sources/security/openssl/doc/man3/EVP_ASYM_CIPHER_free.pod`
- **Purpose:** Manage fetched `EVP_ASYM_CIPHER` algorithm objects.
- **Important symbols/config:** `EVP_ASYM_CIPHER_fetch/free/up_ref/is_a`, provider/name iteration, gettable/settable ctx params.
- **Dependencies:** Provider-based fetching (`OSSL_LIB_CTX`, property query), `OSSL_PARAM`.
- **Integration role:** Modern asymmetric cipher algorithm discovery/introspection.
- **Risks:** Must free fetched objects; name aliases can confuse strict name checks unless `is_a`/names iteration is used.

### `sources/security/openssl/doc/man3/EVP_BytesToKey.pod`
- **Purpose:** Derive key+IV from password-like input using digest iteration.
- **Important symbols/config:** `EVP_BytesToKey(type, md, salt, data, count, key, iv)`; PKCS#5 v1.5-compat behavior when constrained.
- **Dependencies:** `EVP_CIPHER`, `EVP_MD`, 8-byte salt convention.
- **Integration role:** Legacy password-to-key bridge for older encrypted formats.
- **Risks:** Non-modern KDF; docs recommend PBKDF2 for new systems.

### `sources/security/openssl/doc/man3/EVP_CIPHER_CTX_get_app_data.pod`
- **Purpose:** Attach/retrieve application-owned opaque pointer on `EVP_CIPHER_CTX`.
- **Important symbols/config:** `EVP_CIPHER_CTX_set_app_data`, `EVP_CIPHER_CTX_get_app_data`.
- **Dependencies:** `EVP_CIPHER_CTX`.
- **Integration role:** App-level context association without external maps.
- **Risks:** Pointer lifecycle is application responsibility; stale pointer hazards if backing object outlives assumptions.

### `sources/security/openssl/doc/man3/EVP_CIPHER_CTX_get_cipher_data.pod`
- **Purpose:** Access/replace internal cipher-specific data pointer in `EVP_CIPHER_CTX`.
- **Important symbols/config:** `EVP_CIPHER_CTX_get_cipher_data`, `EVP_CIPHER_CTX_set_cipher_data` (returns old pointer).
- **Dependencies:** Cipher implementation internals, `OPENSSL_free` for replaced old data if needed.
- **Integration role:** Low-level customization/interop hook.
- **Risks:** Replacing internals can break invariants; manual free responsibilities after replacement are easy to mishandle.

### `sources/security/openssl/doc/man3/EVP_CIPHER_CTX_get_original_iv.pod`
- **Purpose:** Retrieve original and updated IV state from cipher context; documents deprecated direct IV pointer accessors.
- **Important symbols/config:** `EVP_CIPHER_CTX_get_original_iv`, `EVP_CIPHER_CTX_get_updated_iv`; deprecated `EVP_CIPHER_CTX_iv*`.
- **Dependencies:** IV length via `EVP_CIPHER_CTX_get_iv_length`.
- **Integration role:** Safe IV inspection for diagnostics/protocol glue in stateful modes.
- **Risks:** Buffer-too-small returns error with no copy; deprecated pointer APIs are less safe and should be avoided.

