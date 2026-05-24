# Research: sources/security/openssl/doc/man3/ASN1_BIT_STRING_get_length.pod

Source group: `group-026986-9838b667a5a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/doc/man3/ADMISSIONS.pod`
- **Purpose:** Documents accessor/mutator API for Common PKI admission-related ASN.1 structures (`ADMISSION_SYNTAX`, `ADMISSIONS`, `NAMING_AUTHORITY`, `PROFESSION_INFO`).
- **Important symbols/config:** `*_get0_*` returns internal pointers; `*_set0_*` transfers ownership and replaces existing field values.
- **Dependencies:** ASN.1 core types (`ASN1_OBJECT`, `ASN1_STRING`, `GENERAL_NAME`, stacks), plus `d2i_X509(3)`, `X509_dup(3)`, `DEFINE_STACK_OF(3)`.
- **Integration role:** Used when parsing/building certificate extensions carrying profession/admission metadata.
- **Risks:** Ownership misuse (freeing `get0` pointers, double-free after `set0`); doc has some naming inconsistencies/typos (`get0_get0`), so trust headers/manpage cross-check.
- **Study notes:** Treat these objects as opaque; understand Common PKI schema semantics externally.

## `sources/security/openssl/doc/man3/ASN1_BIT_STRING_get_length.pod`
- **Purpose:** Describes BIT STRING manipulation/validation API, including newer safe APIs.
- **Important symbols/config:** `ASN1_BIT_STRING_get_length`, `ASN1_BIT_STRING_set1` (added in 4.0); deprecated in 4.1: `ASN1_BIT_STRING_set`, name/asc helpers.
- **Dependencies:** `<openssl/asn1.h>`, DER unused-bit rules, `OPENSSL_API_COMPAT` for deprecation visibility.
- **Integration role:** Bitfield handling for cert flags/extension internals with strict DER correctness.
- **Risks:** Incorrect `unused_bits` or nonzero padded bits breaks encoding validity; deprecated legacy calls may silently remain in old code.
- **Study notes:** Prefer `set1/get_length`; treat `set_bit/get_bit` bit numbering as LSB-first from bit 0.

## `sources/security/openssl/doc/man3/ASN1_BIT_STRING_new.pod`
- **Purpose:** Alloc/free primitives for `ASN1_BIT_STRING`.
- **Important symbols/config:** `ASN1_BIT_STRING_new`, `ASN1_BIT_STRING_free`.
- **Dependencies:** `<openssl/asn1.h>`.
- **Integration role:** Base allocation used before filling BIT STRING content (or indirectly in higher-level structs).
- **Risks:** Null handling is safe on free; allocation failure must be checked.
- **Study notes:** Prefer high-level setters after allocation (`set1`, etc.) instead of manual internals.

## `sources/security/openssl/doc/man3/ASN1_EXTERN_FUNCS.pod`
- **Purpose:** Defines callback interface for externally implemented ASN.1 templates via `IMPLEMENT_EXTERN_ASN1`.
- **Important symbols/config:** `ASN1_EXTERN_FUNCS` fields (`asn1_ex_new`, `asn1_ex_d2i[_ex]`, `asn1_ex_i2d`, print, free/clear), `*_ex` variants with `OSSL_LIB_CTX`/`propq`.
- **Dependencies:** `<openssl/asn1t.h>`, `ASN1_ITEM`, algorithm fetching (`crypto(7)`).
- **Integration role:** Lets custom object types plug into OpenSSL ASN.1 machinery without macro-defined field templates.
- **Risks:** Callback contract errors (return codes, pointer advancement, tag/class handling) can corrupt decode/encode flow.
- **Study notes:** In 3.0+, `_ex` callbacks are preferred when provider/fetch context matters.

## `sources/security/openssl/doc/man3/ASN1_INTEGER_get_int64.pod`
- **Purpose:** Conversion utilities between ASN.1 INTEGER/ENUMERATED and C ints/BIGNUM.
- **Important symbols/config:** `*_get_int64`, `*_set_int64`, `*_get_uint64`, BN conversion functions; legacy `*_get()` is ambiguous.
- **Dependencies:** `<openssl/asn1.h>`, `<openssl/bn.h>` (implicitly for BIGNUM paths).
- **Integration role:** Safe numeric extraction for cert versions, serial-like small ints, and large-int interoperability.
- **Risks:** Overflow/sign issues when forcing arbitrary-size ASN.1 into fixed C types; legacy `get()` error ambiguity.
- **Study notes:** New code should avoid `ASN1_INTEGER_get` / `ASN1_ENUMERATED_get`.

