# Research: sources/security/openssl/crypto/pem/pem_local.h

Source group: `group-026898-67d5e91c1d6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/pem/build.info`
- **Purpose:** Declares the PEM module build inputs for `libcrypto`.
- **Important symbols/configuration:** `LIBS=../../libcrypto`; `SOURCE[../../libcrypto]` lists PEM implementation units.
- **Dependencies:** OpenSSL build system metadata; ties compilation units into one archive target.
- **Integration role:** Defines the PEM subsystem surface by deciding which `.c` files are compiled and linked.
- **Risks:** Omission/order mistakes here can silently remove APIs or break link-time symbol availability.
- **Study notes:** Use this file as the entry map for PEM internals; each listed file corresponds to a functional slice (generic PEM I/O, key handling, PKCS#8, PVK, errors, object-specific wrappers).

## FILE: `sources/security/openssl/crypto/pem/pem_all.c`
- **Purpose:** Aggregates many object-specific PEM read/write APIs via macros and legacy key adapters.
- **Important symbols/configuration:** `IMPLEMENT_PEM_rw`, `IMPLEMENT_PEM_write(_cb)`, `IMPLEMENT_PEM_provided_write`; helpers `pkey_get_rsa/dsa/eckey`; `OPENSSL_NO_*` and `OPENSSL_NO_DEPRECATED_3_0` gates.
- **Dependencies:** EVP_PKEY extraction, ASN.1 d2i routines (`d2i_DHparams`, `d2i_DHxparams`), BIO/FILE wrappers, PEM core utilities.
- **Integration role:** Public compatibility layer exposing classic functions like `PEM_read_bio_RSAPrivateKey`, `PEM_read_bio_DHparams`, `PEM_write_bio_PUBKEY`.
- **Risks:** Legacy low-level key APIs, ownership transfer subtleties (`*rsa/*dsa/*eckey` replacement), conditional feature removal via compile-time flags.
- **Study notes:** This file is mostly API glue; real parsing/encoding behavior lives in `pem_lib.c`, `pem_pkey.c`, and `pem_pk8.c`.

## FILE: `sources/security/openssl/crypto/pem/pem_err.c`
- **Purpose:** Registers PEM library reason-code to string mappings.
- **Important symbols/configuration:** `PEM_str_reasons[]`; `ossl_err_load_PEM_strings()`.
- **Dependencies:** OpenSSL ERR framework (`ERR_PACK`, `ERR_load_strings_const`), generated headers `pemerr.h`.
- **Integration role:** Makes PEM failures human-readable across the library/app error stack.
- **Risks:** Generated file; manual edits are lost. Missing registration degrades diagnostics, not core functionality.
- **Study notes:** Error reasons here are a quick index of PEM failure modes (bad base64, header issues, unsupported cipher/key type, PVK parse errors).

## FILE: `sources/security/openssl/crypto/pem/pem_info.c`
- **Purpose:** Reads/writes `X509_INFO` bundles (cert, CRL, key material) from/to PEM streams.
- **Important symbols/configuration:** `PEM_X509_INFO_read_bio_ex`, `PEM_X509_INFO_write_bio`; `raw` path for encrypted PKCS#8 payload retention; `libctx/propq` aware allocations (`X509_new_ex`).
- **Dependencies:** PEM low-level read (`PEM_read_bio`), ASN.1 decoders (`d2i_X509`, `d2i_AutoPrivateKey`, `d2i_PrivateKey_ex`), EVP cipher header handling.
- **Integration role:** Bulk loader used by legacy flows that ingest mixed PEM blocks in one file.
- **Risks:** Complex loop/state machine; mixed ownership of `xi`, `enc_data`, and stack pushes can be error-prone; write path currently favors RSA private-key output behavior in `X509_INFO`.
- **Study notes:** Key logic is “append current `X509_INFO` when same-type slot already occupied,” enabling multi-object concatenated PEM parsing.

## FILE: `sources/security/openssl/crypto/pem/pem_lib.c`
- **Purpose:** Core PEM engine: password callback defaults, header parsing/decryption, base64 framing, generic PEM read/write primitives.
- **Important symbols/configuration:** `PEM_def_callback`, `PEM_get_EVP_CIPHER_INFO`, `PEM_do_header`, `PEM_read_bio_ex`, `PEM_write_bio`, `check_pem`, secure-memory flags (`PEM_FLAG_SECURE`, `PEM_FLAG_EAY_COMPATIBLE`, `PEM_FLAG_ONLY_B64`).
- **Dependencies:** EVP encode/decode and cipher APIs, BIO memory/file APIs, ASN.1 serializer callbacks (`i2d`/`d2i`), legacy key-type lookup (`evp_pkey_asn1_find_str`).
- **Integration role:** Foundation used by all higher PEM object wrappers (`pem_all.c`, `pem_pkey.c`, `pem_oth.c`, etc.).
- **Risks:** Legacy PEM encryption uses `EVP_BytesToKey(..., EVP_md5(), ...)`; header parser intentionally limited (no folded headers); strict line handling can reject malformed but common inputs.
- **Study notes:** `PEM_read_bio_ex` is the critical path: find BEGIN/END, split header/data, base64 decode, return normalized buffers with optional secure allocation.

## FILE: `sources/security/openssl/crypto/pem/pem_local.h`
- **Purpose:** Internal PEM macros/constants, especially provider-based encoder write helpers with legacy fallback.
- **Important symbols/configuration:** `PEM_SELECTION_*`, `PEM_STRUCTURE_*`; macro families `IMPLEMENT_PEM_provided_write*`; fallback jumps to `PEM_ASN1_write*`.
- **Dependencies:** OSSL encoder framework (`OSSL_ENCODER_CTX_*`), PEM API signatures/macros.
- **Integration role:** Centralizes boilerplate for generating consistent PEM write APIs across FILE/BIO and `_ex` variants.
- **Risks:** Macro-heavy control flow (`goto legacy`) is hard to debug; fallback path differences can cause behavior divergence between provider and legacy encoders.
- **Study notes:** Understand this header before reading generated-looking API bodies in `pem_all.c`/`pem_pkey.c`.

## FILE: `sources/security/openssl/crypto/pem/pem_oth.c`
- **Purpose:** Generic ASN.1 object reader for non-private-key PEM payloads.
- **Important symbols/configuration:** `PEM_ASN1_read_bio`.
- **Dependencies:** `PEM_bytes_read_bio` for PEM extraction/decryption; caller-supplied `d2i` decoder.
- **Integration role:** Reusable “decode bytes into object” helper used by many object-specific wrappers.
- **Risks:** Type-safety is callback-driven (`void *`/`d2i_of_void`), so misuse at call sites can surface as ASN.1 decode failures.
- **Study notes:** Minimal adapter; almost all policy (matching header names, decrypting PEM content) is delegated to `pem_lib.c`.

## FILE: `sources/security/openssl/crypto/pem/pem_pk8.c`
- **Purpose:** PKCS#8-specific private key PEM/DER read-write, with provider encoder path and legacy fallback.
- **Important symbols/configuration:** `do_pk8pkey`, `PEM_write_bio_PKCS8PrivateKey(_nid)`, `i2d_PKCS8PrivateKey_*`, `d2i_PKCS8PrivateKey_bio`; `nid == -1` selects modern encoder path.
- **Dependencies:** OSSL_ENCODER, PKCS#8/PKCS#12 routines (`EVP_PKEY2PKCS8`, `PKCS8_encrypt`, `PKCS8_decrypt`), PEM password callback logic.
- **Integration role:** Main compatibility bridge for applications expecting OpenSSL’s PKCS#8 helper APIs.
- **Risks:** Two-path behavior (provider vs legacy) can differ; legacy encrypted output depends on older PBE/NID flows; passphrase handling must remain carefully bounded/cleansed.
- **Study notes:** Good example of OpenSSL 3.x transition strategy: prefer provider encoding, retain legacy semantics when required.

## FILE: `sources/security/openssl/crypto/pem/pem_pkey.c`
- **Purpose:** High-level public/private/parameter EVP_PKEY PEM I/O with decoder-first strategy and legacy fallback.
- **Important symbols/configuration:** `pem_read_bio_key_decoder`, `pem_read_bio_key_legacy`, `pem_read_bio_key`; `PEM_read_bio_{PUBKEY,PrivateKey,Parameters}_ex`; `PEM_write_bio_PrivateKey_ex`; `PEM_write_bio_PrivateKey_traditional`.
- **Dependencies:** OSSL_DECODER, passphrase cache helpers (`internal/passphrase.h`), legacy ASN.1 key decoders, `pem_local.h` macro machinery.
- **Integration role:** Core EVP_PKEY entrypoint for consumers; encapsulates provider-era and legacy algorithm-specific key parsing.
- **Risks:** Behavior depends on BIO seekability/tell; fallback logic can mask root-cause errors if not read carefully; traditional private-key write unsupported for some provided keys.
- **Study notes:** Selection masks (`EVP_PKEY_PUBLIC_KEY`, `EVP_PKEY_KEYPAIR`, `EVP_PKEY_KEY_PARAMETERS`) are the key to understanding what components are required/optional.

## FILE: `sources/security/openssl/crypto/pem/pem_sign.c`
- **Purpose:** PEM signing convenience wrappers around EVP digest/sign APIs.
- **Important symbols/configuration:** `PEM_SignInit`, `PEM_SignUpdate`, `PEM_SignFinal`.
- **Dependencies:** EVP digest/sign primitives; base64 output via `EVP_EncodeBlock`.
- **Integration role:** Legacy API support for PEM-style signature generation.
- **Risks:** Caller must pre-size `sigret` for base64-encoded signature; API is older style and less explicit than modern EVP_PKEY signing workflows.
- **Study notes:** `PEM_SignFinal` signs binary digest then base64-encodes into caller buffer, unlike many modern APIs that return raw signature bytes.

## FILE: `sources/security/openssl/crypto/pem/pem_x509.c`
- **Purpose:** Defines X.509 certificate PEM read/write functions.
- **Important symbols/configuration:** `IMPLEMENT_PEM_rw(X509, X509, PEM_STRING_X509, X509)`.
- **Dependencies:** Macro infrastructure from `<openssl/pem.h>` and core PEM ASN.1 machinery.
- **Integration role:** Thin API surface exposing `PEM_read_*_X509` / `PEM_write_*_X509`.
- **Risks:** Minimal local logic; behavior is inherited from shared PEM/ASN.1 internals.
- **Study notes:** Canonical example of macro-generated object wrappers.

## FILE: `sources/security/openssl/crypto/pem/pem_xaux.c`
- **Purpose:** Defines trusted X.509 AUX PEM read/write functions.
- **Important symbols/configuration:** `IMPLEMENT_PEM_rw(X509_AUX, X509, PEM_STRING_X509_TRUSTED, X509_AUX)`.
- **Dependencies:** Same macro/PEM core as `pem_x509.c`.
- **Integration role:** Handles “trusted cert” PEM label path (`X509_TRUSTED`) with AUX data support.
- **Risks:** Header-label mismatches can route to wrong parse expectations if callers use plain cert vs trusted cert APIs incorrectly.
- **Study notes:** Complements `pem_x509.c`; same object type (`X509`) but different PEM string/ASN.1 variant.

## FILE: `sources/security/openssl/crypto/pem/pvkfmt.c`
- **Purpose:** Implements Microsoft key blob/PVK import-export (RSA/DSA), including optional PVK encryption handling.
- **Important symbols/configuration:** Blob/PVK constants (`MS_*MAGIC`, `MS_PVKMAGIC`), parsers (`ossl_do_blob_header`, `ossl_do_PVK_header`), converters (`ossl_b2i_*`, `i2b_*`, `do_PVK_body_key`), RC4-based PVK encryption path.
- **Dependencies:** Low-level RSA/DSA/BN APIs, EVP_PKEY wrapping, KDF (`PVKKDF`), RC4 cipher fetch/use, BIO I/O.
- **Integration role:** Legacy interoperability layer for Windows key container formats outside standard PKCS#8/SubjectPublicKeyInfo.
- **Risks:** Legacy crypto and formats (RC4, SHA1-based derivation, fixed-size DSA assumptions); many strict format checks; careful bounds validation is critical to avoid parse issues.
- **Study notes:** Security-sensitive parsing code with explicit length/magic validation; follow ownership/cleanup paths closely when auditing memory and key material handling.

