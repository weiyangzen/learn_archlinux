# Research: sources/security/gnutls/lib/ext/compress_certificate.h

Source group: `group-026654-6878ccb9b0c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/ext/Makefile.am`
- **Purpose:** Build manifest for the internal `libgnutls_ext.la` extension module set.
- **Important symbols/config:** `noinst_LTLIBRARIES`, `libgnutls_ext_la_SOURCES`, conditional `ENABLE_ALPN` / `ENABLE_DTLS_SRTP` source inclusion, `AM_CPPFLAGS` include paths.
- **Dependencies/integration:** Pulls shared build rules from `lib/common.mk`; extension `.c/.h` files here are compiled into the core GnuTLS library, not installed standalone.
- **Risks/study notes:** Feature-gated sources can silently disappear at compile time; verify configure flags when analyzing runtime behavior.

### `sources/security/gnutls/lib/ext/alpn.c`
- **Purpose:** Implements ALPN extension negotiation (TLS ext id 16) and public ALPN session APIs.
- **Important symbols/config:** `ext_mod_alpn`, `_gnutls_alpn_recv_params`, `_gnutls_alpn_send_params`, `gnutls_alpn_set_protocols`, `gnutls_alpn_get_selected_protocol`, `GNUTLS_ALPN_MAND`, `GNUTLS_ALPN_SERVER_PRECEDENCE`.
- **Dependencies/integration:** Uses hello-ext private storage (`_gnutls_hello_ext_get/set_priv`) and session flags/role to coordinate ClientHello/ServerHello/EE behavior.
- **Risks/study notes:** `gnutls_alpn_set_protocols()` appends into `priv` without resetting `size`; repeated calls can accumulate stale entries and should be audited by callers.

### `sources/security/gnutls/lib/ext/alpn.h`
- **Purpose:** ALPN private state definition and module export.
- **Important symbols/config:** `MAX_ALPN_PROTOCOLS=8`, `MAX_ALPN_PROTOCOL_NAME=32`, `alpn_ext_st`, `ext_mod_alpn`.
- **Dependencies/integration:** Included by ALPN implementation and extension registration paths.
- **Risks/study notes:** Fixed-size arrays enforce hard caps; caller-facing API validation must stay aligned with these limits.

### `sources/security/gnutls/lib/ext/cert_types.h`
- **Purpose:** Shared inline helpers for RFC7250 certificate type negotiation (`client_cert_type`/`server_cert_type`).
- **Important symbols/config:** `IANA2cert_type()`, `cert_type2IANA()`, `is_cert_type_enabled()`, `are_alternative_cert_types_allowed()`, `GNUTLS_ENABLE_RAWPK`.
- **Dependencies/integration:** Relies on `session->internals.flags` and `gnutls_certificate_type_t`; reused by both cert-type extension C files.
- **Risks/study notes:** Only X.509 and Raw Public Key are mapped; unknown/new IANA values fall to unsupported behavior by design.

### `sources/security/gnutls/lib/ext/client_cert_type.c`
- **Purpose:** Implements RFC7250 `client_certificate_type` extension (TLS ext id 19).
- **Important symbols/config:** `ext_mod_client_cert_type`, role-specific recv/send flows, storage of offered types via `_gnutls_hello_ext_set_datum`, final selection via `_gnutls_session_client_cert_type_set`.
- **Dependencies/integration:** Tied to certificate credentials, priority lists (`priorities->client_ctype`), TLS version semantics (TLS1.2 certificate_request vs TLS1.3 post-handshake auth case).
- **Risks/study notes:** Negotiation correctness depends on priority config and credential availability; unsupported intersection causes hard handshake failure (`GNUTLS_E_UNSUPPORTED_CERTIFICATE_TYPE`).

### `sources/security/gnutls/lib/ext/client_cert_type.h`
- **Purpose:** Declares `client_certificate_type` extension module export.
- **Important symbols/config:** `ext_mod_client_cert_type`.
- **Dependencies/integration:** Included where extension table is assembled.
- **Risks/study notes:** Minimal header; logic lives entirely in `.c`.