## `sources/security/openssl/doc/man3/ASN1_INTEGER_new.pod`
- **Purpose:** Alloc/free for `ASN1_INTEGER`.
- **Important symbols/config:** `ASN1_INTEGER_new`, `ASN1_INTEGER_free`.
- **Dependencies:** `<openssl/asn1.h>`.
- **Integration role:** Foundation for integer-bearing ASN.1 objects.
- **Risks:** Check allocation failure.
- **Study notes:** Follow with typed setters (`set_int64`, `set_uint64`) rather than raw string handling.

## `sources/security/openssl/doc/man3/ASN1_ITEM_lookup.pod`
- **Purpose:** Runtime lookup/enumeration of built-in ASN.1 item templates.
- **Important symbols/config:** `ASN1_ITEM_lookup(name)`, `ASN1_ITEM_get(index)`.
- **Dependencies:** `<openssl/asn1.h>`.
- **Integration role:** Reflection-like access for generic ASN.1 tooling.
- **Risks:** Name/index mismatches return NULL; out-of-range index handling required.
- **Study notes:** Useful for dynamic frameworks or debugging template registry.

## `sources/security/openssl/doc/man3/ASN1_OBJECT_new.pod`
- **Purpose:** Describes `ASN1_OBJECT_free` and deprecated `ASN1_OBJECT_new`.
- **Important symbols/config:** `ASN1_OBJECT_new()` deprecated since 4.0 and always returns NULL.
- **Dependencies:** `<openssl/asn1.h>`, OID utilities (`OBJ_*` family).
- **Integration role:** Clarifies migration away from direct ASN1_OBJECT allocation.
- **Risks:** Legacy code assuming alloc success now hard-fails logically.
- **Study notes:** Use object utility APIs (`OBJ_nid2obj`, etc.) instead of manual alloc.

## `sources/security/openssl/doc/man3/ASN1_STRING_TABLE_add.pod`
- **Purpose:** Manage per-NID ASN.1 string constraints/metadata table.
- **Important symbols/config:** `ASN1_STRING_TABLE_add/get/cleanup`, fields include min/max size, mask, flags.
- **Dependencies:** `<openssl/asn1.h>`, NIDs/object database.
- **Integration role:** Allows local override/extension of string validation behavior.
- **Risks:** Global mutable config can affect validation across process; cleanup lifecycle matters.
- **Study notes:** Local table is searched before standard table.

## `sources/security/openssl/doc/man3/ASN1_STRING_length.pod`
- **Purpose:** Core utilities for generic ASN1 string-like types.
- **Important symbols/config:** `ASN1_STRING_length`, `get0_data`, `dup`, `cmp`, `set`, `type`, `to_UTF8`.
- **Dependencies:** `<openssl/asn1.h>`.
- **Integration role:** Shared path for many ASN.1 primitive/CHOICE string wrappers.
- **Risks:** `get0_data` may contain embedded NUL and not be NUL-terminated; must not modify/free.
- **Study notes:** Do not use these on INTEGER/ENUMERATED; use dedicated numeric APIs.

## `sources/security/openssl/doc/man3/ASN1_STRING_new.pod`
- **Purpose:** Allocation API for generic ASN1 strings.
- **Important symbols/config:** `ASN1_STRING_new`, `ASN1_STRING_type_new`, `ASN1_STRING_free`.
- **Dependencies:** `<openssl/asn1.h>`.
- **Integration role:** Base allocator for many string subtype constructors.
- **Risks:** `ASN1_STRING_new` type is undefined until set.
- **Study notes:** Prefer `type_new` when exact ASN.1 string type is known.

## `sources/security/openssl/doc/man3/ASN1_STRING_print_ex.pod`
- **Purpose:** String rendering/escaping APIs for ASN.1 textual output.
- **Important symbols/config:** `ASN1_STRING_print_ex`, `ASN1_STRING_print_ex_fp`, deprecated `ASN1_STRING_print`, `ASN1_tag2str`, many `ASN1_STRFLGS_*`.
- **Dependencies:** `<openssl/asn1.h>`, BIO/FILE output.
- **Integration role:** DN/attribute/debug printing with RFC2253-style escaping and UTF-8 handling.
- **Risks:** Wrong flags can misrender UTF-8 or escape semantics; deprecated print may lose fidelity.
- **Study notes:** RFC2253 preset is the usual baseline.

