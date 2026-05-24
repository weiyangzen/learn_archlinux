# Research: sources/base-system/iwd/src/eap-tls-common.h

Source group: `group-003460-33ba781d2cb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/src/eap-mschapv2.c`
- Purpose: Implements EAP-MSCHAPv2 peer logic (challenge/response, success verification, and MSK derivation) plus MPPE key helpers.
- Important symbols/configuration: `eap_mschapv2_state`, packed MSCHAPv2 packet structs, opcodes (`CHALLENGE/RESPONSE/SUCCESS/FAILURE`), key helpers `mschapv2_get_master_key()` and `mschapv2_get_asymmetric_start_key()`. Settings use `...Identity`, `...Password`, `...Password-Hash`.
- Dependencies: ELL checksum/random APIs, `mschaputil` helpers (`mschap_nt_password_hash`, NT response/authenticator generation), EAP core callbacks (`eap_method_respond/success/error`, key-material setter).
- Integration role: Registered as built-in method `EAP_TYPE_MSCHAPV2`; also exports key-derivation helpers via header for other modules.
- Risks: Uses non-constant-time `memcmp` for authenticator response (comment acknowledges this); weak/legacy crypto dependencies (MD4, MSCHAPv2); packet length/endian handling is sensitive and easy to regress.
- Study notes: Trace flow `handle_request -> handle_challenge -> send_response -> handle_success` and verify how secrets are zeroized on reset/free/error paths.

### `sources/base-system/iwd/src/eap-mschapv2.h`
- Purpose: Public declarations for MSCHAPv2-to-MPPE key derivation functions.
- Important symbols/configuration: `mschapv2_get_asymmetric_start_key()`, `mschapv2_get_master_key()`.
- Dependencies: Consumers include PEAP/TTLS-related code paths that need MSCHAPv2-derived keying material.
- Integration role: Small interface boundary between protocol method implementation and shared key-derivation consumers.
- Risks: Caller must supply correct fixed-size buffers and semantics (`server/send` booleans); misuse yields wrong key direction.
- Study notes: Pair with `eap-mschapv2.c` constants and RFC/draft comments to understand expected output lengths.

### `sources/base-system/iwd/src/eap-peap.c`
- Purpose: Implements PEAP outer method (TLS tunnel + inner phase2 EAP + PEAP extensions TLVs including cryptobinding/result handling).
- Important symbols/configuration: `peap_state` (`phase2`, `key`, `isk`), extension TLV handlers (`RESULT`, `CRYPTOBINDING`), callbacks `phase2_send_response`, `phase2_complete`, and tunnel hooks. Settings prefixes: `...PEAP-Phase2-` and `...PEAP-`.
- Dependencies: `eap-tls-common` for TLS/framing; crypto helpers (`prf_plus_sha1`, `hmac_sha1`); inner EAP engine instance (`eap_new/eap_load_settings`).
- Integration role: Registers as `EAP_TYPE_PEAP`, delegates framing/transport to TLS common, and bridges inner method completion to outer EAP success/MSK export.
- Risks: Cryptobinding MAC checks use `memcmp`; fixed response buffer for extension TLVs is intentionally bounded to currently supported TLVs; resumed-session handling assumes phase2 success unless contradicted.
- Study notes: Follow version-specific behavior (`PEAPv0` headerless phase2 vs `v1` framing), then read `eap_extensions_process_tlvs()` for post-TLS completion logic.

### `sources/base-system/iwd/src/eap-private.h`
- Purpose: Internal EAP framework contracts for method plugins and core-private control APIs.
- Important symbols/configuration: `enum eap_type`, `enum eap_code`, `struct eap_method`, builtin registration macro `EAP_METHOD_BUILTIN`, private helpers (`__eap_check_settings`, `__eap_handle_request`, key material setters, success/error signaling).
- Dependencies: Included by all method implementations and EAP core.
- Integration role: Defines the ABI-like interface between method modules and `eap.c`.
- Risks: Callback contract is strict; inconsistent method implementations can break retransmit/state/reset semantics.
- Study notes: Start here before reading any specific method; it explains exactly what each method must implement.