### `sources/security/gnutls/lib/ext/compress_certificate.c`
- **Purpose:** Implements RFC8879 certificate compression capability advertisement/selection (TLS ext id 27).
- **Important symbols/config:** numeric mappings (`1=zlib,2=brotli,3=zstd`), `gnutls_compress_certificate_set_methods`, `gnutls_compress_certificate_get_selected_method`, `_gnutls_compress_certificate_{send,recv}_params`.
- **Dependencies/integration:** Uses hello-ext private state plus compression backend probing (`_gnutls_compression_init_method`); selected method stored in `session->internals.compress_certificate_method`.
- **Risks/study notes:** Only known algorithm IDs are retained from peer input; unknown IDs are ignored, so interop may degrade silently to no compression.

### `sources/security/gnutls/lib/ext/compress_certificate.h`
- **Purpose:** Types/constants/prototypes for certificate compression extension internals.
- **Important symbols/config:** `MIN_COMPRESS_CERTIFICATE_METHODS=1`, `MAX_COMPRESS_CERTIFICATE_METHODS=127`, `compress_certificate_ext_st`, module/API declarations.
- **Dependencies/integration:** Consumed by extension code and handshake paths using helper checks (`_is_set`, `_is_method_enabled`).
- **Risks/study notes:** Upper bound ties directly to 8-bit length encoding in extension payload.

### `sources/security/gnutls/lib/ext/cookie.c`
- **Purpose:** Implements TLS1.3 cookie extension (ext id 44), mainly for HelloRetryRequest flow.
- **Important symbols/config:** `ext_mod_cookie`, `cookie_recv_params`, `cookie_send_params`, `GNUTLS_EXT_FLAG_HRR`.
- **Dependencies/integration:** Stores cookie in hello-ext datum on client when parsing HRR; resend uses stored datum in subsequent ClientHello.
- **Risks/study notes:** Strictly HRR-context-sensitive; unexpected contexts return illegal extension/length errors.

### `sources/security/gnutls/lib/ext/cookie.h`
- **Purpose:** Cookie extension module declaration.
- **Important symbols/config:** `ext_mod_cookie`.
- **Dependencies/integration:** Referenced by extension registry.
- **Risks/study notes:** No state here; behavior only in `.c`.

### `sources/security/gnutls/lib/ext/dumbfw.c`
- **Purpose:** Implements ClientHello padding workaround for middleboxes that reject lengths 256–511 (padding ext id 21).
- **Important symbols/config:** `ext_mod_dumbfw`, `_gnutls_dumbfw_send_params`, `session->internals.dumbfw`.
- **Dependencies/integration:** Client-only, TLS-only (not DTLS); appends zero padding to push ClientHello to length 512.
- **Risks/study notes:** Relies on current buffer length heuristic; any framing/accounting changes around `mbuffer_st` can affect trigger accuracy.

### `sources/security/gnutls/lib/ext/dumbfw.h`
- **Purpose:** Declaration for dumb firewall padding extension module.
- **Important symbols/config:** `ext_mod_dumbfw`.
- **Dependencies/integration:** Used by extension module table.
- **Risks/study notes:** None beyond module wiring.

### `sources/security/gnutls/lib/ext/early_data.c`
- **Purpose:** Implements TLS1.3 early_data extension signaling (ext id 42) and max early-data APIs.
- **Important symbols/config:** `ext_mod_early_data`, handshake flags `HSK_EARLY_DATA_IN_FLIGHT` / `HSK_EARLY_DATA_ACCEPTED`, `gnutls_record_{get,set}_max_early_data_size`.
- **Dependencies/integration:** Coupled with TLS1.3 resumption/PSK processing; actual acceptance decision deferred to PSK extension logic.
- **Risks/study notes:** Extension parsing is intentionally minimal; state correctness depends on other extension order/flags.