## `sources/security/openssl/doc/man3/ASN1_TIME_set.pod`
- **Purpose:** Full ASN.1 time creation, parsing, normalization, compare, print, conversion utilities.
- **Important symbols/config:** `ASN1_TIME_set/adj/check/print/to_tm/diff/compare`; strict parser `ASN1_TIME_set_string_X509`; output flags `ASN1_DTFLGS_*`.
- **Dependencies:** ASN1 string internals, RFC5280 time rules, BIO for printing.
- **Integration role:** Certificate validity parsing/formatting and time math.
- **Risks:** UTCTIME year window (1950–2049), timezone assumptions, normalization required for consistent GMT output.
- **Study notes:** Prefer `ASN1_TIME_*` APIs over UTCTIME/GENERALIZEDTIME-specific ones for general cert logic.

## `sources/security/openssl/doc/man3/ASN1_TYPE_get.pod`
- **Purpose:** Manipulates `ASN1_TYPE` (ANY-like container), including pack/unpack helpers.
- **Important symbols/config:** `ASN1_TYPE_get/set/set1/cmp`, `ASN1_TYPE_pack_sequence`, `ASN1_TYPE_unpack_sequence`.
- **Dependencies:** `<openssl/asn1.h>`, ASN1 item templates.
- **Integration role:** Generic container interop when schema is dynamic or wrapped.
- **Risks:** `set` takes ownership-like direct pointer use; BOOLEAN/object/string semantics depend on `type`; encoding-equivalent values may compare nonzero.
- **Study notes:** Handle NULL-vs-absent semantics explicitly in OPTIONAL-field logic.

## `sources/security/openssl/doc/man3/ASN1_aux_cb.pod`
- **Purpose:** Auxiliary ASN.1 metadata/callback hooks for template lifecycle events.
- **Important symbols/config:** `ASN1_AUX`, flags (`REFCOUNT`, `ENCODING`, `CONST_CB`), callback ops (`ASN1_OP_NEW_*`, `D2I_*`, `I2D_*`, `PRINT_*`, `GET0_LIBCTX/PROPQ`, etc.).
- **Dependencies:** `<openssl/asn1t.h>`, template macros (`ASN1_SEQUENCE_*`).
- **Integration role:** Advanced customization for allocation, encoding caching, streaming hooks, duplication, provider context propagation.
- **Risks:** Wrong callback return semantics (special value `2` in some ops) can break lifecycle; offset fields require exact struct layout.
- **Study notes:** Essential for nontrivial ASN.1 object internals and provider-aware objects.

## `sources/security/openssl/doc/man3/ASN1_generate_nconf.pod`
- **Purpose:** Declarative generation of ASN.1 values from config-like strings.
- **Important symbols/config:** `ASN1_generate_nconf`, `ASN1_generate_v3`; grammar `[modifiers,]TYPE[:value]`; modifiers like `EXPLICIT`, `IMPLICIT`, `FORMAT`, wrappers.
- **Dependencies:** `<openssl/asn1.h>`, `CONF`, `X509V3_CTX`.
- **Integration role:** Useful in config-driven cert/ext tooling and tests.
- **Risks:** Mis-specified types/tags can generate syntactically valid but semantically wrong DER.
- **Study notes:** Powerful but easy to misuse; validate outputs against expected ASN.1 schema.

## `sources/security/openssl/doc/man3/ASN1_item_d2i_bio.pod`
- **Purpose:** Generic DER encode/decode APIs using ASN.1 item templates.
- **Important symbols/config:** `ASN1_item_d2i[_ex]`, `_bio_ex`, `_fp_ex`, `ASN1_item_i2d_mem_bio`, `ASN1_item_pack/unpack[_ex]`.
- **Dependencies:** `<openssl/asn1.h>`, BIO/FILE, `OSSL_LIB_CTX` + `propq` for fetch.
- **Integration role:** Backbone of template-based serialization across X.509/CMS/etc.
- **Risks:** Reuse semantics (`*pval`) and pointer advancement must be respected; pack may clear previous `ASN1_STRING` internals on failure paths.
- **Study notes:** `_ex` variants are required where provider selection matters.

