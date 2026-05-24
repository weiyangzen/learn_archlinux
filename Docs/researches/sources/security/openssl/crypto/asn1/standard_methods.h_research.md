# Research: sources/security/openssl/crypto/asn1/standard_methods.h

Source group: `group-026819-ef4b1bc04323`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/asn1/bio_asn1.c`
- **Purpose:** Implements `BIO_f_asn1()` filter BIO that wraps written payloads into ASN.1 objects (default `UNIVERSAL/OCTET STRING`) with optional prefix/suffix hooks.
- **Important symbols/config:** `BIO_ASN1_BUF_CTX`, `asn1_bio_state_t`, `DEFAULT_ASN1_BUF_SIZE`, ctrl commands `BIO_C_SET/GET_PREFIX`, `BIO_C_SET/GET_SUFFIX`, `BIO_C_SET/GET_EX_ARG`.
- **Dependencies:** Core BIO API, ASN.1 length/tag helpers (`ASN1_object_size`, `ASN1_put_object`), OpenSSL alloc/error APIs.
- **Integration role:** Streaming encoder layer used by higher-level NDEF streaming (`bio_ndef.c`) and any caller needing on-the-fly ASN.1 framing.
- **Risks/study notes:** Stateful write machine is sensitive to partial writes and flush sequencing; suffix is only emitted during `BIO_CTRL_FLUSH` from `ASN1_STATE_HEADER`.

## `sources/security/openssl/crypto/asn1/bio_ndef.c`
- **Purpose:** Builds an ASN.1 NDEF streaming BIO chain (`BIO_new_NDEF`) for large structures (CMS/PKCS7 style streaming).
- **Important symbols/config:** `NDEF_SUPPORT`, callbacks `ndef_prefix/_free`, `ndef_suffix/_free`, `ASN1_OP_STREAM_PRE/POST`.
- **Dependencies:** `BIO_f_asn1`, ASN.1 item NDEF serializer `ASN1_item_ndef_i2d`, item `asn1_cb` support via `ASN1_AUX`.
- **Integration role:** Bridges ASN.1 template callbacks with streaming output BIOs and boundary-based split of DER prefix/content/suffix.
- **Risks/study notes:** Ownership transfer is delicate after stream pre-callback; boundary pointer must be valid or encoding fails.

## `sources/security/openssl/crypto/asn1/build.info`
- **Purpose:** Build manifest for ASN.1 sources included in `libcrypto`.
- **Important symbols/config:** Conditional source inclusion for `n_pkey.c` (`rsa` + `rc4`) and `x_long.c` (`deprecated-3.0`).
- **Dependencies:** OpenSSL unified build system conditionals.
- **Integration role:** Defines compilation set and feature-gated legacy surface.
- **Risks/study notes:** Build-time flags materially change available ASN.1 behavior/types.

## `sources/security/openssl/crypto/asn1/charmap.h`
- **Purpose:** Generated ASCII property table used by ASN.1 string/name processing.
- **Important symbols/config:** `char_type[]`, host-related bit flags `CHARTYPE_HOST_*`.
- **Dependencies:** Generated from `charmap.pl`.
- **Integration role:** Fast lookup for escaping, printable-string validity, hostname-character checks.
- **Risks/study notes:** Generated file; manual edits will drift and be overwritten.

## `sources/security/openssl/crypto/asn1/charmap.pl`
- **Purpose:** Generates `charmap.h` from RFC2253/RFC2254/PrintableString/hostname rules.
- **Important symbols/config:** Bitmask constants (`RFC2253_ESC`, `PSTRING_CHAR`, `HOST_*`), fixed 0..127 ASCII mapping.
- **Dependencies:** Perl runtime + `OpenSSL::copyright`.
- **Integration role:** Source of truth for character classification table used at runtime in C.
- **Risks/study notes:** Any rule change must be done here and regenerated, not in header.

## `sources/security/openssl/crypto/asn1/d2i_param.c`
- **Purpose:** Decodes key parameter ASN.1 into `EVP_PKEY` (`d2i_KeyParams*`).
- **Important symbols/config:** `d2i_KeyParams`, `d2i_KeyParams_bio`, uses `ameth->param_decode`.
- **Dependencies:** EVP key method table (`ameth`), ASN.1 BIO reader helper.
- **Integration role:** Legacy/provider-agnostic parameter decode path for algorithm-specific key params.
- **Risks/study notes:** Fails for key types lacking `param_decode`; careful ownership when `a` pre-supplied.

## `sources/security/openssl/crypto/asn1/d2i_pr.c`
- **Purpose:** Private key DER decode entry points, combining modern decoder and legacy fallback.
- **Important symbols/config:** `d2i_PrivateKey_decoder`, `ossl_d2i_PrivateKey_legacy`, `d2i_AutoPrivateKey_ex`.
- **Dependencies:** OSSL_DECODER, PKCS#8 parser, legacy `ameth` decode callbacks.
- **Integration role:** Main compatibility bridge between provider-based decode and historical key-specific paths.
- **Risks/study notes:** Auto-detection heuristics in legacy path are format-shape based; malformed-but-plausible sequences can misroute.

## `sources/security/openssl/crypto/asn1/d2i_pu.c`
- **Purpose:** Decodes “type-specific” public keys into `EVP_PKEY`.
- **Important symbols/config:** `d2i_PublicKey`, per-type branches for RSA/DSA/EC.
- **Dependencies:** Low-level key decoders (`d2i_RSAPublicKey`, `d2i_DSAPublicKey`, `o2i_ECPublicKey`), EVP legacy internals.
- **Integration role:** Legacy public-key decode API, including provider-to-legacy EC downgrade handling.
- **Risks/study notes:** Type mismatch or unsupported base id errors are common; EC downgrade/copy logic is subtle.

## `sources/security/openssl/crypto/asn1/evp_asn1.c`
- **Purpose:** Helpers to pack/unpack `ASN1_TYPE` wrappers for octet/int composite payloads.
- **Important symbols/config:** `ASN1_TYPE_set/get_octetstring`, `ASN1_TYPE_set/get_int_octetstring`, `ossl_asn1_type_set/get_octetstring_int`.
- **Dependencies:** ASN.1 template macros (`ASN1_SEQUENCE`, pack/unpack helpers).
- **Integration role:** Utility codecs for algorithm params and protocol structures that carry `{int, octets}` tuples.
- **Risks/study notes:** APIs return full payload length even when copy is truncated to `max_len`; callers must inspect return value.

## `sources/security/openssl/crypto/asn1/f_int.c`
- **Purpose:** Text BIO format conversion for `ASN1_INTEGER`/`ASN1_ENUMERATED` as hex.
- **Important symbols/config:** `i2a_ASN1_INTEGER`, `a2i_ASN1_INTEGER`, line continuation with `\`.
- **Dependencies:** BIO I/O, hex helpers (`ossl_to_hex`, `OPENSSL_hexchar2int`).
- **Integration role:** Human-readable import/export path used by config/CLI-style flows.
- **Risks/study notes:** Parser is strict about even hex digit counts and line endings; errors are surfaced as ASN.1 parse reasons.

## `sources/security/openssl/crypto/asn1/f_string.c`
- **Purpose:** Text BIO hex conversion for generic `ASN1_STRING`.
- **Important symbols/config:** `i2a_ASN1_STRING`, `a2i_ASN1_STRING`.
- **Dependencies:** BIO and hex utilities, dynamic realloc.
- **Integration role:** Similar to `f_int.c` but for arbitrary octet content.
- **Risks/study notes:** Empty-first-read is accepted as empty string; malformed continuations still hard-fail.

## `sources/security/openssl/crypto/asn1/i2d_evp.c`
- **Purpose:** Encodes EVP key material/params/public/private data to DER, with provider-first strategy.
- **Important symbols/config:** `i2d_provided`, `i2d_KeyParams`, `i2d_PrivateKey[_impl]`, `i2d_PublicKey`.
- **Dependencies:** OSSL_ENCODER for provided keys, legacy `ameth` and low-level key encoders.
- **Integration role:** Outbound counterpart to `d2i_*`; preserves compatibility across provider and legacy key objects.
- **Risks/study notes:** `traditional` private key output may fall back to PKCS#8 if type-specific not available.

## `sources/security/openssl/crypto/asn1/n_pkey.c`
- **Purpose:** ASN.1 templates for old Netscape key container structs.
- **Important symbols/config:** `NETSCAPE_PKEY`, `NETSCAPE_ENCRYPTED_PKEY`, `ASN1_AFLG_BROKEN` sequence macro.
- **Dependencies:** ASN.1 template machinery, X509 types.
- **Integration role:** Legacy format support only, conditionally compiled.
- **Risks/study notes:** “Broken sequence” semantics intentionally relax normal encoding expectations.

## `sources/security/openssl/crypto/asn1/nsseq.c`
- **Purpose:** Implements Netscape certificate sequence ASN.1 type with init callback.
- **Important symbols/config:** `nsseq_cb`, `NETSCAPE_CERT_SEQUENCE`.
- **Dependencies:** ASN.1 template callbacks, OBJ lookup.
- **Integration role:** Legacy cert bundle structure handling.
- **Risks/study notes:** Callback hard-sets `type` OID on object creation.

## `sources/security/openssl/crypto/asn1/p5_pbe.c`
- **Purpose:** PKCS#5 v1 PBE parameter structure and algorithm identifier builders.
- **Important symbols/config:** `PBEPARAM`, `PKCS5_pbe_set0_algor_ex`, default iter/salt behavior.
- **Dependencies:** RAND salt generation, `X509_ALGOR_set0`, ASN.1 pack helpers.
- **Integration role:** Builds AlgorithmIdentifiers used in encrypted key/cert contexts.
- **Risks/study notes:** Negative salt length is rejected; ownership of salt buffer is transferred via `ASN1_STRING_set0`.

## `sources/security/openssl/crypto/asn1/p5_pbev2.c`
- **Purpose:** PKCS#5 v2 structures/builders for PBES2/PBKDF2/PBMAC1.
- **Important symbols/config:** `PBE2PARAM`, `PBKDF2PARAM`, `PKCS5_pbe2_set_iv_ex`, `PKCS5_pbkdf2_set_ex`.
- **Dependencies:** EVP cipher ctx param-to-ASN1, RAND, OID/object mapping.
- **Integration role:** Core constructor for modern password-based encryption algorithm identifiers.
- **Risks/study notes:** PRF defaulting and RC2 keylen special case are compatibility-sensitive.

## `sources/security/openssl/crypto/asn1/p5_scrypt.c`
- **Purpose:** PBES2 + scrypt parameter encode/decode and key derivation hookup.
- **Important symbols/config:** `SCRYPT_PARAMS`, `PKCS5_pbe2_set_scrypt`, `PKCS5_v2_scrypt_keyivgen_ex`.
- **Dependencies:** EVP scrypt APIs, cipher param ASN.1 conversion, RAND.
- **Integration role:** Enables scrypt-backed PKCS#5 v2 encryption flows.
- **Risks/study notes:** Strict parameter validation (`N,r,p`, keylen match) protects from invalid or unsafe encodings.

## `sources/security/openssl/crypto/asn1/p8_pkey.c`
- **Purpose:** PKCS#8 private key ASN.1 type and accessor/mutator helpers.
- **Important symbols/config:** `pkey_cb` (zeroize on free, version checks post-decode), `PKCS8_pkey_set0/get0`.
- **Dependencies:** ASN.1 callback ops, X509 attribute helpers.
- **Integration role:** Fundamental object model for PKCS#8 handling in decode/encode paths.
- **Risks/study notes:** Version-policy enforcement (`0`/`1`) is explicit; invalid `kpub` + v0 is rejected.

## `sources/security/openssl/crypto/asn1/standard_methods.h`
- **Purpose:** Static table of standard `EVP_PKEY_ASN1_METHOD` pointers.
- **Important symbols/config:** `standard_methods[]` must remain NID-sorted for `OBJ_bsearch`.
- **Dependencies:** Algorithm method symbols gated by `OPENSSL_NO_*`.
- **Integration role:** Registry backing ASN.1 method lookup for key types.
- **Risks/study notes:** Ordering bugs break lookup correctness silently.

## `sources/security/openssl/crypto/asn1/t_bitst.c`
- **Purpose:** Deprecated helpers for named BIT STRING printing and name-to-bit mapping.
- **Important symbols/config:** `ASN1_BIT_STRING_name_print`, `ASN1_BIT_STRING_set_asc`, `ASN1_BIT_STRING_num_asc`.
- **Dependencies:** `BIT_STRING_BITNAME` tables, BIO output.
- **Integration role:** Legacy textual representation utilities.
- **Risks/study notes:** Duplicate alias suppression is intentional (prints first name per bit only).

## `sources/security/openssl/crypto/asn1/t_pkey.c`
- **Purpose:** Pretty-print utilities for ASN.1 binary buffers and BIGNUMs.
- **Important symbols/config:** `ASN1_buf_print`, `ASN1_bn_print`, line width/indent constants.
- **Dependencies:** BIO formatting, BN conversion.
- **Integration role:** Used by key/cert diagnostic print paths.
- **Risks/study notes:** Small BNs print as decimal+hex inline; larger values hex-dumped with cleansing on free.

## `sources/security/openssl/crypto/asn1/t_spki.c`
- **Purpose:** Prints Netscape SPKI request structures.
- **Important symbols/config:** `NETSCAPE_SPKI_print`.
- **Dependencies:** X509 pubkey extraction/printing, OBJ name mapping.
- **Integration role:** Legacy SPKI diagnostics/output.
- **Risks/study notes:** Challenge string printed raw by declared length; no additional sanitization.

## `sources/security/openssl/crypto/asn1/tasn_dec.c`
- **Purpose:** Core generic ASN.1 DER/BER decoder for `ASN1_ITEM` template system.
- **Important symbols/config:** `asn1_item_embed_d2i`, `asn1_template_ex_d2i`, `asn1_d2i_ex_primitive`, recursion limits (`ASN1_MAX_CONSTRUCTED_NEST`, `ASN1_MAX_STRING_NEST`), TLC cache.
- **Dependencies:** Template metadata (`ASN1_ITEM`, `ASN1_TEMPLATE`, ADB), low-level tag parser (`ASN1_get_object`), BUF_MEM.
- **Integration role:** Central decode engine used by almost all generated/custom ASN.1 types.
- **Risks/study notes:** Complex optional/explicit/implicit logic; recursion and EOC handling are primary security-critical surfaces.

## `sources/security/openssl/crypto/asn1/tasn_enc.c`
- **Purpose:** Core generic ASN.1 encoder for `ASN1_ITEM` template system.
- **Important symbols/config:** `ASN1_item_ex_i2d`, `asn1_template_ex_i2d`, `asn1_i2d_ex_primitive`, SET OF DER sorting (`der_cmp`), NDEF support.
- **Dependencies:** Template metadata, encoding cache restore/save via utility layer.
- **Integration role:** Central encode engine paired with `tasn_dec.c`.
- **Risks/study notes:** Tag/class propagation and optional-field elision are subtle; sorting behavior can reorder mutable stacks if flagged.

## `sources/security/openssl/crypto/asn1/tasn_fre.c`
- **Purpose:** Generic ASN.1 object/template/primitive free logic.
- **Important symbols/config:** `ossl_asn1_item_embed_free`, `ossl_asn1_template_free`, refcount-aware sequence teardown.
- **Dependencies:** ASN.1 callbacks, lock/refcount utilities, template ADB resolution.
- **Integration role:** Uniform memory lifecycle cleanup across all ASN.1 item types.
- **Risks/study notes:** Sequence fields are freed in reverse to preserve ADB selector validity during teardown.

## `sources/security/openssl/crypto/asn1/tasn_new.c`
- **Purpose:** Generic ASN.1 object/template/primitive allocation/initialization.
- **Important symbols/config:** `asn1_item_embed_new`, `asn1_template_new`, primitive constructors and callback hooks.
- **Dependencies:** ASN.1 item metadata, lock init, encoding cache init.
- **Integration role:** Object construction mirror of `tasn_fre.c`; used by decode and caller-side creation APIs.
- **Risks/study notes:** Callback return code `2` short-circuits default allocation path; embed vs heap handling must stay consistent.

## `sources/security/openssl/crypto/asn1/tasn_prn.c`
- **Purpose:** Generic recursive ASN.1 pretty-printer with policy context (`ASN1_PCTX`).
- **Important symbols/config:** `ASN1_item_print`, `asn1_item_print_ctx`, `asn1_primitive_print`, default context flags.
- **Dependencies:** ASN.1 template traversal, OBJ/INTEGER/time string printers, ASN1 parse dump.
- **Integration role:** Human-readable inspection for arbitrary ASN.1 structures.
- **Risks/study notes:** Printing behavior is heavily flag-driven; absent/empty distinction is explicit and useful in debugging.

## `sources/security/openssl/crypto/asn1/tasn_scn.c`
- **Purpose:** Minimal scaffolding for a generic ASN.1 scanner context object.
- **Important symbols/config:** `ASN1_SCTX_new/free`, getters/setters for item/template/flags/app data.
- **Dependencies:** OpenSSL allocation and ASN.1 types.
- **Integration role:** Utility state carrier for callback-based recursive scanning features.
- **Risks/study notes:** This file is thin; actual traversal logic is elsewhere.

## `sources/security/openssl/crypto/asn1/tasn_typ.c`
- **Purpose:** Declares/implements standard ASN.1 primitive/mstring item wrappers via macros.
- **Important symbols/config:** `IMPLEMENT_ASN1_STRING_FUNCTIONS`, `IMPLEMENT_ASN1_TYPE(_ex)`, `ASN1_SEQUENCE_ANY`/`ASN1_SET_ANY`.
- **Dependencies:** ASN.1 macro framework.
- **Integration role:** Provides concrete `new/free/d2i/i2d` APIs for many base ASN.1 types.
- **Risks/study notes:** Behavior is macro-generated; changes here fan out broadly across type APIs.

## `sources/security/openssl/crypto/asn1/tasn_utl.c`
- **Purpose:** Shared utility layer: field offsets, CHOICE selector ops, refcount/lock ops, encoding cache, ADB resolution.
- **Important symbols/config:** `ossl_asn1_do_lock`, `ossl_asn1_enc_*`, `ossl_asn1_do_adb`.
- **Dependencies:** `ASN1_AUX` metadata flags (`REFCOUNT`, `ENCODING`), threading/refcount internals.
- **Integration role:** Glue used by new/free/encode/decode/print engines.
- **Risks/study notes:** ADB selector conversion and default fallback are critical for ANY DEFINED BY correctness.

## `sources/security/openssl/crypto/asn1/tbl_standard.h`
- **Purpose:** Static standards table of ASN.1 string constraints by NID.
- **Important symbols/config:** `ASN1_STRING_TABLE tbl_standard[]`, upper-bound constants (`ub_*`), `STABLE_NO_MASK`.
- **Dependencies:** ASN.1 NIDs and string type masks.
- **Integration role:** Enforces/commonizes distinguished-name and related attribute length/type rules.
- **Risks/study notes:** Must stay NID-sorted; policy changes affect cert/request validation behavior.

## `sources/security/openssl/crypto/asn1/x_algor.c`
- **Purpose:** Defines `X509_ALGOR` ASN.1 type and helper APIs for algorithm identifiers.
- **Important symbols/config:** `X509_ALGOR_set0/get0`, `X509_ALGOR_set_md`, `X509_ALGOR_cmp/copy`, MGF1 helpers.
- **Dependencies:** ASN.1 object/type APIs, EVP digest mapping.
- **Integration role:** Core AlgorithmIdentifier handling used across signatures, PBE, PKCS#8, etc.
- **Risks/study notes:** Parameter presence/absence semantics (`NULL` vs `UNDEF`) are algorithm-sensitive.

## `sources/security/openssl/crypto/asn1/x_bignum.c`
- **Purpose:** Custom ASN.1 primitive for direct `BIGNUM` and secure `CBIGNUM` encode/decode/print.
- **Important symbols/config:** `BIGNUM`/`CBIGNUM` `ASN1_ITEM`s, `bn_c2i` rejects negative encodings, `BN_FLG_CONSTTIME` for secure variant.
- **Dependencies:** BN APIs, ASN.1 primitive function hooks.
- **Integration role:** Avoids intermediate ASN1_INTEGER object for template fields stored as BIGNUM.
- **Risks/study notes:** Rejecting sign-bit-set integers is deliberate strictness; malformed signed encodings fail early.

## `sources/security/openssl/crypto/asn1/x_info.c`
- **Purpose:** Alloc/free for `X509_INFO` aggregate container.
- **Important symbols/config:** `X509_INFO_new/free`.
- **Dependencies:** X509/X509_CRL/X509_PKEY lifecycles.
- **Integration role:** Bundle object used when loading mixed PEM/X509 artifacts.
- **Risks/study notes:** Straightforward ownership cleanup; includes optional encrypted blob buffer.

## `sources/security/openssl/crypto/asn1/x_int64.c`
- **Purpose:** ASN.1 primitive types for fixed-width integer fields (`INT32/64`, `UINT32/64`, `Z*` defaults).
- **Important symbols/config:** `INTxx_FLAG_ZERO_DEFAULT`, `INTxx_FLAG_SIGNED`, custom `*_c2i/*_i2c` with bounds checks.
- **Dependencies:** ASN.1 primitive hook system, numeric conversion helpers.
- **Integration role:** Safer/explicit alternative to platform-dependent `LONG/ZLONG`.
- **Risks/study notes:** Contains compatibility decode of zero-length INTEGER as zero (legacy interop).

## `sources/security/openssl/crypto/asn1/x_long.c`
- **Purpose:** Legacy custom ASN.1 primitive mapping INTEGER to C `long`.
- **Important symbols/config:** `LONG` and `ZLONG` items, sign/padding handling in `long_c2i/long_i2c`.
- **Dependencies:** ASN.1 primitive hooks.
- **Integration role:** Backward-compat integer type where fixed-width types may not have been used.
- **Risks/study notes:** Platform-width dependent; deprecated path is conditionally built (`build.info`).

## `sources/security/openssl/crypto/asn1/x_pkey.c`
- **Purpose:** Constructor/destructor for legacy `X509_PKEY` wrapper.
- **Important symbols/config:** `X509_PKEY_new/free`, internal `enc_algor`, `enc_pkey`, optional decoded key/key_data cleanup.
- **Dependencies:** X509_ALGOR, ASN1_OCTET_STRING, EVP_PKEY.
- **Integration role:** Holds encrypted/decrypted private key representations in X509-related flows.
- **Risks/study notes:** `key_free` flag gates raw `key_data` free responsibility.

## `sources/security/openssl/crypto/asn1/x_sig.c`
- **Purpose:** Defines `X509_SIG` ASN.1 sequence and accessors.
- **Important symbols/config:** `X509_SIG` = `{algor, digest}`, `X509_SIG_get0/getm`.
- **Dependencies:** X509_ALGOR and ASN1_OCTET_STRING templates.
- **Integration role:** Common container used in digest/encrypted key structures.
- **Risks/study notes:** Accessors split const vs mutable pointer exposure.

## `sources/security/openssl/crypto/asn1/x_spki.c`
- **Purpose:** Defines Netscape SPKAC/SPKI ASN.1 structures.
- **Important symbols/config:** `NETSCAPE_SPKAC`, `NETSCAPE_SPKI` templates and generated functions.
- **Dependencies:** X509_PUBKEY, X509_ALGOR, ASN1 string/bit string types.
- **Integration role:** Legacy SPKI request parsing/serialization support.
- **Risks/study notes:** Historical format; still needed for compatibility tooling.

## `sources/security/openssl/crypto/asn1/x_val.c`
- **Purpose:** Defines `X509_VAL` validity interval sequence (`notBefore`, `notAfter`).
- **Important symbols/config:** ASN.1 template and generated functions for `X509_VAL`.
- **Dependencies:** `ASN1_TIME`.
- **Integration role:** Core certificate validity component type.
- **Risks/study notes:** Minimal wrapper; actual time validation semantics live elsewhere.