### `sources/security/gnutls/lib/ext/early_data.h`
- **Purpose:** Declaration for early_data extension module.
- **Important symbols/config:** `ext_mod_early_data`.
- **Dependencies/integration:** Extension registration use.
- **Risks/study notes:** No additional logic.

### `sources/security/gnutls/lib/ext/ec_point_formats.c`
- **Purpose:** Implements legacy EC point formats extension (ext id 11) with uncompressed-only policy.
- **Important symbols/config:** `ext_mod_supported_ec_point_formats`, recv validation for uncompressed format `0`, send payload `{0x01,0x00}`.
- **Dependencies/integration:** Negotiation tied to ECC usage and configured groups.
- **Risks/study notes:** Legacy TLS1.2 interop feature; TLS1.3 does not use this extension semantically.

### `sources/security/gnutls/lib/ext/ec_point_formats.h`
- **Purpose:** Declaration for supported EC point formats extension module.
- **Important symbols/config:** `ext_mod_supported_ec_point_formats`.
- **Dependencies/integration:** Used by extension module registration.
- **Risks/study notes:** None.

### `sources/security/gnutls/lib/ext/etm.c`
- **Purpose:** Implements RFC7366 Encrypt-then-MAC negotiation (ext id 22).
- **Important symbols/config:** `ext_mod_etm`, `_gnutls_ext_etm_{recv,send}_params`, `session->security_parameters.etm`, `session->internals.no_etm`.
- **Dependencies/integration:** Applies only to CBC-like non-AEAD/non-stream ciphers; uses extension private marker to remember peer support before final suite decision.
- **Risks/study notes:** Correctness is cipher-type dependent; verify behavior with mixed cipher priorities and disabled ETM mode.

### `sources/security/gnutls/lib/ext/etm.h`
- **Purpose:** ETM extension declaration.
- **Important symbols/config:** `ext_mod_etm`.
- **Dependencies/integration:** Referenced in extension registry.
- **Risks/study notes:** No runtime logic here.

### `sources/security/gnutls/lib/ext/ext_master_secret.c`
- **Purpose:** Implements RFC7627 Extended Master Secret (ext id 23).
- **Important symbols/config:** `ext_mod_ext_master_secret`, `_gnutls_ext_master_secret_{recv,send}_params`, `gnutls_session_ext_master_secret_status`.
- **Dependencies/integration:** Controlled by global/session flags (`GNUTLS_NO_DEFAULT_EXTENSIONS`, priorities `no_extensions`, `no_ext_master_secret`) and protocol version (SSL3 special cases).
- **Risks/study notes:** Compatibility path for SSL3 is compile-time gated (`ENABLE_SSL3`); security posture depends on policy flags.

### `sources/security/gnutls/lib/ext/ext_master_secret.h`
- **Purpose:** EMS extension declaration.
- **Important symbols/config:** `ext_mod_ext_master_secret`.
- **Dependencies/integration:** Extension registration.
- **Risks/study notes:** None.

### `sources/security/gnutls/lib/ext/heartbeat.c`
- **Purpose:** Implements TLS heartbeat extension and record-level ping/pong engine.
- **Important symbols/config:** `ext_mod_heartbeat`, public APIs (`gnutls_heartbeat_enable/ping/pong/...`), `_gnutls_heartbeat_handle`, state machine `SHB_SEND1/SEND2/RECV`.
- **Dependencies/integration:** Integrates with record I/O, DTLS retransmission timers, handshake extension policy bits; compile-time disabled by `#ifdef ENABLE_HEARTBEAT`.
- **Risks/study notes:** Security-sensitive parser/echo path; length checks are explicit, but this area historically warrants extra fuzzing/regression scrutiny.

### `sources/security/gnutls/lib/ext/heartbeat.h`
- **Purpose:** Heartbeat constants and API declarations.
- **Important symbols/config:** message types, `MAX_HEARTBEAT_LENGTH`, policy bit macros, `ext_mod_heartbeat`.
- **Dependencies/integration:** Used by heartbeat implementation and callers.
- **Risks/study notes:** `MAX_HEARTBEAT_LENGTH` tracks record size macro; changing record limits affects heartbeat payload caps.