## `sources/security/openssl/doc/man3/ASN1_item_new.pod`
- **Purpose:** Template-driven ASN.1 value allocation.
- **Important symbols/config:** `ASN1_item_new`, `ASN1_item_new_ex`.
- **Dependencies:** `<openssl/asn1.h>`, `OSSL_LIB_CTX` fetch context in `_ex`.
- **Integration role:** Generic object factory used by custom/template code.
- **Risks:** Null returns need handling; algorithm-fetch side effects possible.
- **Study notes:** Prefer `_new_ex` when running in non-default libctx.

## `sources/security/openssl/doc/man3/ASN1_item_sign.pod`
- **Purpose:** Signs/verifies DER form of ASN.1 item-typed data structures.
- **Important symbols/config:** `ASN1_item_sign[_ex|_ctx]`, `ASN1_item_verify[_ex|_ctx]`, dual `X509_ALGOR` outputs, optional `id`, libctx/propq.
- **Dependencies:** `<openssl/x509.h>`, EVP key/digest stack, ASN.1 item templates.
- **Integration role:** Shared mechanism behind X.509/CSR/CRL signature fields.
- **Risks:** Caller must pre-allocate signature/algor containers; mismatched algorithm fields can break interoperability.
- **Study notes:** `_ctx` path gives full digest context control; `_ex` needed for provider-scoped fetch.

## `sources/security/openssl/doc/man3/ASYNC_WAIT_CTX_new.pod`
- **Purpose:** Manages async wait context (fds/callback/status) for paused jobs.
- **Important symbols/config:** `ASYNC_WAIT_CTX_*`, status constants (`UNSUPPORTED/ERR/OK/EAGAIN`), fd registration with key+cleanup.
- **Dependencies:** `<openssl/async.h>`, `ASYNC_start_job` ecosystem.
- **Integration role:** Bridges provider/job async readiness into app event loops (poll/select/callback).
- **Risks:** One wait ctx should map to one active job at a time; cleanup callback is not called by `clear_fd`; callback must be tiny/nonblocking.
- **Study notes:** Supports both fd-driven and callback-driven resumption paths.

## `sources/security/openssl/doc/man3/ASYNC_start_job.pod`
- **Purpose:** Core cooperative async job lifecycle API.
- **Important symbols/config:** `ASYNC_start_job`, `ASYNC_pause_job`, `ASYNC_get_current_job`, init/cleanup thread pool, pause blocking helpers, capability check, custom stack allocators.
- **Dependencies:** `<openssl/async.h>`, per-thread job pool.
- **Integration role:** Enables pause/resume workflow around long/async crypto operations.
- **Risks:** Restart must occur on same thread; outstanding jobs during thread cleanup leak; deadlocks possible without `ASYNC_block_pause`.
- **Study notes:** `ASYNC_PAUSE`/`ASYNC_FINISH` state machine is central; integrate with wait ctx polling/callback.

## `sources/security/openssl/doc/man3/BF_encrypt.pod`
- **Purpose:** Legacy Blowfish low-level APIs (all deprecated).
- **Important symbols/config:** `BF_*` set key/modes/low-level block ops; deprecated since 3.0.
- **Dependencies:** `<openssl/blowfish.h>`, legacy cipher mode usage.
- **Integration role:** Historical compatibility only.
- **Risks:** Deprecated crypto primitive + low-level APIs; endian-sensitive low-level calls (`BF_encrypt/decrypt`) are error-prone.
- **Study notes:** Migrate to EVP cipher APIs.

## `sources/security/openssl/doc/man3/BIO_ADDR.pod`
- **Purpose:** Generic socket address wrapper API (`AF_INET/AF_INET6/AF_UNIX`).
- **Important symbols/config:** create/copy/dup/free/clear; raw make/address/port; hostname/service/path string helpers.
- **Dependencies:** `<openssl/bio.h>`, platform socket families.
- **Integration role:** Normalized address object across connect/accept/lookup APIs.
- **Risks:** Network-byte-order handling and AF_UNIX length semantics can be mishandled.
- **Study notes:** String-returning helpers allocate; must `OPENSSL_free`.

## `sources/security/openssl/doc/man3/BIO_ADDRINFO.pod`
- **Purpose:** Address lookup result-chain abstraction.
- **Important symbols/config:** `BIO_lookup_ex`, `BIO_lookup`, iterators/getters for family/socktype/protocol/address.
- **Dependencies:** `<openssl/bio.h>`, platform `getaddrinfo`.
- **Integration role:** Host/service resolution feeding connect/listen setup.
- **Risks:** Protocol `0` may miss SCTP on Linux; handle chain iteration and free properly.
- **Study notes:** `AF_UNIX` uses host as path and ignores service.

