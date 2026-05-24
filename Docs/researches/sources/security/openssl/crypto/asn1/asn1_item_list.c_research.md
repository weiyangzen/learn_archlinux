# Research: sources/security/openssl/crypto/asn1/asn1_item_list.c

Source group: `group-026818-9e6722740263`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/asn1/a_bitstr.c`
- **Purpose:** Encode/decode and manipulate ASN.1 `BIT STRING` values, including strict unused-bit validation.
- **Important symbols/config:** `ossl_i2c_ASN1_BIT_STRING`, `ossl_c2i_ASN1_BIT_STRING`, `ASN1_BIT_STRING_set_bit/get_bit/check`, `ASN1_BIT_STRING_get_length`, `ASN1_BIT_STRING_set1`, `ASN1_STRING_FLAG_BITS_LEFT`, `ossl_asn1_bit_string_set_unused_bits`.
- **Dependencies:** Core ASN.1 string helpers (`ASN1_STRING_set/set0`), OpenSSL allocators, error stack (`ERR_raise`), `asn1_local.h`.
- **Integration role:** Primitive BIT STRING codec used by higher-level object decode/verify/sign paths.
- **Risks:** Unused-bit state can be stale if flags are manually altered; malformed last-byte padding must be rejected; length/int conversions guarded but still a key attack surface.
- **Study notes:** Good reference for “DER canonical trailing-bit clearing” and API-level strict setters (`set1/get_length`) added beyond legacy APIs.

### `sources/security/openssl/crypto/asn1/a_d2i_fp.c`
- **Purpose:** Read DER/BER from `BIO`/`FILE` and decode ASN.1 items; includes robust streaming read helper.
- **Important symbols/config:** `ASN1_d2i_bio/fp`, `ASN1_item_d2i_bio_ex/fp_ex`, `asn1_d2i_read_bio`, chunk growth (`ASN1_CHUNK_INITIAL_SIZE`), indefinite-length handling with `eos`.
- **Dependencies:** `BIO`, `BUF_MEM`, `ASN1_get_object`, `ASN1_item_d2i_ex`, error mark/pop (`ERR_set_mark`).
- **Integration role:** Entry point for deserializing certs/PKCS/CMS objects from I/O.
- **Risks:** Large-length handling is subtle; correctness depends on overflow checks and EOF detection in chunked reads.
- **Study notes:** `asn1_d2i_read_bio` is central to defensive parsing; review its tag/length prefetch logic for fuzzing.

### `sources/security/openssl/crypto/asn1/a_digest.c`
- **Purpose:** Compute digest over DER-encoded ASN.1 values.
- **Important symbols/config:** Deprecated `ASN1_digest`, modern `ossl_asn1_item_digest_ex`, `ASN1_item_digest`.
- **Dependencies:** `ASN1_item_i2d`, `EVP_Digest`, provider-aware `EVP_MD_fetch` when digest is legacy.
- **Integration role:** Shared utility for object fingerprinting and signature-related prep.
- **Risks:** Two-pass encode allocates full DER in memory; fetch/legacy-provider mismatch can fail unexpectedly.
- **Study notes:** Shows migration pattern from fixed digest methods to provider-backed fetch.

### `sources/security/openssl/crypto/asn1/a_dup.c`
- **Purpose:** Duplicate ASN.1 objects via encode/decode round-trip.
- **Important symbols/config:** `ASN1_dup` (legacy), `ASN1_item_dup`, auxiliary callbacks `ASN1_OP_DUP_PRE/POST`, `ASN1_OP_GET0_LIBCTX/PROPQ`.
- **Dependencies:** `ASN1_item_i2d`, `ASN1_item_d2i_ex`, `ASN1_AUX` callback model.
- **Integration role:** Generic deep-copy path used when direct structural clone is unavailable.
- **Risks:** Round-trip duplication may normalize/transform encodings; callback failures raise `ASN1_R_AUX_ERROR`.
- **Study notes:** Important for objects carrying libctx/propq metadata through duplication.

### `sources/security/openssl/crypto/asn1/a_gentm.c`
- **Purpose:** `GENERALIZEDTIME` validation, set/adjust, and printing wrappers.
- **Important symbols/config:** `ASN1_GENERALIZEDTIME_check/set_string/set/adj/print`, wrapper to `ossl_asn1_time_to_tm`.
- **Dependencies:** Shared time core (`a_time.c`), `OPENSSL_gmtime`, `OPENSSL_gmtime_adj`, `ossl_asn1_time_from_tm`.
- **Integration role:** Type-specific façade around common ASN.1 time engine.
- **Risks:** Depends on strict type field (`V_ASN1_GENERALIZEDTIME`) and canonical string parse.
- **Study notes:** Minimal file; real parsing logic lives in `a_time.c`.

### `sources/security/openssl/crypto/asn1/a_i2d_fp.c`
- **Purpose:** Serialize ASN.1 structures to `BIO`/`FILE`.
- **Important symbols/config:** `ASN1_i2d_bio/fp`, `ASN1_item_i2d_bio/fp`, `ASN1_item_i2d_mem_bio`.
- **Dependencies:** `BIO_write` loop semantics, `i2d` callbacks, `ASN1_item_i2d`.
- **Integration role:** Common emit path for cert/key/container encodings.
- **Risks:** Full-buffer encoding before write (non-streaming) can be memory-heavy for large objects.
- **Study notes:** Compare with streaming output paths in `asn_mime.c` for large CMS/PKCS7 payloads.

### `sources/security/openssl/crypto/asn1/a_int.c`
- **Purpose:** INTEGER/ENUMERATED core conversion between DER content, internal sign/magnitude, C ints, and BIGNUM.
- **Important symbols/config:** `twos_complement`, `i2c_ibuf/c2i_ibuf`, `ossl_i2c_ASN1_INTEGER`, `ossl_c2i_ASN1_INTEGER`, `ASN1_INTEGER_get/set_*`, `ASN1_ENUMERATED_*`, `d2i_ASN1_UINTEGER`.
- **Dependencies:** `ASN1_STRING_set`, `BN_*`, limits (`INT64`, `LONG_MAX`, `INT_MAX`), ASN.1 error reasons.
- **Integration role:** Critical primitive underpinning serial numbers, version fields, algorithm params.
- **Risks:** Sign/padding edge cases are complex; malformed encodings (illegal pad/zero content) must be rejected; range truncation in legacy `long` APIs.
- **Study notes:** One of the highest-value files for correctness review and differential fuzzing.

### `sources/security/openssl/crypto/asn1/a_mbstr.c`
- **Purpose:** Convert/check multi-byte input into minimal valid ASN.1 string type under policy mask.
- **Important symbols/config:** `ASN1_mbstring_copy/ncopy`, `traverse_string`, type mask reduction logic, copy funcs (`cpy_asc/bmp/univ/utf8`), input forms (`MBSTRING_ASC/BMP/UNIV/UTF8`).
- **Dependencies:** Unicode helpers (`ossl_utf8_getc_internal`, `is_unicode_valid`), ctype helpers, byteorder loads.
- **Integration role:** Used by DN/attribute handling and policy-enforced string construction.
- **Risks:** Type policy interactions (`mask`, min/max) can surprise callers; UTF-8 validity and codepoint limits are security-relevant.
- **Study notes:** Understand mask semantics before modifying DN string behavior.

### `sources/security/openssl/crypto/asn1/a_object.c`
- **Purpose:** OID encode/decode, text conversion, allocation/free semantics for `ASN1_OBJECT`.
- **Important symbols/config:** `i2d_ASN1_OBJECT`, `a2d_ASN1_OBJECT`, `d2i_ASN1_OBJECT`, `ossl_c2i_ASN1_OBJECT`, dynamic flags (`ASN1_OBJECT_FLAG_DYNAMIC*`), lookup via `OBJ_obj2nid`.
- **Dependencies:** `OBJ_*`, `BIGNUM` for large subidentifiers, ASN.1 length/object helpers.
- **Integration role:** Fundamental for algorithm identifiers and extension OIDs.
- **Risks:** OID encoding validation is subtle (base-128 continuation, illegal `0x80` forms); ownership flags can cause leaks/double-free if mishandled.
- **Study notes:** Good example of returning shared registered OID objects for performance.

### `sources/security/openssl/crypto/asn1/a_octet.c`
- **Purpose:** Thin wrappers for OCTET STRING duplicate/compare/set.
- **Important symbols/config:** `ASN1_OCTET_STRING_dup/cmp/set`.
- **Dependencies:** Generic `ASN1_STRING_*`.
- **Integration role:** Convenience API compatibility layer.
- **Risks:** None beyond base `ASN1_STRING` behavior.
- **Study notes:** Minimal; mostly aliasing generic string routines.

### `sources/security/openssl/crypto/asn1/a_print.c`
- **Purpose:** Legacy printable classification and simple ASN1 string display conversion.
- **Important symbols/config:** `ASN1_PRINTABLE_type`, `ASN1_UNIVERSALSTRING_to_string`, `ASN1_STRING_print`.
- **Dependencies:** ASN.1 ctype predicates and BIO writes.
- **Integration role:** Basic human-readable output in diagnostics.
- **Risks:** Not full escaping/sanitization; prefers lossy `.` replacement for non-printables.
- **Study notes:** Superseded by richer formatting in `a_strex.c` for many use cases.

### `sources/security/openssl/crypto/asn1/a_sign.c`
- **Purpose:** Sign ASN.1 items and populate `X509_ALGOR` + signature BIT STRING.
- **Important symbols/config:** Deprecated `ASN1_sign`; modern `ASN1_item_sign_ex/ctx`; provider path using `OSSL_SIGNATURE_PARAM_ALGORITHM_ID`; legacy `ameth->item_sign` path.
- **Dependencies:** `EVP_DigestSign*`, `EVP_PKEY_CTX`, `X509_ALGOR_set0/copy`, OID mapping `OBJ_find_sigid_by_algs`.
- **Integration role:** Core for X.509/PKCS/CMS signature production.
- **Risks:** Dual legacy/provider branching is complex; algorithm-identifier consistency is critical; buffer materialization of DER plaintext.
- **Study notes:** Key file for understanding OpenSSL 3.x provider transition in signature metadata handling.

### `sources/security/openssl/crypto/asn1/a_strex.c`
- **Purpose:** Advanced string and X.509 name formatting with RFC2253-style escaping and type-aware conversions.
- **Important symbols/config:** `ASN1_STRING_print_ex`, `X509_NAME_print_ex`, escape flags (`ASN1_STRFLGS_*`), separator/name options (`XN_FLAG_*`), `ASN1_STRING_to_UTF8`.
- **Dependencies:** Unicode conversion utilities, char map table (`charmap.h`), BIO/FILE output adapters.
- **Integration role:** Canonical presentation layer for DNs and ASN.1 textual output.
- **Risks:** Flag combinations change escaping/quoting behavior; wrong options can produce ambiguous output for security tooling.
- **Study notes:** Track `do_print_ex` + `do_name_ex` control flow; this is where display policy is encoded.

### `sources/security/openssl/crypto/asn1/a_strnid.c`
- **Purpose:** String type policy per NID, with global/default mask and runtime override table.
- **Important symbols/config:** `global_mask`, `ASN1_STRING_set_default_mask(_asc)`, `ASN1_STRING_set_by_NID`, dynamic table `stable`, flags `STABLE_NO_MASK/STABLE_FLAGS_MALLOC`.
- **Dependencies:** `tbl_standard.h`, object NID lookup, config auto-load path, stack sorting/search.
- **Integration role:** Enforces DN/attribute length/type constraints by OID.
- **Risks:** Global mutable state; comments note ideal locking not present around sort/find.
- **Study notes:** Important for interoperability issues (e.g., UTF8 vs legacy string types).

### `sources/security/openssl/crypto/asn1/a_time.c`
- **Purpose:** Main ASN.1 time parser/formatter/normalizer for `UTCTIME` and `GENERALIZEDTIME`.
- **Important symbols/config:** `ossl_asn1_time_to_tm`, `ossl_asn1_time_from_tm`, `ASN1_TIME_set_string_X509`, compare/diff helpers, print modes (`ASN1_DTFLGS_*`), UTC window via `is_utc`.
- **Dependencies:** `OPENSSL_gmtime`, `OPENSSL_gmtime_adj/diff`, ctype checks, `asn1_local.h`.
- **Integration role:** Used across cert validity, CRL times, and protocol time fields.
- **Risks:** Timezone-offset parsing and permissive parsing vs RFC5280 strictness can diverge; subtle year-window behavior.
- **Study notes:** `ASN1_TIME_set_string_X509` contains RFC5280-specific strict checks worth auditing carefully.

### `sources/security/openssl/crypto/asn1/a_time_posix.c`
- **Purpose:** UTC-only conversion between `struct tm`, `time_t`, and int64 POSIX time with explicit range checks (0000-9999).
- **Important symbols/config:** `OPENSSL_tm_to_posix`, `OPENSSL_posix_to_tm`, `OPENSSL_gmtime(_adj/_diff)`, min/max POSIX constants, `OPENSSL_timegm`.
- **Dependencies:** arithmetic helpers, internal ASN.1 time wrappers.
- **Integration role:** Platform-neutral time backend for ASN.1 time logic.
- **Risks:** `time_t` signedness/width handling (`bad_idea_bears`) is tricky; overflow guards are critical.
- **Study notes:** Newer portability-hardening layer; useful to compare against libc `gmtime/timegm` assumptions.

### `sources/security/openssl/crypto/asn1/a_type.c`
- **Purpose:** Generic `ASN1_TYPE` get/set/copy/compare and pack/unpack helpers.
- **Important symbols/config:** `ASN1_TYPE_get/set/set1/cmp`, `ASN1_TYPE_pack_sequence`, `ASN1_TYPE_unpack_sequence`.
- **Dependencies:** primitive free helper (`ossl_asn1_primitive_free`), object duplication, ASN1 string duplication.
- **Integration role:** Backbone for `ANY`-like containers and generic templated data.
- **Risks:** Ownership transitions in `ASN1_TYPE_set` can free previous value; callers must pass correctly-owned pointers.
- **Study notes:** `set1` performs deep copy; plain `set` transfers pointer ownership.

### `sources/security/openssl/crypto/asn1/a_utctm.c`
- **Purpose:** `UTCTIME`-specific wrappers over shared time core.
- **Important symbols/config:** `ossl_asn1_utctime_to_tm`, `ASN1_UTCTIME_check/set_string/set/adj/cmp_time_t/print`.
- **Dependencies:** shared routines in `a_time.c` and POSIX-time wrappers.
- **Integration role:** Compatibility API for UTC time fields.
- **Risks:** Two-digit year interpretation inherited from shared parser; type mismatch fails hard.
- **Study notes:** Parallel structure with `a_gentm.c`; easiest entry for UTCTIME behavior.

### `sources/security/openssl/crypto/asn1/a_utf8.c`
- **Purpose:** Internal UTF-8 decode/encode primitives with strict validity checks.
- **Important symbols/config:** `ossl_utf8_getc_internal`, `ossl_utf8_putc_internal`, deprecated wrappers `UTF8_getc/putc`.
- **Dependencies:** Unicode validity/surrogate checks from `internal/unicode.h`.
- **Integration role:** Shared by mbstring conversion and string-printing logic.
- **Risks:** Any bug here impacts multiple ASN.1 text paths; overlong and surrogate rejection is security-sensitive.
- **Study notes:** Return-code granularity is useful for targeted fuzz cases.

### `sources/security/openssl/crypto/asn1/a_verify.c`
- **Purpose:** Verify ASN.1-item signatures with algorithm/OID checks across legacy and provider paths.
- **Important symbols/config:** Deprecated `ASN1_verify`; modern `ASN1_item_verify_ex/ctx`; internal `item_verify`, RSA-PSS special handling `ossl_rsa_pss_to_ctx`.
- **Dependencies:** `EVP_DigestVerify*`, OID resolution `OBJ_find_sigid_algs`, key-type checks `EVP_PKEY_is_a`.
- **Integration role:** Central verification engine for X.509/CMS/PKCS structures.
- **Risks:** Signature algorithm vs key-type mismatch handling is delicate; invalid BIT STRING unused bits explicitly rejected.
- **Study notes:** Mirror file to `a_sign.c`; compare algorithm-id setup/interpretation symmetry.

### `sources/security/openssl/crypto/asn1/ameth_lib.c`
- **Purpose:** Registry/query helpers for built-in `EVP_PKEY_ASN1_METHOD`.
- **Important symbols/config:** `evp_pkey_asn1_get_count/get0/find/find_str/get0_info`, alias chasing via `ASN1_PKEY_ALIAS`.
- **Dependencies:** `standard_methods.h`, object bsearch macros.
- **Integration role:** Maps key type identifiers/strings to ASN.1 method vtables.
- **Risks:** Static table only; unknown/alias resolution errors propagate to sign/verify/config paths.
- **Study notes:** Helpful when tracing method dispatch for legacy key types.

### `sources/security/openssl/crypto/asn1/asn1_err.c`
- **Purpose:** Generated ASN.1 reason-code to text mapping and loader.
- **Important symbols/config:** `ASN1_str_reasons[]`, `ossl_err_load_ASN1_strings`.
- **Dependencies:** OpenSSL ERR framework.
- **Integration role:** Human-readable diagnostics for all ASN.1 subsystems.
- **Risks:** Generated file; manual edits should be avoided.
- **Study notes:** Good catalog of expected ASN.1 failure modes.

### `sources/security/openssl/crypto/asn1/asn1_gen.c`
- **Purpose:** Parse textual ASN.1 generation expressions (with tagging/wrapping) into runtime `ASN1_TYPE`.
- **Important symbols/config:** `ASN1_generate_nconf/v3`, parser callbacks `asn1_cb/bitstr_cb`, modifiers (`EXP`, `IMP`, `OCTWRAP`, etc.), depth limits (`ASN1_FLAG_EXP_MAX`, `ASN1_GEN_SEQ_MAX_DEPTH`).
- **Dependencies:** `CONF_parse_list`, `X509V3` section parsing, DER rewrap via `i2d/d2i_ASN1_TYPE`.
- **Integration role:** Config-driven ASN.1 value creation for tooling/extensions.
- **Risks:** Complex user-input parser; malformed tags/modifiers can trigger subtle paths; recursive sequence generation depth-limited.
- **Study notes:** Important for OpenSSL config features that synthesize ASN.1 blobs.

### `sources/security/openssl/crypto/asn1/asn1_item_list.c`
- **Purpose:** Static list and lookup of exported ASN.1 item descriptors.
- **Important symbols/config:** `asn1_item_list[]`, `ASN1_ITEM_lookup`, `ASN1_ITEM_get`.
- **Dependencies:** Many module headers (`cms`, `ocsp`, `pkcs7`, `x509v3`, etc.) and compile-time feature guards.
- **Integration role:** Reflection/introspection support for ASN.1 item names and enumeration.
- **Risks:** Build-option-dependent list composition; lookup by string is linear scan.
- **Study notes:** Useful map of which object types are wired into ASN.1 template system.

### `sources/security/openssl/crypto/asn1/asn1_lib.c`
- **Purpose:** Core low-level ASN.1 TLV length/tag encode/decode and `ASN1_STRING` memory/value primitives.
- **Important symbols/config:** `ASN1_get_object`, `ASN1_put_object`, `ASN1_object_size`, `ASN1_STRING_set/set0/copy/dup/free/cmp`, `ossl_asn1_bit_string_set_unused_bits`.
- **Dependencies:** error framework, allocators, internal flags (`ASN1_STRING_FLAG_*`).
- **Integration role:** Foundational library used by nearly every ASN.1 parser/encoder in OpenSSL.
- **Risks:** Integer/length correctness is critical; ownership in `set0` and embedded/NDEF flags must be respected.
- **Study notes:** Highest-priority core for audits; small mistakes here have broad blast radius.

### `sources/security/openssl/crypto/asn1/asn1_local.h`
- **Purpose:** Internal ASN.1-only declarations, structs, and function prototypes.
- **Important symbols/config:** `asn1_sctx_st`, internal codec prototypes (`ossl_c2i_*`, `ossl_i2c_*`), time conversion internals, free/encode helpers.
- **Dependencies:** `crypto/asn1.h`, internal stack/type macros.
- **Integration role:** Glue header connecting ASN.1 implementation units (not public API).
- **Risks:** Internal ABI coupling; incorrect prototype changes can silently break modules.
- **Study notes:** Use this as the index of cross-file internal call graph.

### `sources/security/openssl/crypto/asn1/asn1_parse.c`
- **Purpose:** Human-readable ASN.1 dump/parser for diagnostics.
- **Important symbols/config:** `ASN1_parse`, `ASN1_parse_dump`, recursive `asn1_parse2`, `ASN1_tag2str`, recursion cap `ASN1_PARSE_MAXDEPTH`.
- **Dependencies:** low-level decode (`ASN1_get_object`), type decoders (`d2i_ASN1_OBJECT/INTEGER/...`), BIO dump utilities.
- **Integration role:** Debug/inspection utility for DER/BER blobs.
- **Risks:** Diagnostic path still parses attacker-controlled input; recursion and malformed lengths are guarded but important.
- **Study notes:** Useful for understanding how OpenSSL surfaces parsing anomalies textually.

### `sources/security/openssl/crypto/asn1/asn_mime.c`
- **Purpose:** MIME/SMIME streaming I/O helpers for ASN.1 content (multipart, base64, detached signatures).
- **Important symbols/config:** `i2d_ASN1_bio_stream`, `PEM_write_bio_ASN1_stream`, `SMIME_write_ASN1_ex`, `SMIME_read_ASN1_ex`, MIME parsers (`mime_parse_hdr`, `multi_split`), CRLF handling flags.
- **Dependencies:** BIO filter chains, CMS/PKCS7 conventions, RNG for multipart boundary, ASN.1 item encode/decode.
- **Integration role:** Transport-layer bridge between ASN.1 objects and S/MIME message format.
- **Risks:** MIME parser complexity (headers/continuations/boundaries) can be fragile; canonicalization flags materially affect signature validity.
- **Study notes:** Critical when troubleshooting S/MIME interoperability and detached-signature failures.

### `sources/security/openssl/crypto/asn1/asn_moid.c`
- **Purpose:** Config module to register custom OIDs from config sections.
- **Important symbols/config:** `ASN1_add_oid_module`, `oid_module_init`, `do_create`.
- **Dependencies:** OpenSSL CONF module API, `OBJ_create`.
- **Integration role:** Runtime extensibility for object identifiers.
- **Risks:** Bad config input can fail module init; name/OID collisions need operational care.
- **Study notes:** Small but important for deployments using custom enterprise OIDs.

### `sources/security/openssl/crypto/asn1/asn_mstbl.c`
- **Purpose:** Config module to add/override ASN.1 string table constraints.
- **Important symbols/config:** `ASN1_add_stable_module`, `stbl_module_init`, `do_tcreate`, parsed fields `min/max/mask/flags`.
- **Dependencies:** CONF + X509V3 list parsing, `ASN1_STRING_TABLE_add`.
- **Integration role:** Runtime policy tuning of string types/lengths per OID.
- **Risks:** Misconfigured masks/limits can break cert parsing or create interop issues.
- **Study notes:** Pair with `a_strnid.c` to understand effective string policy behavior.

### `sources/security/openssl/crypto/asn1/asn_pack.c`
- **Purpose:** Pack arbitrary ASN.1 item into octet string and unpack back.
- **Important symbols/config:** `ASN1_item_pack`, `ASN1_item_unpack`, `ASN1_item_unpack_ex`.
- **Dependencies:** `ASN1_item_i2d`, `ASN1_item_d2i(_ex)`, `ASN1_STRING_set0`.
- **Integration role:** Generic container mechanism used by higher-level protocols storing embedded DER blobs.
- **Risks:** Full in-memory encode/decode; ownership transfer via `set0` is easy to misuse.
- **Study notes:** Compact wrapper around common “serialize into OCTET STRING” pattern.