### `sources/security/gnutls/lib/ext/key_share.c`
- **Purpose:** Implements TLS1.3 key_share extension (ext id 51), including classic DH/ECDH/X25519/X448 and KEM/hybrid groups.
- **Important symbols/config:** `ext_mod_key_share`, `{client,server}_{gen,use}_key_share*`, group expansion (`_gnutls_group_expand`), overlap filtering (`pk_types_overlap`), handshake flags (`HSK_KEY_SHARE_*`, HRR handling).
- **Dependencies/integration:** Central to TLS1.3 key schedule; tightly coupled with supported_groups selection, PSK mode interactions (`PSK-only` skips DH share), audit logging, pk backends.
- **Risks/study notes:** Very high-complexity parsing/serialization path with variable-length and multi-group hybrid logic; prime area for interoperability and bounds-check testing.

### `sources/security/gnutls/lib/ext/key_share.h`
- **Purpose:** Key share extension declaration.
- **Important symbols/config:** `ext_mod_key_share`.
- **Dependencies/integration:** Loaded into hello extension registry.
- **Risks/study notes:** No additional logic.

### `sources/security/gnutls/lib/ext/max_record.c`
- **Purpose:** Implements legacy max fragment length extension (ext id 1) and record size setter/getter APIs.
- **Important symbols/config:** `ext_mod_max_record_size`, size mapping helpers (`512/1024/2048/4096`), `gnutls_record_set_max_size`, `gnutls_record_set_max_recv_size`.
- **Dependencies/integration:** Coexists with newer `record_size_limit`; suppressed when RSL already negotiated/sent via handshake flags.
- **Risks/study notes:** Dual-extension interaction is subtle; behavior differs when send/recv user limits differ.

### `sources/security/gnutls/lib/ext/max_record.h`
- **Purpose:** Max record size extension declaration.
- **Important symbols/config:** `ext_mod_max_record_size`.
- **Dependencies/integration:** Extension registration linkage.
- **Risks/study notes:** None.

### `sources/security/gnutls/lib/ext/post_handshake.c`
- **Purpose:** Implements TLS1.3 post-handshake auth extension signaling (ext id 49).
- **Important symbols/config:** `ext_mod_post_handshake`, `_gnutls_post_handshake_{send,recv}_params`, `session->security_parameters.post_handshake_auth`.
- **Dependencies/integration:** Client advertises based on `GNUTLS_POST_HANDSHAKE_AUTH` flag and certificate creds; server records peer support.
- **Risks/study notes:** Pure capability signaling; real post-handshake auth flow lives elsewhere.

### `sources/security/gnutls/lib/ext/post_handshake.h`
- **Purpose:** Post-handshake auth extension declaration.
- **Important symbols/config:** `ext_mod_post_handshake`.
- **Dependencies/integration:** Used by extension table.
- **Risks/study notes:** None.

### `sources/security/gnutls/lib/ext/pre_shared_key.c`
- **Purpose:** Implements TLS1.3 `pre_shared_key` extension (ext id 41): ticket resumption PSKs, external/imported PSKs, binder creation/verification, and early secret derivation.
- **Important symbols/config:** `_gnutls_psk_{send,recv}_params`, binder helpers (`compute_binder_key`, `compute_psk_binder`), imported PSK RFC9258 helpers (`gnutls_psk_format_imported_identity`, `derive_ipsk`), `_gnutls_generate_early_secrets_for_psk`.
- **Dependencies/integration:** Deeply tied to TLS1.3 transcript hash, Finished MAC, session tickets, anti-replay, psk_ke_modes/key_share ordering, and auth-info exposure.
- **Risks/study notes:** One of the most fragile extension paths (stateful, multi-identity, transcript-sensitive); audit around binder length/offset handling and fallback binder-algorithm compatibility logic.