## `sources/security/openssl/doc/man3/BIO_connect.pod`
- **Purpose:** Low-level socket creation/bind/connect/listen/accept wrappers.
- **Important symbols/config:** `BIO_socket`, `BIO_bind`, `BIO_connect`, `BIO_listen`, `BIO_accept_ex`, flags (`KEEPALIVE`, `NONBLOCK`, `NODELAY`, `REUSEADDR`, `V6_ONLY`, `TFO`).
- **Dependencies:** `<openssl/bio.h>`, underlying OS sockets.
- **Integration role:** Cross-platform transport setup used by higher BIO types.
- **Risks:** Option misuse (e.g., pre-4.14 Linux TFO caveat) can cause connect/handshake issues.
- **Study notes:** Errors propagate to OpenSSL error stack + `errno`.

## `sources/security/openssl/doc/man3/BIO_ctrl.pod`
- **Purpose:** Generic BIO control/misc state APIs and common macros.
- **Important symbols/config:** `BIO_ctrl` family; reset/seek/tell/flush/eof/pending; connection mode/tfo and KTLS query helpers.
- **Dependencies:** `<openssl/bio.h>`, BIO-specific ctrl implementations.
- **Integration role:** Shared control plane used by all BIO kinds.
- **Risks:** Ambiguous return values (`0` means many things depending on BIO/cmd); ctrl pass-through in filter chains may have surprising effects.
- **Study notes:** Retry-aware handling for `BIO_flush` on nonblocking chains is required.

## `sources/security/openssl/doc/man3/BIO_f_base64.pod`
- **Purpose:** Base64 filter BIO for stream encode/decode.
- **Important symbols/config:** `BIO_f_base64`, flag `BIO_FLAGS_BASE64_NO_NL`.
- **Dependencies:** `<openssl/bio.h>`, `<openssl/evp.h>`.
- **Integration role:** PEM-like or transport encoding stage in BIO chains.
- **Risks:** Heuristic line handling and soft `-` end marker can produce unexpected decode boundaries.
- **Study notes:** Must `BIO_flush` on write to emit final block.

## `sources/security/openssl/doc/man3/BIO_f_buffer.pod`
- **Purpose:** Read/write buffering filter BIO.
- **Important symbols/config:** `BIO_f_buffer`, buffer size setters, line count/read-data macros.
- **Dependencies:** `<openssl/bio.h>`.
- **Integration role:** Adds efficient buffering and `BIO_gets` capability over non-supporting BIOs.
- **Risks:** Multiple buffer BIOs in a chain can force undesirable full reads; forgetting flush loses pending output.
- **Study notes:** Minimum buffer is `DEFAULT_BUFFER_SIZE` (currently 4096).

## `sources/security/openssl/doc/man3/BIO_f_cipher.pod`
- **Purpose:** Cipher filter BIO wrapper over EVP cipher operations.
- **Important symbols/config:** `BIO_f_cipher`, `BIO_set_cipher`, `BIO_get_cipher_status`, `BIO_get_cipher_ctx`.
- **Dependencies:** `<openssl/bio.h>`, `<openssl/evp.h>`.
- **Integration role:** Inline encrypt/decrypt stage in stream chains.
- **Risks:** Must flush final encryption block; decrypt EOF vs failure both may yield zero read, so check status explicitly.
- **Study notes:** Fixed update buffer can be problematic for non-streaming ciphers (e.g., AES-WRAP).

## `sources/security/openssl/doc/man3/BIO_f_md.pod`
- **Purpose:** Message-digest filter BIO.
- **Important symbols/config:** `BIO_f_md`, `BIO_set_md`, `BIO_get_md`, `BIO_get_md_ctx`.
- **Dependencies:** `<openssl/bio.h>`, `<openssl/evp.h>`.
- **Integration role:** Hash/signature pre-processing in chained I/O flows.
- **Risks:** Nonstandard `BIO_gets` semantics (returns digest); must reset/reinit after retrieval.
- **Study notes:** Exposed internal `EVP_MD_CTX` lets advanced signing/verify finalization.

