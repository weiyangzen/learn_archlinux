# Research: sources/security/openssl/ssl/ech/ech_ssl_apis.c

Source group: `group-027067-25fe2a7eae1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/ssl/ech/build.info`
- **Purpose:** Registers ECH implementation units into `libssl`.
- **Important symbols/config:** `SOURCE[$LIBSSL]=ech_ssl_apis.c ech_store.c ech_internal.c ech_helper.c`; `$LIBSSL=../../libssl`.
- **Dependencies:** OpenSSL build system `build.info` conventions.
- **Integration role:** This is the link point that makes ECH API, storage, parser, and protocol logic part of the SSL library build.
- **Risks:** Missing/incorrect file list would silently drop ECH capabilities or cause unresolved symbols.
- **Study notes:** Useful map of ECH module split: public-ish APIs (`ech_ssl_apis`), config store (`ech_store`), protocol core (`ech_internal`), shared parsing helpers (`ech_helper`).

## `sources/security/openssl/ssl/ech/ech_helper.c`
- **Purpose:** Small helper utilities for ECH encoding/parsing.
- **Important symbols/config:**  
  `OSSL_ECH_CONTEXT_STRING` (`"tls ech"`), `ossl_ech_make_enc_info()`, `ossl_ech_helper_get_ch_offsets()`.
- **Dependencies:** `WPACKET`/`PACKET` parsing APIs, TLS constants (`TLS1_2_VERSION`, `TLSEXT_TYPE_ech`, `TLSEXT_TYPE_server_name`).
- **Integration role:** Supplies reusable primitives used by core ECH logic (notably HPKE info construction and ClientHello offset discovery).
- **Risks:** Offset logic intentionally returns success in some truncation cases for test compatibility; callers must not treat missing offsets as full parse success.
- **Study notes:** The helper is defensive with untrusted input, but behavior is “best-effort parse” rather than strict validation.

## `sources/security/openssl/ssl/ech/ech_internal.c`
- **Purpose:** Core ECH protocol implementation for client/server handshake flow.
- **Important symbols/config:**  
  `OSSL_ECH_ACCEPT_CONFIRM_STRING`, `OSSL_ECH_HRR_CONFIRM_STRING`; connection/context lifecycle (`ossl_ech_conn_init/clear`), GREASE (`ossl_ech_send_grease`), config selection (`ossl_ech_pick_matching_cfg`), inner CH encoding/decode/decompression, early decrypt (`ossl_ech_early_decrypt`), confirm computation (`ossl_ech_calc_confirm`), transcript/keyshare management (`ossl_ech_intbuf_*`, `ossl_ech_stash/un-stash_keyshares`), padding (`OSSL_ECH_PADDING_TARGET`, `OSSL_ECH_PADDING_INCREMENT`).
- **Dependencies:** HPKE (`OSSL_HPKE_*`), HKDF via EVP, TLS transcript/hash internals, extension parser/constructor internals, `PACKET`/`WPACKET`, SSL state machine internals.
- **Integration role:** Bridges ECH into TLS handshake: constructs encrypted outer extension on client, decrypts/reconstitutes inner CH on server, manages HRR path, and drives acceptance confirmation semantics.
- **Risks:** High complexity and statefulness (HRR branches, transcript rewrites, GREASE fallback) make regression risk significant; many fatal-error exits depend on exact packet invariants and cached offsets.
- **Study notes:** Track lifecycle by phases: init → construct/send → early decrypt (server) / confirm check (client) → swap inner/outer state. The `s->ext.ech.*` state bag is central.

## `sources/security/openssl/ssl/ech/ech_local.h`
- **Purpose:** Internal ECH data model, constants, macros, and prototypes.
- **Important symbols/config:**  
  `OSSL_ECH_SUPERVERBOSE` (enabled here), ECH status constants (`OSSL_ECH_*`), structs (`OSSL_ECHEXT`, `OSSL_ECHSTORE_ENTRY`, `OSSL_ECHSTORE`, `OSSL_ECH_CTX`, `OSSL_ECH_CONN`), `ECH_SAME_EXT` macro, internal API declarations.
- **Dependencies:** OpenSSL SSL/HPKE headers, internal packet/statem headers.
- **Integration role:** Shared contract between ECH source files and SSL internals; defines persistent per-`SSL_CTX`/per-connection ECH state.
- **Risks:** `OSSL_ECH_SUPERVERBOSE` being hard-defined can increase trace volume and leak sensitive diagnostics if tracing is enabled in production builds.
- **Study notes:** `OSSL_ECH_CONN` fields explain most runtime behavior and are the best entry point for understanding handshake transitions.

## `sources/security/openssl/ssl/ech/ech_ssl_apis.c`
- **Purpose:** Public SSL/SSL_CTX-facing ECH API surface and status reporting.
- **Important symbols/config:**  
  Set/get store (`SSL*_set1/get1_echstore`), name APIs (`SSL_ech_set1_server_names`, outer-only name), ALPN APIs, status (`SSL_ech_get1_status`), GREASE controls (`SSL_ech_set1_grease_suite`, `SSL_ech_set_grease_type`), callback setters, retry-config getter, raw config-list setter.
- **Dependencies:** SSL object unwrap helpers, internal ECH duplication/storage/status fields.
- **Integration role:** Entry point for applications to configure ECH, inspect outcomes, and retrieve retry configs.
- **Risks:** API semantic mismatch vs ALPN legacy APIs (success/error polarity differences noted in comments) can cause caller misuse; status depends on nuanced internal flags and verify result combinations.
- **Study notes:** This file is policy-facing glue; heavy logic still resides in `ech_internal.c` and `ech_store.c`.

## `sources/security/openssl/ssl/ech/ech_store.c`
- **Purpose:** ECH config store management: parse, validate, generate, serialize, and key association.
- **Important symbols/config:**  
  Parsing helpers (`ech_bio2buf`, `ech_check_format`, `ech_decode_one_entry`, `ech_decode_and_flatten`), validation (`ech_final_config_checks`), store APIs (`OSSL_ECHSTORE_new/free/read/write/downselect/flush`), generation (`OSSL_ECHSTORE_new_config`), PEM/key association (`OSSL_ECHSTORE_set1_key_and_read_pem`).
- **Dependencies:** BIO/PEM, PACKET/WPACKET, RAND, EVP/HPKE, X509 hostname validation.
- **Integration role:** Provides canonical source of ECHConfig entries consumed by both client selection and server decryption.
- **Risks:** Input-format autodetection (binary vs base64) and partial-version acceptance require careful caller expectations; several size/length checks are critical to avoid malformed-config acceptance.
- **Study notes:** Strong separation between decode/parsing and final semantic checks; `ech_final_config_checks()` is the main gate for suite/public-name safety.