### `sources/security/gnutls/lib/ext/pre_shared_key.h`
- **Purpose:** PSK extension constants and exported helper declaration.
- **Important symbols/config:** `PRE_SHARED_KEY_TLS_ID=41`, `ext_mod_pre_shared_key`, `_gnutls_generate_early_secrets_for_psk`.
- **Dependencies/integration:** Included by PSK and related TLS1.3 handshake code.
- **Risks/study notes:** Header is small; complexity is in `.c`.

### `sources/security/gnutls/lib/ext/psk_ke_modes.c`
- **Purpose:** Implements TLS1.3 `psk_key_exchange_modes` extension (ext id 45) negotiation.
- **Important symbols/config:** mode IDs `PSK_KE=0`, `PSK_DHE_KE=1`, `ext_mod_psk_ke_modes`, handshake flags `HSK_PSK_KE_MODE_*`.
- **Dependencies/integration:** Client advertises enabled/priority-derived modes; server picks according to server/client precedence and local KX priorities.
- **Risks/study notes:** If no compatible mode is found, code marks `HSK_PSK_KE_MODE_INVALID`; downstream PSK extension behavior depends on this flag state.

### `sources/security/gnutls/lib/ext/psk_ke_modes.h`
- **Purpose:** PSK KE modes extension declaration.
- **Important symbols/config:** `ext_mod_psk_ke_modes`.
- **Dependencies/integration:** Extension registry inclusion.
- **Risks/study notes:** None.

### `sources/security/gnutls/lib/ext/record_size_limit.c`
- **Purpose:** Implements RFC8449 record_size_limit extension (ext id 28).
- **Important symbols/config:** `ext_mod_record_size_limit`, recv/send handlers, handshake flags `HSK_RECORD_SIZE_LIMIT_{SENT,RECEIVED,NEGOTIATED}`.
- **Dependencies/integration:** Negotiates max plaintext receive/send limits; adjusts for TLS1.3 inner content-type byte (`vers->tls13_sem`).
- **Risks/study notes:** Server intentionally ignores too-small client requests by omitting response extension; client treats too-small server values as protocol error.

### `sources/security/gnutls/lib/ext/record_size_limit.h`
- **Purpose:** Record size limit extension declaration.
- **Important symbols/config:** `ext_mod_record_size_limit`.
- **Dependencies/integration:** Referenced by extension module list.
- **Risks/study notes:** None.

### `sources/security/gnutls/lib/ext/safe_renegotiation.c`
- **Purpose:** Implements RFC5746 safe renegotiation extension/SCSV handling and verify-data checks.
- **Important symbols/config:** `ext_mod_sr`, `sr_ext_st` state usage, `_gnutls_ext_sr_{recv_cs,send_cs,finished,verify}`, `gnutls_safe_renegotiation_status`.
- **Dependencies/integration:** Hooks into handshake finished processing and extension storage; policy governed by `priorities->sr` levels (`disabled/partial/safe` behavior).
- **Risks/study notes:** Security-critical renegotiation gatekeeping; failure paths intentionally strict to block unsafe renegotiation patterns.

### `sources/security/gnutls/lib/ext/safe_renegotiation.h`
- **Purpose:** Safe renegotiation state struct and API declarations.
- **Important symbols/config:** `sr_ext_st` verify-data buffers/flags, exported helper prototypes, `ext_mod_sr`.
- **Dependencies/integration:** Shared between renegotiation extension and handshake code.
- **Risks/study notes:** Buffer sizes depend on `MAX_VERIFY_DATA_SIZE`; extension data bounds are checked in `.c`.

### `sources/security/gnutls/lib/ext/server_cert_type.c`
- **Purpose:** Implements RFC7250 `server_certificate_type` extension (ext id 20).
- **Important symbols/config:** `ext_mod_server_cert_type`, role-specific parse/send, choice persistence through `_gnutls_session_server_cert_type_set`.
- **Dependencies/integration:** Mirrors client_cert_type logic but for server certificate format choice; uses cert priorities (`priorities->server_ctype`) and support checks.
- **Risks/study notes:** Negotiation can hard-fail on no overlap; behavior depends on alternative cert-type enable flags and credential/policy setup.

