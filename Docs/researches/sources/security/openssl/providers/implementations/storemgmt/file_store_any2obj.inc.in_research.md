# Research: sources/security/openssl/providers/implementations/storemgmt/file_store_any2obj.inc.in

Source group: `group-027060-49c04e95e4d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/providers/implementations/storemgmt/build.info`
- **Purpose:** Build wiring for store management objects in the default provider static library (`../../libdefault.a`).
- **Important symbols/configuration:** `SOURCE[$STORE_GOAL]` includes `file_store.c` and `file_store_any2obj.c`; conditionally includes `winstore_store.c` when `winstore` is not disabled.
- **Dependencies:** OpenSSL build system conditionals (`IF[{- !$disabled{winstore} -}]`).
- **Integration role:** Controls whether Windows certificate store support is compiled into provider store management.
- **Risks:** Feature skew across platforms/build flags; behavior differs when `winstore` is disabled.
- **Study notes:** Track resulting generated provider algorithm tables to confirm `winstore` dispatch visibility on Windows builds.

## FILE: `sources/security/openssl/providers/implementations/storemgmt/file_store.c`
- **Purpose:** Core `file:` STORE implementation for provider side; supports reading from regular files and directory enumeration.
- **Important symbols/configuration:** `file_ctx_st` state (`IS_FILE`/`IS_DIR`), `uri_file_stat()`, `file_set_ctx_params()`, `file_setup_decoders()`, `file_load_*`, dispatch table `ossl_file_store_functions`.
- **Dependencies:** BIO/CORE_BIO bridge, `OSSL_DECODER_CTX`, internal `ossl_any_to_obj_algorithm`, generated param decoder helpers from `file_store.inc`, filesystem/stat and `OPENSSL_DIR_*`.
- **Integration role:** Acts as a “store-to-object” bridge, creating object abstractions via decoder pipeline and emitting through STORE callback contract.
- **Risks:** URI/path edge cases (notably `file:` authority handling and Windows drive forms), directory filtering assumptions for hashed cert filenames, potential silent decode fallthrough on unsupported formats, fatal-error state impacts EOF behavior.
- **Study notes:** Important control path is `file_open -> file_set_ctx_params -> file_load`; decoder setup is lazy and reused per context, so parameter changes timing matters.

## FILE: `sources/security/openssl/providers/implementations/storemgmt/file_store.inc.in`
- **Purpose:** Template generating parameter-decoder glue for `file_set_ctx_params`.
- **Important symbols/configuration:** `produce_param_decoder('file_set_ctx_params', ...)` for `OSSL_STORE_PARAM_PROPERTIES`, `...EXPECT`, `...SUBJECT`, `...INPUT_TYPE`.
- **Dependencies:** Perl-side `OpenSSL::paramnames` codegen pipeline.
- **Integration role:** Produces typed extraction helpers and settable param list consumed by `file_store.c`.
- **Risks:** Param schema drift between template and C usage can break runtime param parsing.
- **Study notes:** Check generated `file_store.inc` to confirm field names/types (`propq`, `expect`, `sub`, `type`) match current C struct usage.

## FILE: `sources/security/openssl/providers/implementations/storemgmt/file_store_any2obj.c`
- **Purpose:** Internal “last resort” decoders that wrap raw input blobs as generic STORE objects (`DER`, `MSBLOB`, `PVK`, `RAW`).
- **Important symbols/configuration:** `any2obj_ctx_st`, `any2obj_set_ctx_params()`, `any2obj_decode_final()`, format-specific decoders (`der2obj_decode`, `msblob2obj_decode`, `pvk2obj_decode`, `raw2obj_decode`), `ossl_any_to_obj_algorithm`.
- **Dependencies:** Internal ASN.1 and PEM blob/PVK helpers (`asn1_d2i_read_bio`, `ossl_do_blob_header`, `ossl_do_PVK_header`), provider BIO bridge, generated params from `file_store_any2obj.inc`.
- **Integration role:** Injected by `file_store.c`/`winstore_store.c` into decoder chain to convert otherwise-unclaimed bytes into object-param payloads.
- **Risks:** `RAW` path hard-caps at `MAX_RAW_KEY_SIZE` (2048 bytes), potential format misclassification by header heuristics, intentionally permissive behavior may surface opaque “unknown object” payloads upstream.
- **Study notes:** Decoder is intentionally non-validating beyond basic envelope checks; semantic interpretation is deferred to later decoders/consumers.

## FILE: `sources/security/openssl/providers/implementations/storemgmt/file_store_any2obj.inc.in`
- **Purpose:** Template generating context param decoder for internal any2obj decoder.
- **Important symbols/configuration:** Exposes only `OSSL_OBJECT_PARAM_DATA_STRUCTURE` -> `datastruct`.
- **Dependencies:** `OpenSSL::paramnames` codegen.
- **Integration role:** Allows upstream setup code to pass structure hints into emitted object params.
- **Risks:** Minimal but sensitive to constant/name mismatch with C usage (`ctx->data_structure`).
- **Study notes:** Confirm generated settable param list is wired in dispatch (`any2obj_settable_ctx_params`).

## FILE: `sources/security/openssl/providers/implementations/storemgmt/winstore_store.c`
- **Purpose:** Windows-specific STORE backend reading certificates from system store (`ROOT`) via CryptoAPI.
- **Important symbols/configuration:** `winstore_ctx_st`, state machine (`STATE_IDLE/READ/EOF`), `winstore_open`, `winstore_set_ctx_params`, `setup_decoder`, `winstore_load`, dispatch table `ossl_winstore_store_functions`.
- **Dependencies:** Windows `wincrypt.h` APIs (`CertOpenSystemStoreW`, `CertFindCertificateInStore`, `CertFreeCertificateContext`, `CertCloseStore`), OpenSSL decoder stack, shared `ossl_any_to_obj_algorithm`.
- **Integration role:** Implements URI scheme `org.openssl.winstore:` and feeds DER cert bytes through provider decoder pipeline to emit STORE objects.
- **Risks:** Windows-only behavior and API semantics, limited scope (ROOT store only), attach unsupported, subject filtering relies on exact DER blob match, decoder context reused with mutable `propq`.
- **Study notes:** Enumeration happens through repeated `CertFindCertificateInStore` calls with previous context; reset path is triggered when `propq` or subject changes.

## FILE: `sources/security/openssl/providers/implementations/storemgmt/winstore_store.inc.in`
- **Purpose:** Template generating parameter parsing helpers for `winstore_set_ctx_params`.
- **Important symbols/configuration:** Supports `OSSL_STORE_PARAM_SUBJECT` (`sub`) and `OSSL_STORE_PARAM_PROPERTIES` (`propq`).
- **Dependencies:** `OpenSSL::paramnames` generation.
- **Integration role:** Provides typed decoding + settable list for runtime context updates used to reset and re-enumerate Windows store.
- **Risks:** If param definitions diverge from C logic, filtering/reset behavior may silently fail.
- **Study notes:** Keep aligned with `winstore_set_ctx_params` memory lifecycle (`propq` and `subject` replacement).

