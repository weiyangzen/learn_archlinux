# Research: sources/security/openssl/doc/man3/RSA_padding_add_PKCS1_type_1.pod

Source group: `group-026993-caab15d53057`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/doc/man3/OSSL_trace_enabled.pod`
- **Purpose & role:** Defines the core OpenSSL tracing API and macros used by library/provider code to emit category-scoped debug traces.
- **Key symbols/config:** `OSSL_trace_enabled`, `OSSL_trace_begin/end`, `OSSL_TRACE_BEGIN/END/CANCEL`, one-shot `OSSL_TRACE{,1..9}`, `OSSL_TRACE_STRING`, `OSSL_TRACE_ENABLED`; build-time gate is `enable-trace` / `OPENSSL_NO_TRACE`.
- **Dependencies:** `<openssl/trace.h>`, BIO I/O, category setup via `OSSL_trace_set_channel` / `OSSL_trace_set_callback`.
- **Risks:** Emitting outside begin/end is undefined; misuse of `OSSL_TRACE_CANCEL` can double-end or control-flow bugs; disabled builds compile to dead code (can hide behavior during testing).
- **Study notes:** Critical section semantics matter (mutex-protected groups); prefer macro wrappers unless you need manual grouping/conditional work.

### `sources/security/openssl/doc/man3/OSSL_trace_get_category_num.pod`
- **Purpose & role:** Maps trace category names ↔ numeric IDs.
- **Key symbols/config:** `OSSL_trace_get_category_num`, `OSSL_trace_get_category_name`.
- **Dependencies:** `<openssl/trace.h>`, same category namespace used by tracing setup/output APIs.
- **Risks:** Returns sentinel failures (`-1` / `NULL`); callers must validate before use.
- **Study notes:** Useful for config-driven tracing (string-based category selection).

### `sources/security/openssl/doc/man3/OSSL_trace_set_channel.pod`
- **Purpose & role:** Enables trace output per category via BIO channels or callbacks; defines categories and callback control flow.
- **Key symbols/config:** `OSSL_trace_set_channel/prefix/suffix/callback`, `OSSL_trace_cb`, `OSSL_TRACE_CTRL_BEGIN/WRITE/END`, category constants.
- **Dependencies:** `<openssl/trace.h>`, BIO, optionally `atexit(3)` and pthreads in advanced callback example.
- **Risks:** Channel and callback are mutually exclusive; ownership transfer of BIO is easy to misuse; tracing during process cleanup can be lost if teardown order is wrong.
- **Study notes:** Good reference for integrating structured or dynamic trace formatting without changing producer code.

### `sources/security/openssl/doc/man3/OpenSSL_add_all_algorithms.pod`
- **Purpose & role:** Documents legacy algorithm table initialization APIs.
- **Key symbols/config:** `OpenSSL_add_all_algorithms`, `OpenSSL_add_all_ciphers`, `OpenSSL_add_all_digests`, `EVP_cleanup` (all deprecated behavior context).
- **Dependencies:** `<openssl/evp.h>`, replacement path is `OPENSSL_init_crypto()`.
- **Risks:** Using these in new code is obsolete; `EVP_cleanup()` is effectively no-op since 1.1.0.
- **Study notes:** Migration marker: provider-era OpenSSL auto-init supersedes manual global table setup.

### `sources/security/openssl/doc/man3/OpenSSL_version.pod`
- **Purpose & role:** Central reference for compile-time and runtime version/build metadata retrieval.
- **Key symbols/config:** `OPENSSL_VERSION_{MAJOR,MINOR,PATCH,...}`, `OPENSSL_VERSION_NUMBER`, `OpenSSL_version()`, `OPENSSL_info()`.
- **Dependencies:** `<openssl/opensslv.h>`, `<openssl/crypto.h>`.
- **Risks:** Header version vs runtime library version can diverge; some legacy info keys removed in 4.0.
- **Study notes:** Use macro checks for compile-time feature gates; use `OpenSSL_version()/OPENSSL_info()` for runtime diagnostics.

### `sources/security/openssl/doc/man3/PBMAC1_get1_pbkdf2_param.pod`
- **Purpose & role:** Extracts PBKDF2 params from PBMAC1 algorithm descriptors.
- **Key symbols/config:** `PBMAC1_get1_pbkdf2_param(const X509_ALGOR *) -> PBKDF2PARAM *`.
- **Dependencies:** `<openssl/x509.h>`, PKCS12/PBMAC1 handling.
- **Risks:** Returns `NULL` for non-PBKDF2 PBMAC1 or bad input; caller must treat return as owned allocated object.
- **Study notes:** Added in 3.4; useful for validating imported PBMAC1 policy (iterations, PRF, salt).

### `sources/security/openssl/doc/man3/PEM_X509_INFO_read_bio_ex.pod`
- **Purpose & role:** Reads mixed PEM material into `X509_INFO` bundles (cert/key/CRL association by sequence).
- **Key symbols/config:** `PEM_X509_INFO_read*_ex`, `libctx`, `propq`, password callback.
- **Dependencies:** `<openssl/pem.h>`, provider fetch path for algorithms, passphrase handling.
- **Risks:** Sequence-based coalescing can surprise callers if file ordering is odd; encryption callback flow must be correct.
- **Study notes:** Prefer `_ex` forms when provider/property selection matters.

### `sources/security/openssl/doc/man3/PEM_bytes_read_bio.pod`
- **Purpose & role:** Low-level PEM type filtering + optional decrypt to raw DER bytes.
- **Key symbols/config:** `PEM_bytes_read_bio`, `_secmem`, alias matching via `name`/`*pnm`.
- **Dependencies:** `<openssl/pem.h>`, password callback, optional secure heap APIs.
- **Risks:** Caller free semantics differ (`OPENSSL_free` vs `OPENSSL_secure_free`); non-PEM stream content may error.
- **Study notes:** `_secmem` protects PEM parser allocations, but upstream BIO buffers may still expose plaintext.

### `sources/security/openssl/doc/man3/PEM_read.pod`
- **Purpose & role:** Core generic PEM read/write primitives and deprecated PEM-header decryption helpers.
- **Key symbols/config:** `PEM_read/_bio`, `PEM_write/_bio`, `PEM_get_EVP_CIPHER_INFO`, `PEM_do_header`, `PEM_ASN1_write_bio_ctx`.
- **Dependencies:** `<openssl/pem.h>`, ASN.1 `i2d/d2i`, error stack APIs.
- **Risks:** Deprecated header-encryption path uses weak historical KDF/format; EOF vs parse failure must be distinguished via error reason.
- **Study notes:** Use PKCS#8 + PKCS#5 v2 for private key encryption; new context-aware writer added in 3.5.

### `sources/security/openssl/doc/man3/PEM_read_CMS.pod`
- **Purpose & role:** Template-generated typed PEM read/write APIs and deprecation guidance for legacy key-type specific calls.
- **Key symbols/config:** `DECLARE_PEM_rw(TYPE)` pattern; deprecated EC/DH parameter/key helpers.
- **Dependencies:** `<openssl/pem.h>`, low-level PEM framework, modern replacements `OSSL_DECODER/OSSL_ENCODER`.
- **Risks:** Continuing deprecated EC/DH-specific APIs increases migration debt.
- **Study notes:** Treat this page as bridge from legacy typed APIs to provider-era decoder/encoder flows.

### `sources/security/openssl/doc/man3/PEM_read_bio_PrivateKey.pod`
- **Purpose & role:** Comprehensive typed PEM APIs, especially EVP_PKEY private/public key and certificate material.
- **Key symbols/config:** `PEM_read/write_*_ex` with `libctx/propq`; `pem_password_cb`; many deprecated RSA/DSA/DH typed functions.
- **Dependencies:** `<openssl/pem.h>`, provider fetch behavior, passphrase callback semantics.
- **Risks:** Common bug: passing uninitialized `TYPE *` for reuse path; legacy “traditional” key encryption remains weak.
- **Study notes:** Prefer EVP_PKEY + PKCS#8 paths and `_ex` variants; page is key migration map for deprecated key-type APIs.

### `sources/security/openssl/doc/man3/PEM_read_bio_ex.pod`
- **Purpose & role:** Exposes configurable low-level PEM parser behavior.
- **Key symbols/config:** `PEM_read_bio_ex`, flags `PEM_FLAG_SECURE`, `PEM_FLAG_EAY_COMPATIBLE`, `PEM_FLAG_ONLY_B64`.
- **Dependencies:** `<openssl/pem.h>`, secure heap API for freeing when secure mode is used.
- **Risks:** `EAY_COMPATIBLE` and `ONLY_B64` are mutually exclusive; wrong free function causes memory API mismatch.
- **Study notes:** Best used when implementing specialized PEM readers or strict/base64-policy input handling.

### `sources/security/openssl/doc/man3/PEM_write_bio_CMS_stream.pod`
- **Purpose & role:** Streaming PEM output for CMS structures.
- **Key symbols/config:** `PEM_write_bio_CMS_stream`.
- **Dependencies:** `<openssl/cms.h>`, behavior aligned with `SMIME_write_CMS()`.
- **Risks:** Streaming lifecycle/finalization mistakes can emit incomplete structures.
- **Study notes:** Use when large content requires single-pass output instead of fully buffered CMS.

### `sources/security/openssl/doc/man3/PEM_write_bio_PKCS7_stream.pod`
- **Purpose & role:** Streaming PEM output for PKCS7 structures.
- **Key symbols/config:** `PEM_write_bio_PKCS7_stream`.
- **Dependencies:** `<openssl/pkcs7.h>`, parity with `SMIME_write_PKCS7()`.
- **Risks:** Same streaming finalization pitfalls as CMS stream APIs.
- **Study notes:** Relevant for legacy S/MIME/PKCS7 code paths with large payloads.

### `sources/security/openssl/doc/man3/PKCS12_PBE_keyivgen.pod`
- **Purpose & role:** PKCS#12 password-based key derivation and encrypt/decrypt helpers.
- **Key symbols/config:** `PKCS12_PBE_keyivgen(_ex)`, `PKCS12_pbe_crypt(_ex)`, `libctx/propq`.
- **Dependencies:** `<openssl/evp.h>`, PKCS12 algorithm descriptors (`X509_ALGOR`, `ASN1_TYPE`).
- **Risks:** Passphrase encoding assumptions; legacy/weak algorithm selection possible through input algor.
- **Study notes:** `_ex` versions are provider-aware and preferred in modern code.

### `sources/security/openssl/doc/man3/PKCS12_SAFEBAG_create_cert.pod`
- **Purpose & role:** Factory APIs for building `PKCS12_SAFEBAG` variants (cert/crl/key/secret).
- **Key symbols/config:** `PKCS12_SAFEBAG_create_*`, especially `_pkcs8_encrypt(_ex)`.
- **Dependencies:** `<openssl/pkcs12.h>`, PKCS8 objects, optional provider selection via `_ex`.
- **Risks:** Ownership and passphrase encoding assumptions; default iteration/salt behavior may be misunderstood.
- **Study notes:** Good entry point for manual PKCS#12 assembly workflows.

### `sources/security/openssl/doc/man3/PKCS12_SAFEBAG_get0_attrs.pod`
- **Purpose & role:** Access safeBag attribute stack and generic attribute lookup.
- **Key symbols/config:** `PKCS12_SAFEBAG_get0_attrs`, `PKCS12_get_attr_gen`.
- **Dependencies:** `<openssl/pkcs12.h>`, `X509_ATTRIBUTE`, `ASN1_TYPE`.
- **Risks:** Returned pointers are borrowed; do not free.
- **Study notes:** Pair with add/set attr APIs when preserving metadata during transforms.

### `sources/security/openssl/doc/man3/PKCS12_SAFEBAG_get1_cert.pod`
- **Purpose & role:** Introspection/extraction APIs for bag type, attributes, nested safes, certs/crls, PKCS8 bodies.
- **Key symbols/config:** `get0_type/get_nid/get_bag_nid/get0_bag_obj`, `get1_cert(_ex)`, `get1_crl(_ex)`, `get0_safes`.
- **Dependencies:** `<openssl/pkcs12.h>`, X509/CRL decode, provider fetch via `_ex`.
- **Risks:** Mixed borrowed vs newly allocated return objects; easy lifetime confusion.
- **Study notes:** This page is central for robust bag traversal logic in custom PKCS#12 parsers.

### `sources/security/openssl/doc/man3/PKCS12_SAFEBAG_set0_attrs.pod`
- **Purpose & role:** Assigns an attribute stack to a safeBag.
- **Key symbols/config:** `PKCS12_SAFEBAG_set0_attrs`.
- **Dependencies:** `<openssl/pkcs12.h>`, attribute stack ownership model.
- **Risks:** `set0` implies transfer semantics; caller should not free after assignment.
- **Study notes:** Minimal API but important for metadata-preserving rewriters.

### `sources/security/openssl/doc/man3/PKCS12_add1_attr_by_NID.pod`
- **Purpose & role:** Adds PKCS#12 safeBag attributes by NID or text OID name.
- **Key symbols/config:** `PKCS12_add1_attr_by_NID`, `PKCS12_add1_attr_by_txt`.
- **Dependencies:** `<openssl/pkcs12.h>`, ASN.1 value typing.
- **Risks:** No deduplication; duplicate attribute types can accumulate.
- **Study notes:** Use when constructing interoperable bags that require vendor/PKCS#9 metadata.

### `sources/security/openssl/doc/man3/PKCS12_add_CSPName_asc.pod`
- **Purpose & role:** Adds Microsoft CSP Name attribute to a safeBag.
- **Key symbols/config:** `PKCS12_add_CSPName_asc`.
- **Dependencies:** `<openssl/pkcs12.h>`, PKCS12 attribute set.
- **Risks:** Vendor-specific metadata may reduce portability.
- **Study notes:** Primarily relevant for Windows ecosystem compatibility.

### `sources/security/openssl/doc/man3/PKCS12_add_cert.pod`
- **Purpose & role:** Adds cert/key/secret objects into a safeBag set.
- **Key symbols/config:** `PKCS12_add_cert`, `PKCS12_add_key(_ex)`, `PKCS12_add_secret`.
- **Dependencies:** `<openssl/pkcs12.h>`, EVP_PKEY, X509, optional provider selection via `_ex`.
- **Risks:** Encryption parameters (`key_nid`, iter, pass) directly affect security/interoperability.
- **Study notes:** Useful compositional layer before wrapping bags into PKCS7 safes.

### `sources/security/openssl/doc/man3/PKCS12_add_friendlyname_asc.pod`
- **Purpose & role:** Adds `friendlyName` attribute in ASCII/UTF-8/Unicode forms.
- **Key symbols/config:** `PKCS12_add_friendlyname_{asc,utf8,uni}`.
- **Dependencies:** `<openssl/pkcs12.h>`, PKCS#9 attributes.
- **Risks:** Encoding mismatches can break display/interoperability.
- **Study notes:** Prefer UTF-8 form unless target consumer requires legacy encoding.

### `sources/security/openssl/doc/man3/PKCS12_add_localkeyid.pod`
- **Purpose & role:** Adds `localKeyId` attribute to safeBag.
- **Key symbols/config:** `PKCS12_add_localkeyid`.
- **Dependencies:** `<openssl/pkcs12.h>`.
- **Risks:** Incorrect key ID can break key-cert matching on import.
- **Study notes:** Keep consistent with cert/key pairing strategy in container generation.

### `sources/security/openssl/doc/man3/PKCS12_add_safe.pod`
- **Purpose & role:** Wraps safeBags into PKCS7 safe contents and builds PKCS12 objects from safes.
- **Key symbols/config:** `PKCS12_add_safe(_ex)`, `PKCS12_add_safes(_ex)`, `safe_nid` semantics (`-1`, `0`, specific PBE nid).
- **Dependencies:** `<openssl/pkcs12.h>`, PKCS7 content types, provider-aware `_ex`.
- **Risks:** Default/implicit encryption choices may not meet policy; passphrase encoding assumptions.
- **Study notes:** Key assembly stage between bag creation and final PFX output.

### `sources/security/openssl/doc/man3/PKCS12_create.pod`
- **Purpose & role:** High-level one-call PKCS#12 creation API (plus callback-capable extended form).
- **Key symbols/config:** `PKCS12_create`, `_ex`, `_ex2`, callback `PKCS12_create_cb`.
- **Dependencies:** `<openssl/pkcs12.h>`, EVP_PKEY, X509, provider fetch for `_ex/_ex2`.
- **Risks:** Defaults changed in 3.0; `mac_iter=1` default for legacy compatibility may be weaker than desired.
- **Study notes:** Good default generator, but audit parameters (`nid_*`, iter, mac_iter, keytype) for policy/FIPS needs.

### `sources/security/openssl/doc/man3/PKCS12_decrypt_skey.pod`
- **Purpose & role:** Decrypts shrouded key bags to `PKCS8_PRIV_KEY_INFO`.
- **Key symbols/config:** `PKCS12_decrypt_skey`, `_ex`.
- **Dependencies:** `<openssl/pkcs12.h>`, PKCS8 decrypt flow.
- **Risks:** Wrong passphrase/encoding yields NULL with generic errors; caller owns returned key info.
- **Study notes:** Core primitive for manual PKCS12 key extraction pipelines.

### `sources/security/openssl/doc/man3/PKCS12_gen_mac.pod`
- **Purpose & role:** MAC generate/verify/setup APIs for PKCS12, including PBMAC1+PBKDF2 support.
- **Key symbols/config:** `PKCS12_gen_mac`, `verify/set/setup`, `PKCS12_set_pbmac1_pbkdf2`, `PKCS12_get0_mac`, env var `LEGACY_GOST_PKCS12`.
- **Dependencies:** `<openssl/pkcs12.h>`, digest/KDF selection.
- **Risks:** Missing/invalid PBMAC1 params hard-fail verification; compatibility quirks around GOST behavior and iteration omission rules.
- **Study notes:** Critical for integrity handling and interop testing across ecosystems.

### `sources/security/openssl/doc/man3/PKCS12_get_friendlyname.pod`
- **Purpose & role:** Retrieves safeBag `friendlyName` as UTF-8.
- **Key symbols/config:** `PKCS12_get_friendlyname`.
- **Dependencies:** `<openssl/pkcs12.h>`.
- **Risks:** Returned string is allocated by OpenSSL; must be freed by caller.
- **Study notes:** Convenience accessor for UI/import tooling.

### `sources/security/openssl/doc/man3/PKCS12_init.pod`
- **Purpose & role:** Creates empty PKCS12 object, with `_ex` variant binding library context/property query.
- **Key symbols/config:** `PKCS12_init`, `PKCS12_init_ex`.
- **Dependencies:** `<openssl/pkcs12.h>`, PKCS7 safe mode (`NID_pkcs7_data` currently supported).
- **Risks:** Limited supported authSafe wrapper type.
- **Study notes:** Foundation call for fully manual container construction flows.

### `sources/security/openssl/doc/man3/PKCS12_item_decrypt_d2i.pod`
- **Purpose & role:** Encrypt/decrypt arbitrary ASN.1 items under PKCS12 algorithms.
- **Key symbols/config:** `PKCS12_item_decrypt_d2i(_ex)`, `PKCS12_item_i2d_encrypt(_ex)`, `zbuf`.
- **Dependencies:** `<openssl/pkcs12.h>`, ASN.1 item descriptors, provider-aware `_ex`.
- **Risks:** `zbuf` semantics matter for sensitive data cleanup; object typing must match `ASN1_ITEM`.
- **Study notes:** Lower-level utility for custom object packaging beyond default helpers.

### `sources/security/openssl/doc/man3/PKCS12_key_gen_utf8_ex.pod`
- **Purpose & role:** PKCS12 KDF APIs for ASCII/Unicode/UTF-8 password encodings.
- **Key symbols/config:** `PKCS12_key_gen_{asc,uni,utf8}(_ex)`, ID values 1/2/3 for key/IV/MAC.
- **Dependencies:** `<openssl/pkcs12.h>`, digest algorithm + optional provider context.
- **Risks:** Encoding mismatch causes non-interoperable derived keys; low iteration counts weaken resistance.
- **Study notes:** Mostly for compatibility layers; modern code often uses higher-level PKCS12 wrappers.

### `sources/security/openssl/doc/man3/PKCS12_newpass.pod`
- **Purpose & role:** Changes password on existing PKCS12 structure.
- **Key symbols/config:** `PKCS12_newpass`.
- **Dependencies:** `<openssl/pkcs12.h>`, error stack APIs for diagnostics.
- **Risks:** Requires exact old password semantics (`""` vs `NULL` is significant); mixed UTF-8/ISO8859-1 handling can surprise users.
- **Study notes:** Useful operational API for rekey workflows without full parse/rebuild.

### `sources/security/openssl/doc/man3/PKCS12_pack_p7encdata.pod`
- **Purpose & role:** Packs safeBags into PKCS7 encryptedData contentInfo.
- **Key symbols/config:** `PKCS12_pack_p7encdata(_ex)`, `pbe_nid` can be PBE or cipher (PBES2 fallback for cipher nid).
- **Dependencies:** `<openssl/pkcs12.h>`, PKCS7, provider-aware `_ex`.
- **Risks:** Algorithm selection ambiguity (PBE vs cipher nid) can affect interop and security profile.
- **Study notes:** Mid-level builder API between bag creation and final PKCS12 assembly.

### `sources/security/openssl/doc/man3/PKCS12_parse.pod`
- **Purpose & role:** High-level PKCS12 parse into one key + matching cert + extra cert chain.
- **Key symbols/config:** `PKCS12_parse`.
- **Dependencies:** `<openssl/pkcs12.h>`, passphrase decoding rules.
- **Risks:** Only first key/cert pair returned; most attributes discarded except `friendlyName`/`localKeyID`.
- **Study notes:** Great for simple import paths, insufficient for multi-key or metadata-rich containers.

### `sources/security/openssl/doc/man3/PKCS5_PBE_keyivgen.pod`
- **Purpose & role:** PKCS#5 PBES1/PBES2/scrypt KDF+encryption helpers plus ASN.1 algorithm identifier builders.
- **Key symbols/config:** `PKCS5_*_keyivgen(_ex)`, `EVP_PBE_scrypt(_ex)`, `PKCS5_pbe*_set*`, `PKCS5_pbkdf2_set(_ex)`.
- **Dependencies:** `<openssl/evp.h>`, `<openssl/x509.h>`, provider fetch via `_ex`.
- **Risks:** PBES1/PBKDF1 legacy behavior and salt defaults can violate modern/FIPS policy if not overridden.
- **Study notes:** Important interop page for parsing/constructing encrypted key envelopes.

### `sources/security/openssl/doc/man3/PKCS5_PBKDF2_HMAC.pod`
- **Purpose & role:** PBKDF2 key derivation API.
- **Key symbols/config:** `PKCS5_PBKDF2_HMAC`, `_SHA1`.
- **Dependencies:** `<openssl/evp.h>`, digest selection.
- **Risks:** `iter < 1` is failure; provider-specific lower-bound policy may reject weak settings.
- **Study notes:** Core primitive; always enforce strong salt/iteration and modern digest.

### `sources/security/openssl/doc/man3/PKCS7_decrypt.pod`
- **Purpose & role:** Decrypts PKCS7 envelopedData.
- **Key symbols/config:** `PKCS7_decrypt`, flag `PKCS7_TEXT`.
- **Dependencies:** `<openssl/pkcs7.h>`, recipient cert/key selection.
- **Risks:** Requires matching cert/key pair; text mode can fail on non-`text/plain` payload.
- **Study notes:** Legacy API; certificate lookup behavior is limited and noted as a bug.

### `sources/security/openssl/doc/man3/PKCS7_encrypt.pod`
- **Purpose & role:** Builds PKCS7 envelopedData for recipients.
- **Key symbols/config:** `PKCS7_encrypt_ex`, `PKCS7_encrypt`, flags `TEXT/BINARY/STREAM`.
- **Dependencies:** `<openssl/pkcs7.h>`, recipient certs (RSA keys only), provider fetch via `_ex`.
- **Risks:** Stream mode returns partial structure requiring correct finalization; cipher choice drives interoperability.
- **Study notes:** Use `_ex` for provider-aware deployments; prefer modern ciphers over export-era defaults.

### `sources/security/openssl/doc/man3/PKCS7_get_octet_string.pod`
- **Purpose & role:** Returns internal ASN.1 octet string pointer from PKCS7 structure.
- **Key symbols/config:** `PKCS7_get_octet_string`.
- **Dependencies:** `<openssl/pkcs7.h>`.
- **Risks:** Borrowed internal pointer; must not free or outlive parent object.
- **Study notes:** Convenience accessor for data-type PKCS7 inspection.

### `sources/security/openssl/doc/man3/PKCS7_sign.pod`
- **Purpose & role:** Builds PKCS7 signedData, with support for detached/streaming/partial workflows.
- **Key symbols/config:** `PKCS7_sign_ex`, `PKCS7_sign`, flags `NOCERTS/DETACHED/BINARY/NOATTR/NOSMIMECAP/STREAM/PARTIAL`.
- **Dependencies:** `<openssl/pkcs7.h>`, signer cert/key, optional provider context.
- **Risks:** Stream/partial flows require explicit finalization; relaxed flags can omit critical metadata.
- **Study notes:** Strong reference for one-pass signing and multi-signer assembly patterns.

### `sources/security/openssl/doc/man3/PKCS7_sign_add_signer.pod`
- **Purpose & role:** Adds signer/certs/CRLs to existing PKCS7 signedData.
- **Key symbols/config:** `PKCS7_sign_add_signer`, `PKCS7_add_certificate`, `PKCS7_add_crl`, flags `REUSE_DIGEST/PARTIAL/NOCERTS/...`.
- **Dependencies:** `<openssl/pkcs7.h>`, usually paired with `PKCS7_sign(..., PKCS7_PARTIAL)` or re-signing flows.
- **Risks:** Without `REUSE_DIGEST`, structure remains incomplete until finalized; docs contain minor typos that can confuse (`*_signers`, `SIGNER_INO`).
- **Study notes:** Key API for advanced multi-signer and attribute-customization workflows.

### `sources/security/openssl/doc/man3/PKCS7_type_is_other.pod`
- **Purpose & role:** Tests whether content type is outside the standard listed PKCS7 types.
- **Key symbols/config:** `PKCS7_type_is_other`.
- **Dependencies:** `<openssl/pkcs7.h>`.
- **Risks:** Return semantics are inverted from naive expectation (`0` means matched known types, `1` means other).
- **Study notes:** Small helper, but easy source of logic bugs if return value is misread.

### `sources/security/openssl/doc/man3/PKCS7_verify.pod`
- **Purpose & role:** Verifies PKCS7 signedData and optionally extracts signer certificates.
- **Key symbols/config:** `PKCS7_verify`, `PKCS7_dataVerify`, `PKCS7_get0_signers`; flags `NOINTERN/NOCRL/TEXT/NOVERIFY/NOCHAIN/NOSIGS/NO_DUAL_CONTENT`.
- **Dependencies:** `<openssl/pkcs7.h>`, `X509_STORE`, optional extra certs/CRLs.
- **Risks:** Dangerous flag combinations can disable verification entirely; signer cert lookup excludes trusted store by design limitation.
- **Study notes:** Understand full verify pipeline and trust model before changing defaults.

### `sources/security/openssl/doc/man3/PKCS8_encrypt.pod`
- **Purpose & role:** Encrypt/decrypt PKCS8 private key info and build encrypted key containers.
- **Key symbols/config:** `PKCS8_encrypt/decrypt(_ex)`, `PKCS8_set0_pbe(_ex)`.
- **Dependencies:** `<openssl/x509.h>`, provider-aware `_ex`.
- **Risks:** Password encoding/parameter selection affects compatibility and security.
- **Study notes:** Core API behind PKCS#8 private key at-rest protection.

### `sources/security/openssl/doc/man3/PKCS8_pkey_add1_attr.pod`
- **Purpose & role:** Read/add PKCS8 attribute sets.
- **Key symbols/config:** `PKCS8_pkey_get0_attrs`, `PKCS8_pkey_add1_attr*`.
- **Dependencies:** `<openssl/x509.h>`, `X509_ATTRIBUTE` stack.
- **Risks:** Attribute handling across toolchains may be inconsistent; validate consumer behavior.
- **Study notes:** Useful when embedding metadata in PKCS8 containers.

### `sources/security/openssl/doc/man3/RAND_add.pod`
- **Purpose & role:** Manual entropy mixing/status/poll APIs; includes deprecated compatibility entry points.
- **Key symbols/config:** `RAND_status`, `RAND_poll`, `RAND_add`, `RAND_seed`, `RAND_keep_random_devices_open`; deprecated `RAND_event`, `RAND_screen`.
- **Dependencies:** `<openssl/rand.h>`, default provider behavior and entropy source configuration.
- **Risks:** In FIPS mode, app-provided data is additional input, not trusted reseed entropy.
- **Study notes:** Modern OpenSSL auto-seeds; manual seeding is usually unnecessary.

### `sources/security/openssl/doc/man3/RAND_bytes.pod`
- **Purpose & role:** Primary CSPRNG output APIs (public/private DRBG) and provider override hook.
- **Key symbols/config:** `RAND_bytes`, `RAND_priv_bytes`, `_ex` variants with `strength`, `RAND_set1_random_provider`, deprecated `RAND_pseudo_bytes`.
- **Dependencies:** `<openssl/rand.h>`, optional `OSSL_LIB_CTX`, providers.
- **Risks:** Always check return values; provider override is not thread-safe per docs.
- **Study notes:** Use `RAND_priv_bytes` for secrets; `_ex` when explicit context/strength required.

### `sources/security/openssl/doc/man3/RAND_cleanup.pod`
- **Purpose & role:** Documents deprecated no-op cleanup call.
- **Key symbols/config:** `RAND_cleanup` (deprecated/no effect since 1.1.0).
- **Dependencies:** `<openssl/rand.h>`.
- **Risks:** Calling implies outdated lifecycle assumptions.
- **Study notes:** Initialization/teardown is automatic in modern OpenSSL.

### `sources/security/openssl/doc/man3/RAND_egd.pod`
- **Purpose & role:** Legacy entropy daemon (EGD) query APIs.
- **Key symbols/config:** `RAND_egd`, `RAND_egd_bytes`, `RAND_query_egd_bytes`.
- **Dependencies:** `<openssl/rand.h>`, local EGD socket protocol.
- **Risks:** Legacy deployment-only; unsupported/absent daemon yields failures.
- **Study notes:** Mostly historical; useful only on old systems without native entropy sources.

### `sources/security/openssl/doc/man3/RAND_get0_primary.pod`
- **Purpose & role:** Access/replace global DRBG contexts (primary/public/private).
- **Key symbols/config:** `RAND_get0_{primary,public,private}`, `RAND_set0_{public,private}`.
- **Dependencies:** `<openssl/rand.h>`, `EVP_RAND_CTX`, library context behavior.
- **Risks:** Primary DRBG access is not thread-safe; set calls are thread-local in effect.
- **Study notes:** Prefer configuration at init time rather than mutating active shared instances.

### `sources/security/openssl/doc/man3/RAND_load_file.pod`
- **Purpose & role:** Seed-file load/save and default path resolution APIs.
- **Key symbols/config:** `RAND_load_file`, `RAND_write_file`, `RAND_file_name`, env `RANDFILE`.
- **Dependencies:** `<openssl/rand.h>`, filesystem/OS env.
- **Risks:** Seed file confidentiality/integrity is critical; non-regular files can block or side-effect.
- **Study notes:** Operational API for long-lived/nonstandard environments, less common on modern platforms.

### `sources/security/openssl/doc/man3/RAND_set_DRBG_type.pod`
- **Purpose & role:** Configures DRBG and seed source types for a library context.
- **Key symbols/config:** `RAND_set_DRBG_type`, `RAND_set_seed_source_type`.
- **Dependencies:** `<openssl/rand.h>`, provider fetch for RNG/seed implementations.
- **Risks:** Must be called before RNG instances are created; late calls fail.
- **Study notes:** Important control point for custom entropy or deterministic test environments.

### `sources/security/openssl/doc/man3/RAND_set_rand_method.pod`
- **Purpose & role:** Deprecated RAND_METHOD selection APIs.
- **Key symbols/config:** `RAND_OpenSSL`, `RAND_set_rand_method`, `RAND_get_rand_method`.
- **Dependencies:** `<openssl/rand.h>`, legacy method table.
- **Risks:** Deprecated in 3.0; switching methods can bypass newer provider-based expectations.
- **Study notes:** Migration target is `EVP_RAND` + `RAND_set_DRBG_type`.

### `sources/security/openssl/doc/man3/RC4_set_key.pod`
- **Purpose & role:** Legacy low-level RC4 stream cipher APIs.
- **Key symbols/config:** `RC4_set_key`, `RC4` (deprecated).
- **Dependencies:** `<openssl/rc4.h>`, replacement via EVP APIs.
- **Risks:** RC4 is obsolete/insecure for modern use; stream-cipher misuse (keystream reuse) is catastrophic.
- **Study notes:** Treat as compatibility-only documentation.

### `sources/security/openssl/doc/man3/RIPEMD160_Init.pod`
- **Purpose & role:** Legacy RIPEMD160 one-shot/streaming hash APIs.
- **Key symbols/config:** `RIPEMD160`, `RIPEMD160_Init/Update/Final` (deprecated).
- **Dependencies:** `<openssl/ripemd.h>`, replacement via EVP digest APIs.
- **Risks:** Low-level legacy digest APIs increase migration burden; hash choice may be policy-restricted.
- **Study notes:** Use EVP digest interface for algorithm agility/provider integration.

### `sources/security/openssl/doc/man3/RSA_blinding_on.pod`
- **Purpose & role:** Legacy toggles for RSA blinding against timing attacks.
- **Key symbols/config:** `RSA_blinding_on`, `RSA_blinding_off` (deprecated).
- **Dependencies:** `<openssl/rsa.h>`.
- **Risks:** Deprecated low-level control; modern EVP/provider paths should manage side-channel defenses.
- **Study notes:** Historical context for why blinding exists; not recommended for new code.

### `sources/security/openssl/doc/man3/RSA_check_key.pod`
- **Purpose & role:** Legacy RSA private-key integrity checks.
- **Key symbols/config:** `RSA_check_key_ex`, `RSA_check_key` (deprecated).
- **Dependencies:** `<openssl/rsa.h>`, BN prime checks, error stack.
- **Risks:** Requires full private components; unusable for partial/opaque keys; deprecated bypasses encapsulation.
- **Study notes:** Replace with EVP key check APIs (`public/private/pairwise_check`).

### `sources/security/openssl/doc/man3/RSA_generate_key.pod`
- **Purpose & role:** RSA key generation; highlights modern `EVP_RSA_gen` and deprecated low-level generators.
- **Key symbols/config:** `EVP_RSA_gen`, deprecated `RSA_generate_key_ex`, `RSA_generate_multi_prime_key`, old `RSA_generate_key`.
- **Dependencies:** `<openssl/rsa.h>`, RNG readiness, BN callback flow.
- **Risks:** Insecure small key sizes; multi-prime limits vary by modulus size; deprecated APIs.
- **Study notes:** Prefer EVP keygen APIs; this page is useful for legacy callback semantics.

### `sources/security/openssl/doc/man3/RSA_get0_key.pod`
- **Purpose & role:** Legacy getters/setters for RSA internals (including multi-prime fields/flags).
- **Key symbols/config:** `RSA_set0_*`, `RSA_get0_*`, multi-prime getters/setters, flag controls, version query (all deprecated).
- **Dependencies:** `<openssl/rsa.h>`, BIGNUM ownership semantics.
- **Risks:** Ownership transfer and borrowed-pointer confusion are common; deprecated direct-structure manipulation.
- **Study notes:** Replace data access with `EVP_PKEY_get_bn_param` and higher-level EVP abstractions.

### `sources/security/openssl/doc/man3/RSA_meth_new.pod`
- **Purpose & role:** Legacy API to build custom `RSA_METHOD` implementations.
- **Key symbols/config:** `RSA_meth_new/dup/free`, accessor/setter family for op callbacks (all deprecated).
- **Dependencies:** `<openssl/rsa.h>`, legacy method-table architecture.
- **Risks:** Complex, error-prone callback surface; superseded by provider model.
- **Study notes:** Important only when auditing historical ENGINE/RSA_METHOD integrations.

### `sources/security/openssl/doc/man3/RSA_new.pod`
- **Purpose & role:** Legacy RSA object allocation/free routines.
- **Key symbols/config:** `RSA_new`, `RSA_free` (deprecated).
- **Dependencies:** `<openssl/rsa.h>`.
- **Risks:** New code should avoid direct RSA object lifecycle.
- **Study notes:** Migration path is EVP_PKEY-based key objects.

### `sources/security/openssl/doc/man3/RSA_padding_add_PKCS1_type_1.pod`
- **Purpose & role:** Legacy low-level RSA padding add/check primitives.
- **Key symbols/config:** PKCS#1 v1.5 type1/type2, OAEP, OAEP MGF1, none (all deprecated).
- **Dependencies:** `<openssl/rsa.h>`, RNG for add functions.
- **Risks:** High side-channel and oracle-attack risk if used directly (explicit Bleichenbacher warning).
- **Study notes:** Prefer EVP PKEY APIs that encapsulate safer handling.

### `sources/security/openssl/doc/man3/RSA_print.pod`
- **Purpose & role:** Legacy human-readable printing of RSA/DSA/DH key params.
- **Key symbols/config:** `RSA_print*`, `DSA_print*`, `DHparams_print*` (deprecated).
- **Dependencies:** `<openssl/{rsa,dsa,dh}.h>`, BIO/FILE output.
- **Risks:** Deprecated low-level types; potential accidental key material exposure in logs.
- **Study notes:** Replace with `EVP_PKEY_print_*` APIs.

### `sources/security/openssl/doc/man3/RSA_private_encrypt.pod`
- **Purpose & role:** Legacy low-level “private encrypt/public decrypt” signature-like primitives.
- **Key symbols/config:** `RSA_private_encrypt`, `RSA_public_decrypt` (deprecated).
- **Dependencies:** `<openssl/rsa.h>`, padding modes.
- **Risks:** Easy misuse; should not replace full signature APIs.
- **Study notes:** Prefer `EVP_PKEY_sign` / `EVP_PKEY_verify_recover`.

### `sources/security/openssl/doc/man3/RSA_public_encrypt.pod`
- **Purpose & role:** Legacy low-level RSA encryption/decryption primitives.
- **Key symbols/config:** `RSA_public_encrypt`, `RSA_private_decrypt` (deprecated); paddings PKCS1 v1.5, OAEP, none.
- **Dependencies:** `<openssl/rsa.h>`, RNG behavior, provider implementation details.
- **Risks:** PKCS1 v1.5 padding oracle concerns; explicit side-channel handling guidance for failures.
- **Study notes:** Use EVP encryption/decryption APIs and OAEP defaults for new designs.

### `sources/security/openssl/doc/man3/RSA_set_method.pod`
- **Purpose & role:** Legacy selection of RSA methods/defaults and per-key method binding.
- **Key symbols/config:** `RSA_set/get_default_method`, `RSA_set/get_method`, `RSA_PKCS1_OpenSSL`, `RSA_new_method` (deprecated).
- **Dependencies:** `<openssl/rsa.h>`, historical ENGINE model.
- **Risks:** Global default setter is not thread-safe; method swapping can break key compatibility.
- **Study notes:** Provider APIs supersede method/engine customization.

### `sources/security/openssl/doc/man3/RSA_sign.pod`
- **Purpose & role:** Legacy RSA signature verify/sign wrappers (RSASSA-PKCS1-v1_5).
- **Key symbols/config:** `RSA_sign`, `RSA_verify` (deprecated), `type` digest NID including special `NID_md5_sha1`.
- **Dependencies:** `<openssl/rsa.h>`, lower-level RSA ops and error stack.
- **Risks:** Deprecated, algorithm agility limited, encourages direct RSA usage patterns.
- **Study notes:** Replace with EVP signing/verification for modern provider-based cryptography.