### `sources/base-system/iwd/src/eap-pwd.c`
- Purpose: Implements EAP-PWD authentication including hunting-and-pecking PWE derivation, ECC commit/confirm, and message fragmentation.
- Important symbols/configuration: `eap_pwd_handle` state machine, `kdf()` (RFC 5931 style), exchange states (`ID/COMMIT/CONFIRM`), fragmentation bits (`L/M`) and buffers.
- Dependencies: ELL ECC/scalar/point APIs, crypto helpers (`hkdf_extract`), EAP core for MTU/fragment ACK mechanics.
- Integration role: Registers `EAP_TYPE_PWD`, performs full password-authenticated key exchange, exports MSK/EMSK/session-id.
- Risks: Only `EAP_PWD_PREP_NONE` supported; many cryptographic comparisons use `memcmp`; fragmentation state must stay synchronized or protocol stalls.
- Study notes: Read in three blocks: state/reset/free, exchange math (`handle_id/commit/confirm`), then fragmentation transport (`handle_request`).

### `sources/base-system/iwd/src/eap-sim.c`
- Purpose: Implements EAP-SIM full-auth flow (Start/Challenge/Notification), key derivation, MAC verification, and SIM-auth-provider integration.
- Important symbols/configuration: `eap_sim_handle` with negotiated version, nonces, derived keys (`mk`, `k_encr`, `k_aut`, `msk`, `emsk`), async GSM callback path (`gsm_callback`).
- Dependencies: `simutil` TLV helpers, `simauth` provider APIs, crypto primitives, EAP core callbacks/events.
- Integration role: Registers `EAP_TYPE_SIM`; depends on an external SIM auth provider to compute SRES/Kc and completes EAP based on protected result-indication rules.
- Risks: Fast re-auth and strict version policy are explicitly TODO; provider disappearance mid-session forces error; sensitive key material lifecycle must remain correct.
- Study notes: Use state machine checkpoints (`UNCONNECTED -> START -> CHALLENGE -> SUCCESS/ERROR`) to reason about valid subtype order and failure branches.

### `sources/base-system/iwd/src/eap-tls-common.c`
- Purpose: Shared transport/state engine for TLS-based EAP methods (TLS/TTLS/PEAP), including TLS session setup, EAP-TLS fragmentation/reassembly, tunnel I/O, and session cache handling.
- Important symbols/configuration: `eap_tls_state`, fragment flags (`S/M/L`), `databuf` helpers, variant dispatch hooks (`tunnel_ready`, `tunnel_handle_request`), settings keys `...CACert`, `...ServerDomainMask`, `...FastReauthentication`, and `embed:` cert loading.
- Dependencies: ELL TLS/cert/key/settings APIs, EAP core private API, method-specific variant ops from PEAP/TTLS/TLS.
- Integration role: Central middleware used by all TLS-family methods; methods provide variant behavior while this file owns packetization and tunnel lifecycle.
- Risks: Fragment assembly logic is complex and stateful; compatibility workarounds (PEAPv0 length-bit behavior) add edge cases; insecure configs without CA cert remain possible by policy.
- Study notes: Read request path `eap_tls_common_handle_request()` with helper calls (`validate_version`, fragment handlers, `l_tls_handle_rx`, phase2 dispatch) to understand full control flow.

### `sources/base-system/iwd/src/eap-tls-common.h`
- Purpose: Public internal header for TLS-common services and variant hook interface.
- Important symbols/configuration: `enum eap_tls_version`, `struct eap_tls_variant_ops`, settings/load functions, tunnel PRF/send/close helpers, cache ops registration.
- Dependencies: Consumed by `eap-tls.c`, `eap-ttls.c`, `eap-peap.c`.
- Integration role: Defines extension points allowing each TLS-based method to plug into shared transport.
- Risks: Variant implementations must honor lifecycle/reset semantics or tunnel state leaks/mis-completions occur.
- Study notes: Keep this open while reading any TLS-family method file.

### `sources/base-system/iwd/src/eap-tls.c`
- Purpose: Implements EAP-TLS and vendor-expanded WFA-TLS wrappers using TLS-common.
- Important symbols/configuration: `eap_tls_tunnel_ready()` derives MSK/EMSK/IV and completes method; `eap_tls_settings_check()` validates cert/key/bundle/passphrase combinations and key-cert match.
- Dependencies: TLS-common loaders/checkers, ELL cert/key APIs (`l_cert_load_container_file`, `l_certchain_verify`, key encrypt/decrypt sanity check).
- Integration role: Registers both `EAP_TYPE_TLS` and expanded WFA variant, mostly delegating transport to TLS-common.
- Risks: Configuration matrix is large (easy user misconfig); key-match check is RSA-specific logic; encrypted container/passphrase error handling is subtle.
- Study notes: Focus on settings validation first; runtime path is intentionally thin due delegation to `eap-tls-common`.

