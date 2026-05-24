# Research: sources/base-system/curl/lib/vtls/schannel_verify.c

Source group: `group-001354-1a8938f6104a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/curl/lib/vtls/schannel.c`
- Purpose: Full Schannel backend implementation for libcurl TLS on Windows (handshake, send/recv encryption, renegotiation, shutdown, cert handling, backend registration).
- Important symbols/config: `Curl_ssl_schannel` vtable, `schannel_connect_step1/2/3`, `schannel_recv`, `schannel_send`, `schannel_shutdown`, `schannel_set_ssl_version_min_max`, `acquire_sspi_handle`; protocol flags like `SP_PROT_TLS1_*_CLIENT`, `SCH_USE_STRONG_CRYPTO`, `HAS_ALPN_SCHANNEL`.
- Dependencies: SSPI/SChannel APIs (`AcquireCredentialsHandle`, `InitializeSecurityContext`, `EncryptMessage`, `DecryptMessage`), WinCrypt cert store APIs, vtls session cache APIs, ALPN helpers and generic vtls helpers.
- Integration role: Backend plugged into generic vtls layer via `struct Curl_ssl`; uses `Curl_ssl_cf_get_*` config accessors, cfilter send/recv chain, and `vtls_scache` for credential object reuse.
- Risks: Many OS-version-dependent branches (TLS 1.3, ALPN, verification behavior), complex nonblocking state transitions, partial blocking during renegotiation (`MAX_RENEG_BLOCK_TIME`), strict `close_notify` handling vs compatibility, and manual buffer/memory lifecycle complexity.
- Study notes: Trace call path `schannel_connect` -> step1/2/3 first, then `schannel_recv` cleanup/error rules, then renegotiation helper; separately study client cert import/store path and cached cert-store logic (`Curl_schannel_get/set_cached_cert_store`).

### FILE: `sources/base-system/curl/lib/vtls/schannel.h`
- Purpose: Public Schannel backend header for vtls layer.
- Important symbols/config: `extern const struct Curl_ssl Curl_ssl_schannel;`, `Curl_verify_host`, `Curl_verify_certificate`.
- Dependencies: Includes SSPI/cfilter/urldata types and `<schannel.h>`.
- Integration role: Bridge between generic vtls selection (`vtls.c`) and Schannel implementation files.
- Risks: Minimal; mostly ABI surface/compile-guard correctness (`USE_SCHANNEL`).
- Study notes: Read with `schannel_verify.c` to see why host/cert verification helpers are exposed.

### FILE: `sources/base-system/curl/lib/vtls/schannel_int.h`
- Purpose: Internal Schannel data structures, compatibility typedefs, and cache-share structs.
- Important symbols/config: `struct schannel_ssl_backend_data`, `struct Curl_schannel_cred`, `struct sbuffer`, `struct schannel_cert_share`, fallback definitions for `SCH_CREDENTIALS` and related TLS parameter structs.
- Dependencies: Windows Crypto/SSPI types, curl SHA256, vtls internals.
- Integration role: Shared internal contract between `schannel.c` and `schannel_verify.c`.
- Risks: Bitfield/state correctness is critical (`recv_*`, `encdata_is_incomplete`, renegotiation state); compatibility typedef drift can break older SDK builds.
- Study notes: Keep this struct map open while reading `schannel_recv` and handshake code.

### FILE: `sources/base-system/curl/lib/vtls/schannel_verify.c`
- Purpose: Manual cert chain and hostname verification path for Schannel (especially CAfile/CA blob workflows).
- Important symbols/config: `Curl_verify_certificate`, `Curl_verify_host`, `add_certs_data_to_store`, `add_certs_file_to_store`, `cert_get_name_string`, Win7/Win8 chain-engine config structs, `MAX_CAFILE_SIZE`.
- Dependencies: WinCrypt chain APIs, `hostcheck` matcher, inet_pton helpers, Schannel context from `schannel.c`.
- Integration role: Called from `schannel_connect_step2` when manual verification is required, and for hostname checks when Schannel does not perform them.
- Risks: PEM parsing is strict and format-sensitive, CA file size capped at 1 MiB, deprecated `CryptQueryObject` usage, and version-specific verification behavior can diverge across Windows releases.
- Study notes: Follow two branches separately: trust chain construction (CA bundle path) and name/IP SAN matching logic.

### FILE: `sources/base-system/curl/lib/vtls/vtls.c`
- Purpose: Generic TLS orchestration layer for all backends (selection, config cloning/matching, cfilter lifecycle, ALPN helpers, pinning, shutdown flow).
- Important symbols/config: global `Curl_ssl`, `Curl_cft_ssl`/`Curl_cft_ssl_proxy`, `Curl_ssl_*` config functions, `Curl_alpn_*`, `Curl_pin_peer_pubkey`, multissl setup via `CURL_SSL_BACKEND`.
- Dependencies: Backend headers (`openssl`, `gnutls`, `schannel`, etc.), cfilter framework, connection and progress timing utilities.
- Integration role: Central dispatch point from libcurl core into chosen TLS backend; Schannel is one selectable backend.
- Risks: Backend switching and config matching correctness are cross-cutting; ALPN/early-data/deferred-handshake states are subtle and affect protocol layering.
- Study notes: Read in order: backend selection, SSL cfilter connect/send/recv paths, then ALPN and pinning helpers.

### FILE: `sources/base-system/curl/lib/vtls/vtls.h`
- Purpose: Public vtls interface and capability definitions used across libcurl internals.
- Important symbols/config: `SSLSUPP_*` feature bits, `ssl_peer` model, TLS version constants, certinfo APIs, cfilter insertion/removal APIs, ALPN info strings.
- Dependencies: Core curl types (`Curl_easy`, `connectdata`, `Curl_cfilter`).
- Integration role: Contract layer that backend implementations (including Schannel) must satisfy.
- Risks: Feature-bit semantics and config APIs must stay aligned with backend behavior.
- Study notes: Use as a capability map before diving into any backend source.

### FILE: `sources/base-system/curl/lib/vtls/vtls_int.h`
- Purpose: Internal vtls contract and state machine definitions.
- Important symbols/config: `struct Curl_ssl` backend vtable, `ssl_connect_data`, ALPN constants/spec structs, connect/early-data enums and `CURL_SSL_IO_NEED_*`.
- Dependencies: cfilter/select/urldata internals.
- Integration role: Defines how `vtls.c` drives backend implementations and tracks TLS connection state.
- Risks: Backend implementations must honor this state machine precisely; mismatched `io_need` semantics can deadlock polling logic.
- Study notes: Keep vtable function semantics in sync with backend implementations during review.

### FILE: `sources/base-system/curl/lib/vtls/vtls_scache.c`
- Purpose: Shared SSL session cache and per-peer TLS object cache (sessions plus backend-specific objects).
- Important symbols/config: `Curl_ssl_scache_*` APIs, peer key builder (`Curl_ssl_peer_key_build`), `Curl_ssl_session_create/destroy`, peer entry struct with auth material and HMAC export metadata.
- Dependencies: share locking, dynbuf/hash/hmac/random helpers, vtls config and peer identity structures.
- Integration role: Used by backends and vtls flow for session reuse; Schannel also uses object caching (`Curl_ssl_scache_add_obj/get_obj`) for credential handles.
- Risks: Cache key composition is complex (paths/blobs/options); local-path-dependent keys reduce portability; eviction policy is simple (oldest/limits); auth-bound matching must remain strict to avoid cross-context reuse.
- Study notes: Focus on peer key construction first, then lookup/add flows (`cf_ssl_find_peer_by_key`, `cf_scache_add_session`), then export/import if enabled.