## `sources/security/openssl/doc/man3/BIO_f_null.pod`
- **Purpose:** No-op pass-through filter BIO.
- **Important symbols/config:** `BIO_f_null`.
- **Dependencies:** `<openssl/bio.h>`.
- **Integration role:** Placeholder/testing chain component.
- **Risks:** Minimal; mostly pointless unless used for abstraction uniformity.
- **Study notes:** Behavior equivalent to absence of filter.

## `sources/security/openssl/doc/man3/BIO_f_prefix.pod`
- **Purpose:** Text-output filter adding per-line prefix and indentation.
- **Important symbols/config:** `BIO_f_prefix`, `BIO_set_prefix`, `BIO_set_indent`, `BIO_get_indent`.
- **Dependencies:** `<openssl/bio.h>`.
- **Integration role:** Structured textual logging/pretty output in BIO-based emitters.
- **Risks:** Doc typo in description (`BIO_f_cipher()` mentions prefix method); rely on symbol names.
- **Study notes:** Prefix is copied internally; negative indent rejected.

## `sources/security/openssl/doc/man3/BIO_f_readbuffer.pod`
- **Purpose:** Read-only buffering BIO adding `tell/seek` behavior over non-seekable readers.
- **Important symbols/config:** `BIO_f_readbuffer`; supports `BIO_gets`; no writes.
- **Dependencies:** `<openssl/bio.h>`.
- **Integration role:** Enables partial rewind within already-buffered input (e.g., parsing frontends on stdin).
- **Risks:** `BIO_seek` only works inside cached portion; buffer can grow to whole input.
- **Study notes:** `BIO_reset` does not clear cached data.

## `sources/security/openssl/doc/man3/BIO_f_ssl.pod`
- **Purpose:** SSL/TLS filter BIO integrating SSL object into BIO chains.
- **Important symbols/config:** `BIO_f_ssl`, `BIO_set/get_ssl`, handshake helper, constructors (`BIO_new_ssl[_connect]`), renegotiation controls.
- **Dependencies:** `<openssl/bio.h>`, `<openssl/ssl.h>`.
- **Integration role:** High-level TLS wrapping around transport BIOs.
- **Risks:** Retry semantics can surprise on blocking transports unless `SSL_AUTO_RETRY` set; session-copy unsupported for QUIC SSL objects.
- **Study notes:** `BIO_do_handshake` can be used to decouple handshake from application data I/O.

## `sources/security/openssl/doc/man3/BIO_find_type.pod`
- **Purpose:** Traversal helpers for BIO chains by type and next pointer.
- **Important symbols/config:** `BIO_find_type`, `BIO_next`, `BIO_method_type`; general type masks (`FILTER`, `SOURCE_SINK`, `DESCRIPTOR`).
- **Dependencies:** `<openssl/bio.h>`.
- **Integration role:** Chain introspection and selective manipulation.
- **Risks:** `BIO_TYPE_NONE` intentionally never matches.
- **Study notes:** Combine `BIO_find_type` + `BIO_next` to iterate all of a class.

## `sources/security/openssl/doc/man3/BIO_get_data.pod`
- **Purpose:** Internal state accessors for custom BIO implementations.
- **Important symbols/config:** `BIO_set/get_data`, `BIO_set/get_init`, `BIO_set/get_shutdown`.
- **Dependencies:** `<openssl/bio.h>`, custom `BIO_METHOD` logic.
- **Integration role:** Stores private implementation state and lifecycle flags.
- **Risks:** Using these on non-custom BIOs can corrupt internal invariants.
- **Study notes:** Primarily for custom BIO authors; not general application API.

## `sources/security/openssl/doc/man3/BIO_get_ex_new_index.pod`
- **Purpose:** Generic ex_data/app_data attachment API across many OpenSSL object types.
- **Important symbols/config:** `TYPE_get_ex_new_index`, `TYPE_set/get_ex_data`, `TYPE_set/get_app_data` (index 0 convention); key-type-specific deprecations (DH/DSA/RSA/EC_KEY).
- **Dependencies:** `CRYPTO_*_ex_data` framework.
- **Integration role:** Application-side metadata association with OpenSSL objects.
- **Risks:** Incorrect lifecycle/dup/free hooks can leak or dangle pointers.
- **Study notes:** For key objects, migrate to `EVP_PKEY_*_ex_data`.