### `sources/base-system/iwd/src/eap-ttls.c`
- Purpose: Implements EAP-TTLS with multiple phase2 options (PAP/CHAP/MSCHAP/MSCHAPv2 or tunneled EAP) over TLS-common transport.
- Important symbols/configuration: AVP builder/parser (`avp_builder_*`, `avp_iter_*`), `phase2_method_ops`, TTLS phase2 settings (`...TTLS-Phase2-Method`, `...TTLS-Phase2-Identity`, `...TTLS-Phase2-Password`).
- Dependencies: TLS-common, `mschaputil`, EAP core for nested EAP mode, utility helpers for endian/alignment.
- Integration role: Registers `EAP_TYPE_TTLS`; on tunnel-ready derives outer keying material and kicks phase2 method-specific exchange.
- Risks: AVP parsing/mandatory-bit handling is strict but easy to mishandle when extending; non-EAP inner methods rely on local checks with limited server feedback context; cryptographic compare operations are plain `memcmp`.
- Study notes: Separate study by inner mode: non-EAP methods build/send one AVP batch, while EAP mode spins a nested EAP state machine.

### `sources/base-system/iwd/src/eap-wsc.c`
- Purpose: Implements EAP-WSC (WPS over EAP) for both enrollee and registrar roles, including M1-M8 protocol logic, DH key agreement, encrypted settings, and WSC fragmentation.
- Important symbols/configuration: `eap_wsc_state`, dual state machine (`STATE_EXPECT_*`), WSC opcodes/flags (`START/MSG/NACK/DONE/FRAG_ACK`), helpers for authenticator/keywrap checks and AES-CBC encrypted settings.
- Dependencies: `wscutil`, crypto primitives (DH, SHA256/HMAC, AES-CBC), EAP core request/response APIs, utility parsers/builders.
- Integration role: Registers expanded-type WSC method and registrar variant; emits events for credential obtained/sent.
- Risks: Many spec-ambiguity branches are noted in comments; protocol complexity is high; optional deterministic debug keys/nonces can be dangerous outside test use; many silent-drop paths complicate diagnostics.
- Study notes: Best read by role: enrollee path (`START -> M2 -> ... -> DONE`) and registrar path (`Identity validate -> START -> M1 -> ... -> DONE`), then fragmentation/retransmit handlers.

### `sources/base-system/iwd/src/eap-wsc.h`
- Purpose: Declares WSC-specific EAP event IDs.
- Important symbols/configuration: `EAP_WSC_EVENT_CREDENTIAL_OBTAINED`, `EAP_WSC_EVENT_CREDENTIAL_SENT`.
- Dependencies: Used by WSC method and upper layers listening to EAP events.
- Integration role: Lightweight contract for event-driven integration of WSC credential flow.
- Risks: Event IDs are magic constants; consumers must keep mapping in sync.
- Study notes: Cross-reference with `eap_method_event()` calls in `eap-wsc.c`.

### `sources/base-system/iwd/src/eap.c`
- Purpose: Core EAP state machine runtime: method registration, packet dispatch, identity exchange, success/failure completion, settings/secret handling, and module lifecycle.
- Important symbols/configuration: `struct eap_state`, method registry queue, `eap_rx_packet()`, `__eap_check_settings()/eap_load_settings()`, secret collection APIs, global `EAP.MTU`.
- Dependencies: All method modules via `eap-private.h` contracts; ELL queue/settings/timeouts; module loader section `__eap`.
- Integration role: Central orchestrator for both supplicant and authenticator modes; every method ultimately routes through this file.
- Risks: High-impact control-point; one notable concern is `eap_method_success()` authenticator path currently sends `EAP_CODE_FAILURE` on the wire before completing success, which looks inconsistent and should be reviewed.
- Study notes: Trace packet lifecycle (`eap_rx_packet` -> request/response handlers -> method callbacks) and mode split (`authenticator` vs peer) before analyzing method-specific behavior.

### `sources/base-system/iwd/src/eap.h`
- Purpose: Public EAP API for creating/running an EAP instance and exchanging callbacks, settings, secrets, and packets.
- Important symbols/configuration: `enum eap_result`, secret types/cache policies, callback typedefs (`tx_packet`, `set_key_material`, `complete`, `event`), lifecycle/control functions (`eap_new`, `eap_load_settings`, `eap_rx_packet`, etc.).
- Dependencies: Used by higher layers integrating EAP into network auth flows.
- Integration role: Stable-facing interface over the internal engine in `eap.c`.
- Risks: Callers must provide correct callback behavior and lifetime management; key material callback presence changes allowed method set.
- Study notes: Read with `eap-private.h` to distinguish external API from internal method-plugin API.