### `sources/security/gnutls/lib/ext/server_cert_type.h`
- **Purpose:** Server certificate type extension declaration.
- **Important symbols/config:** `ext_mod_server_cert_type`.
- **Dependencies/integration:** Extension table linkage.
- **Risks/study notes:** No runtime logic.

### `sources/security/gnutls/lib/ext/server_name.c`
- **Purpose:** Implements SNI extension (ext id 0), including set/get APIs and resumption-name match helper.
- **Important symbols/config:** `ext_mod_server_name`, `_gnutls_server_name_{send,recv}_params`, `gnutls_server_name_set/get`, `_gnutls_server_name_matches_resumed`.
- **Dependencies/integration:** Uses IDNA mapping (`gnutls_idna_map`) on client set, DNS-name validation on server receive, and hello-ext datum storage.
- **Risks/study notes:** Server currently stores first acceptable DNS name and returns immediately; multi-name lists are parsed but effectively first-match semantics.

### `sources/security/gnutls/lib/ext/server_name.h`
- **Purpose:** SNI extension declarations.
- **Important symbols/config:** `ext_mod_server_name`, `_gnutls_server_name_matches_resumed`.
- **Dependencies/integration:** Used by handshake/resumption checks.
- **Risks/study notes:** None.

### `sources/security/gnutls/lib/ext/session_ticket.c`
- **Purpose:** Implements TLS1.2 session ticket extension (ext id 35), ticket encryption/decryption, and NewSessionTicket message handling.
- **Important symbols/config:** `ext_mod_session_ticket`, `_gnutls_{encrypt,decrypt}_session_ticket`, `_gnutls_{send,recv}_new_session_ticket`, key APIs (`gnutls_session_ticket_key_generate`, enable client/server).
- **Dependencies/integration:** Integrates with session pack/unpack, STEK/key rotation hooks, DTLS retransmit logic, and extension-state pack/unpack for resumption.
- **Risks/study notes:** Cryptographic correctness depends on STEK management and MAC/cipher constants; TLS1.3 tickets are intentionally out-of-scope (handled in PSK path).

### `sources/security/gnutls/lib/ext/session_ticket.h`
- **Purpose:** Session ticket extension/API declarations.
- **Important symbols/config:** `ext_mod_session_ticket`, ticket send/recv and encrypt/decrypt function prototypes.
- **Dependencies/integration:** Shared by handshake and ticket management code.
- **Risks/study notes:** Header indicates TLS1.2-oriented ticket flow entry points.

### `sources/security/gnutls/lib/ext/signature.c`
- **Purpose:** Implements signature_algorithms extension (ext id 13), peer list parsing, algorithm selection, and query APIs.
- **Important symbols/config:** `ext_mod_sig`, `_gnutls_sign_algorithm_{write_params,parse_data}`, `_gnutls_session_get_sign_algo`, `_gnutls_session_sign_algo_enabled`, pack/unpack of `sig_ext_st`.
- **Dependencies/integration:** Tied to version semantics, cert/pubkey compatibility checks, priority lists, and TLS1.2+/TLS1.3 signing constraints.
- **Risks/study notes:** Contains compatibility workaround for broken SChannel GOST sigalgs (`GOST_SIG_FIXUP_SCHANNEL`); selection behavior is policy-sensitive and critical for interop/security.

### `sources/security/gnutls/lib/ext/signature.h`
- **Purpose:** Signature extension declarations and small inline setters.
- **Important symbols/config:** `ext_mod_sig`, selection/parse/write helper prototypes, `gnutls_sign_algorithm_set_{server,client}`.
- **Dependencies/integration:** Used by handshake certificate/signature selection logic.
- **Risks/study notes:** Inline setters directly mutate `session->security_parameters`, so caller ordering in handshake matters.