## `sources/security/openssl/doc/man3/BIO_get_rpoll_descriptor.pod`
- **Purpose:** Exposes poll descriptors for readiness integration.
- **Important symbols/config:** `BIO_get_rpoll_descriptor`, `BIO_get_wpoll_descriptor`, `BIO_POLL_DESCRIPTOR` with tagged `type` union.
- **Dependencies:** `<openssl/bio.h>`, event loop/polling APIs.
- **Integration role:** Bridges BIO readiness into `select`/`poll`-like systems and non-FD custom polling.
- **Risks:** Success with `TYPE_NONE` means non-pollable, not failure; caller must branch on descriptor type.
- **Study notes:** Added in 3.2, relevant for modern async/event-driven TLS (including QUIC adjacencies).

## `sources/security/openssl/doc/man3/BIO_meth_new.pod`
- **Purpose:** Constructs/customizes `BIO_METHOD` for user-defined BIO types.
- **Important symbols/config:** setter/getter suite for read/write/ctrl/create/destroy/callback/sendmmsg/recvmmsg; `BIO_get_new_index`.
- **Dependencies:** `<openssl/bio.h>`.
- **Integration role:** Foundation for extending BIO subsystem.
- **Risks:** Mixing old/new read/write callback styles is unsafe; must set retry flags correctly; getter-based method reuse is explicitly unsafe.
- **Study notes:** Many `BIO_meth_get_*` accessors deprecated since 3.5.

## `sources/security/openssl/doc/man3/BIO_new.pod`
- **Purpose:** BIO allocation/refcount/free APIs.
- **Important symbols/config:** `BIO_new_ex`, `BIO_new`, `BIO_up_ref`, `BIO_free`, `BIO_free_all`, `BIO_vfree`.
- **Dependencies:** `<openssl/bio.h>`, optional `OSSL_LIB_CTX`.
- **Integration role:** Entry/exit points for all BIO chain lifecycle management.
- **Risks:** `BIO_free` on chain frees only one BIO (leak risk); close flags can close underlying resources.
- **Study notes:** Use `BIO_free_all` for chains; `_new_ex` for non-default libctx.

## `sources/security/openssl/doc/man3/BIO_new_CMS.pod`
- **Purpose:** Streaming CMS encoding filter chain.
- **Important symbols/config:** `BIO_new_CMS(out, cms)`, requires `CMS_STREAM` flag at CMS creation.
- **Dependencies:** `<openssl/cms.h>`, BIO chain operations.
- **Integration role:** Large-content CMS emit without full buffering.
- **Risks:** Must flush to finalize BER structure; no inverse streaming decode BIO.
- **Study notes:** For post-processing `out`, pop/free chain carefully.

## `sources/security/openssl/doc/man3/BIO_parse_hostserv.pod`
- **Purpose:** Parses `host:service` strings with ambiguity handling.
- **Important symbols/config:** `BIO_parse_hostserv`, priority enum (`BIO_PARSE_PRIO_HOST`/`SERV`), supports bracketed IPv6.
- **Dependencies:** `<openssl/bio.h>`.
- **Integration role:** Utility feeder for connect/accept setup parsing.
- **Risks:** Ambiguous no-colon strings depend on priority parameter.
- **Study notes:** Returned `host/service` strings are allocated and must be freed.

## `sources/security/openssl/doc/man3/BIO_printf.pod`
- **Purpose:** Formatted output helpers for BIO or bounded buffers.
- **Important symbols/config:** `BIO_printf`, `BIO_vprintf`, `BIO_snprintf`, `BIO_vsnprintf`.
- **Dependencies:** `<openssl/bio.h>`, stdarg conventions.
- **Integration role:** Unified formatting utility in BIO-centric code paths.
- **Risks:** `snprintf` variants return `-1` on truncation/error; caller must check.
- **Study notes:** Even on truncation, output is NUL-terminated when `n > 0`.

## `sources/security/openssl/doc/man3/BIO_push.pod`
- **Purpose:** Chain composition/decomposition helpers.
- **Important symbols/config:** `BIO_push`, `BIO_pop`, `BIO_set_next`.
- **Dependencies:** `<openssl/bio.h>`.
- **Integration role:** Core glue for layered BIO pipelines.
- **Risks:** Naming can mislead: `BIO_pop` removes a single BIO, not necessarily chain tail; control side effects may occur.
- **Study notes:** Track returned head pointers after push/pop operations.

## `sources/security/openssl/doc/man3/BIO_read.pod`
- **Purpose:** Core BIO I/O API surface (`*_ex` and legacy forms).
- **Important symbols/config:** `BIO_read_ex/write_ex`, `BIO_read/write`, `BIO_gets/get_line`, `BIO_puts`.
- **Dependencies:** `<openssl/bio.h>`.
- **Integration role:** Fundamental data path across all BIO types and chains.
- **Risks:** `0/-1` are not always fatal; nonblocking and retry semantics must be interpreted with `BIO_should_retry`.
- **Study notes:** `BIO_get_line` was added in 3.0 and differs from `BIO_gets` behavior guarantees.

## `sources/security/openssl/doc/man3/BIO_s_accept.pod`
- **Purpose:** Server-side accept BIO abstraction.
- **Important symbols/config:** `BIO_new_accept`, host/port setters, nonblocking/TFO/bind mode/ip family controls, `BIO_do_accept`.
- **Dependencies:** `<openssl/bio.h>`, socket stack, optional chained child BIOs via `BIO_set_accept_bios`.
- **Integration role:** Accept-loop endpoint in BIO-based servers, including TLS-wrapped accept chains.
- **Risks:** Must `BIO_pop` accepted connections to continue accepting; nonblocking accept requires handling `BIO_RR_ACCEPT`.
- **Study notes:** Bind mode flags (`NORMAL`, `REUSEADDR`, `REUSEADDR_IF_UNUSED`, `SOCK_TFO`) affect restart behavior.

## `sources/security/openssl/doc/man3/BIO_s_bio.pod`
- **Purpose:** In-memory BIO pair for bidirectional buffered endpoint simulation.
- **Important symbols/config:** pair create/destroy/shutdown, write guarantees/read requests, non-copying APIs (`BIO_nread0/nread`, `BIO_nwrite0/nwrite`).
- **Dependencies:** `<openssl/bio.h>`, often paired with SSL objects.
- **Integration role:** Decouples TLS engine I/O from transport/event loop.
- **Risks:** No internal locking (usually same thread); deadlock risk if write buffer not flushed before waiting.
- **Study notes:** Non-copying interface enables zero-copy patterns but requires strict consume/commit discipline.

## `sources/security/openssl/doc/man3/BIO_s_connect.pod`
- **Purpose:** Client-side connect BIO abstraction (stream and optional datagram).
- **Important symbols/config:** hostname/port/address/ip-family setters/getters, nonblocking mode, `BIO_do_connect`, socket type controls (`SOCK_STREAM`/`SOCK_DGRAM`), `BIO_get0_dgram_bio`.
- **Dependencies:** `<openssl/bio.h>`, address parsing/lookup, optionally `BIO_s_datagram`.
- **Integration role:** Common transport entrypoint for client BIO chains and SSL BIO wrappers.
- **Risks:** Hostname including `:port` overrides separately set port; nonblocking connect needs special retry handling (`BIO_RR_CONNECT`).
- **Study notes:** In 3.2+, datagram mode delegates reads/writes to internal datagram BIO.

## `sources/security/openssl/doc/man3/BIO_s_core.pod`
- **Purpose:** Wraps provider-facing `OSSL_CORE_BIO` handles into usable BIO objects.
- **Important symbols/config:** `BIO_s_core`, `BIO_new_from_core_bio(libctx, corebio)`, `BIO_set_data`.
- **Dependencies:** `<openssl/bio.h>`, provider-side libctx created via `OSSL_LIB_CTX_new_from_dispatch`.
- **Integration role:** Provider-to-libcrypto I/O bridge.
- **Risks:** Wrong libctx type causes construction failure; misuse outside provider flow is unlikely to work.
- **Study notes:** Convenience helper sets both method and underlying core handle.

## `sources/security/openssl/doc/man3/BIO_s_datagram.pod`
- **Purpose:** Datagram-semantics network BIO (UDP-like), suitable for DTLS/QUIC.
- **Important symbols/config:** `BIO_s_datagram`, `BIO_new_dgram`, peer controls, timeout/MTU controls, poll-like behavior, `sendmmsg/recvmmsg` support.
- **Dependencies:** `<openssl/bio.h>`, datagram-capable sockets.
- **Integration role:** Transport BIO for packet-oriented secure protocols.
- **Risks:** Using `BIO_read`/`BIO_write` on unconnected socket is hazardous (peer can be implicitly rewritten by reads); use stateless `sendmmsg/recvmmsg` when possible.
- **Study notes:** Many ctrl codes tune PMTU/DF/peek/timeout behavior; understand connected-vs-unconnected semantics first.

