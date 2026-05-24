# Research: sources/base-system/iwd/src/frame-xchg.c

Source group: `group-003461-c87487bb2fa0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/src/eapol.c`
- **Purpose:** Full EAPOL state machine for supplicant and authenticator paths, including 4-way PTK handshake, 2-way GTK handshake, MIC/key-data crypto, replay handling, and 802.1X/EAP bridging.
- **Important symbols/config:** `struct eapol_sm`, `eapol_get_mic_length()`, `eapol_calculate_mic()`, `eapol_decrypt_key_data()`, `eapol_verify_*` frame validators, `eapol_4way_handshake_time` (`EAPoL.MaxHandshakeTime`), `rekey_offload`, `install_pmk`, frame watchlist.
- **Dependencies:** `crypto.*` (HMAC/CMAC/AES-wrap/SIV), `eap.*`, `handshake.*`, `ie.*`, `erp.*`, `watchlist.*`, `band.*`, ELL queues/timeouts/checksums.
- **Integration role:** Central security transition layer between raw EAPOL frames and `handshake_state` key install APIs; dispatches handshake events upward and consumes tx/rx hooks from lower layers.
- **Risks:** Complex branch matrix by AKM/cipher/version; replay/MIC logic is security-critical; many interoperability exceptions (WPA, FT, FILS, OWE, OSEN, P2P IP KDE) increase regression surface.
- **Study notes:** Trace by message path (`eapol_key_handle` → `eapol_handle_ptk_1_of_4` / `_3_of_4` / `eapol_handle_gtk_1_of_2`), then map to key install calls and replay counter updates.

## `sources/base-system/iwd/src/eapol.h`
- **Purpose:** Public EAPOL API surface and callback contracts.
- **Important symbols/config:** tx/rekey/install callbacks, `eapol_sm` lifecycle (`new/register/start/free`), preauth APIs, MIC/decrypt helpers, verify/create helpers for specific handshake frames.
- **Dependencies:** `eapolutil.h` frame types/macros, forward declarations for `handshake_state`.
- **Integration role:** Contract consumed by station/AP/control-plane modules to drive EAPOL without exposing internal state-machine internals.
- **Risks:** API misuse potential (wrong `mic_len`, wrong protocol version, callback ordering).
- **Study notes:** Cross-check function declarations vs implementation; `eapol_sm_set_protocol_version` is declared here but not present in provided `eapol.c` snippet.

## `sources/base-system/iwd/src/eapolutil.c`
- **Purpose:** Low-level EAPOL-Key frame validation and AKM→descriptor-version mapping.
- **Important symbols/config:** `eapol_key_validate()`, `eapol_key_descriptor_version_from_akm()`.
- **Dependencies:** `eapolutil.h`, `ie.h`, ELL helpers.
- **Integration role:** Shared guardrails used before deeper handshake logic; prevents malformed frame parsing and selects compatible crypto descriptor behavior.
- **Risks:** Any mapping or validation mistake causes handshake failure or weaker algorithm use.
- **Study notes:** Keep this file aligned with evolving AKM suites and Table 12-7/12-8 semantics.

## `sources/base-system/iwd/src/eapolutil.h`
- **Purpose:** EAPOL wire-format definitions/macros and utility prototypes.
- **Important symbols/config:** `enum eapol_protocol_version`, descriptor/version enums, packed `struct eapol_header` / `struct eapol_key`, macros `EAPOL_KEY_MIC`, `EAPOL_KEY_DATA_LEN`, `EAPOL_FRAME_LEN`.
- **Dependencies:** Linux endianness types and ELL byte helpers used by macros.
- **Integration role:** Canonical layout contract for EAPOL parsers/builders across the codebase.
- **Risks:** Bitfield portability/endian assumptions are fragile; any layout drift breaks on-wire compatibility.
- **Study notes:** Verify bitfield semantics on both little/big-endian builds; this header is security-critical ABI glue.

## `sources/base-system/iwd/src/erp.c`
- **Purpose:** EAP Re-authentication Protocol (ERP) engine and cache for EMSK/session material reuse.
- **Important symbols/config:** `struct erp_cache_entry`, `ERP_DEFAULT_KEY_LIFETIME_US`, `erp_cache_add/get/put/remove`, `erp_start()`, `erp_rx_packet()`, derivations for EMSK-name/rRK/rIK/rMSK.
- **Dependencies:** `crypto.h` PRF/HMAC, `eap-private.h`, `util.h`, ELL queue/time utilities.
- **Integration role:** Supplies fast reauth keying inputs to FILS and other EAP-based flows via cached credentials.
- **Risks:** Lifetime/refcount invalidation paths are subtle; cache admission check `if (!unlikely(id || session_id || emsk))` looks suspicious (permits partial-null inputs).
- **Study notes:** Follow cache state transitions (`ref`, `invalid`, expiration) and verify all key derivation labels/lengths match RFC 5295/6696.

## `sources/base-system/iwd/src/erp.h`
- **Purpose:** ERP public API and cache API declarations.
- **Important symbols/config:** `erp_new/free/start/rx_packet`, `erp_get_rmsk`, cache entry handle accessors.
- **Dependencies:** Basic type definitions only.
- **Integration role:** Minimal interface used primarily by FILS/auth protocol code.
- **Risks:** Caller must respect cache ownership (`get`/`put`) and validate lengths returned from ERP.
- **Study notes:** Treat `erp_cache_entry` as opaque; all lifecycle should stay through API.

## `sources/base-system/iwd/src/fils.c`
- **Purpose:** FILS authentication state machine integrating ERP, key derivation, and association key confirmation/install.
- **Important symbols/config:** `struct fils_sm`, `fils_erp_tx_func()`, `fils_derive_key_data()`, `fils_rx_authenticate()`, `fils_rx_associate()`, PMK/PMKID/ICK/KEK/TK/FILS-FT derivation flow.
- **Dependencies:** `erp.*`, `handshake.*`, `auth-proto.h`, `ie.h`, `crypto.h`, `band.h`.
- **Integration role:** Implements fast initial link setup path; feeds derived keys and confirmations into `handshake_state`.
- **Risks:** Tight coupling between AKM variant (SHA256/384, FT/FILS) and key lengths; malformed IE handling must stay strict to avoid key-confirmation bypass.
- **Study notes:** Read alongside IEEE 802.11ai 12.12 sections; key material packing in `kek_and_tk` is easy to mis-handle.

## `sources/base-system/iwd/src/fils.h`
- **Purpose:** FILS constructor and tx callback signatures.
- **Important symbols/config:** `fils_tx_authenticate_func_t`, `fils_tx_associate_func_t`, `fils_get_oci_func_t`, `fils_sm_new()`.
- **Dependencies:** `iovec`, `handshake_state`, `auth_proto`.
- **Integration role:** Adapter boundary between FILS logic and transport/association drivers.
- **Risks:** Callback contract errors can break nonce/key-confirmation choreography.
- **Study notes:** Verify all callback implementations preserve buffer lifetime expectations.

## `sources/base-system/iwd/src/frame-xchg.c`
- **Purpose:** Generic off-channel/on-channel management frame exchange framework with retry/ACK/listen-response behavior and frame watch infrastructure.
- **Important symbols/config:** `frame_watch_add/remove`, watch groups (`group_id`, per-wdev semantics), `frame_xchg_start/startv`, `frame_xchg_tx_retry`, early status/frame handling for driver reordering, nl80211 integration.
- **Dependencies:** `nl80211`, `wiphy` radio work queue, `watchlist`, `netdev`, `mpdu`, ELL genl/io/timeout/queue.
- **Integration role:** Shared transport utility for protocols like FT, P2P, DPP needing transactional management frame exchanges.
- **Risks:** High concurrency complexity (multiple sockets, callback reentrancy, stale watches, early ACK/frame races); subtle cleanup ordering bugs can leak/duplicate watches.
- **Study notes:** Understand lifecycle: register watch → enqueue radio work → tx status/cookie matching → response callbacks → cleanup in `frame_xchg_reset/destroy`.

## `sources/base-system/iwd/src/frame-xchg.h`
- **Purpose:** Public interface for frame watching and exchange transactions.
- **Important symbols/config:** callback typedefs, `struct frame_xchg_prefix`, `enum frame_xchg_group`, start/cancel APIs.
- **Dependencies:** MMPDU type forward declaration, varargs-based response matcher registration.
- **Integration role:** Small API surface for higher-level protocol modules to reuse exchange logic.
- **Risks:** Varargs misuse in `frame_xchg_start` can silently mis-register response handlers.
- **Study notes:** Prefer `frame_xchg_startv` in wrappers where argument safety is easier to enforce.

## `sources/base-system/iwd/src/ft.c`
- **Purpose:** Fast BSS Transition (802.11r) authentication/action processing and handshake setup across over-DS and over-air modes.
- **Important symbols/config:** `struct ft_info`, `ft_calculate_fte_mic()`, `ft_build_authenticate_ies()`, `ft_prepare_handshake()`, `ft_handshake_setup()`, `FT_ONCHANNEL_TIME`.
- **Dependencies:** `handshake.*`, `ie.*`, `crypto.*`, `offchannel`, `wiphy`, `scan`, `netdev`.
- **Integration role:** Bridges pre-association FT exchanges to final `handshake_state` PTK/GTK/IGTK install flow.
- **Risks:** Parsing/validation is strict and security-sensitive; likely bug in `mde_equal()` (`memcmp(mde1, mde1, ...)`) suggests an always-true compare.
- **Study notes:** Follow three stages: authenticate/action response capture → parse/verify IEs/FTE MIC → `ft_prepare_handshake` key derivation and IE reconstruction.

## `sources/base-system/iwd/src/ft.h`
- **Purpose:** FT public API for tx/rx hooks and trigger functions.
- **Important symbols/config:** tx callback types, rx entry points (`__ft_rx_*`), workflow functions (`ft_action`, `ft_authenticate*`, `ft_handshake_setup`, `ft_clear_authentications`).
- **Dependencies:** `scan_bss`, `iovec`.
- **Integration role:** Exposes FT engine to station/netdev orchestration logic.
- **Risks:** Ordering dependencies (must receive matching auth/action before `ft_handshake_setup`) can fail with stale state.
- **Study notes:** Treat `__ft_rx_*` as asynchronous event sinks tied to per-ifindex `ft_info` queue state.

## `sources/base-system/iwd/src/genbuiltin`
- **Purpose:** Build helper script generating C declarations/table for builtin plugin descriptors.
- **Important symbols/config:** emits `extern struct l_plugin_desc __iwd_builtin_<name>;` and `__iwd_builtin[]` array.
- **Dependencies:** POSIX shell only.
- **Integration role:** Source-generation utility in build pipeline for static module registration.
- **Risks:** No argument sanitization; assumes valid C identifier module names.
- **Study notes:** Deterministic text generator; easiest to inspect by running with sample module names.

## `sources/base-system/iwd/src/handshake.c`
- **Purpose:** Core handshake/key state container and cryptographic derivation/install helpers shared by EAPOL, FT, FILS, SAE, PMKSA flows.
- **Important symbols/config:** `struct handshake_state` mutators, `handshake_state_derive_ptk()`, key size logic (`handshake_get_key_sizes`), key getters/installers, PMKID matching, KDE find/build utilities, OCI verification, PMKSA cache interop.
- **Dependencies:** `crypto.*`, `ie.*`, `erp.*`, `pmksa.*`, `band.*`, ELL.
- **Integration role:** Canonical source of key material and negotiated capability state; all auth protocols converge here for install and event signaling.
- **Risks:** Large AKM/cipher conditional matrix; incorrect size/hash selection is catastrophic; memory zeroization and reference/event reentrancy handling are delicate.
- **Study notes:** Map AKM families first (legacy/FT/OWE/FILS/SAE), then trace how that affects `kck/kek/ptk` sizing, derivation function, and install path.

## `sources/base-system/iwd/src/handshake.h`
- **Purpose:** Public handshake state struct and API definitions.
- **Important symbols/config:** `enum handshake_kde`, `enum handshake_event`, callback typedefs, full `struct handshake_state` fields, helper APIs for PMK/PTK/IE/key install/OCI/PMKSA.
- **Dependencies:** `vendor_quirks.h`, ELL cleanup macro, IE/cipher enums.
- **Integration role:** Shared contract between authentication, association, and driver-install layers.
- **Risks:** Exposed mutable struct increases coupling; many flags/fields can be set inconsistently by callers if ordering is wrong.
- **Study notes:** Use accessor/mutator functions instead of direct field mutation wherever possible to preserve invariants.

## `sources/base-system/iwd/src/hotspot.c`
- **Purpose:** Hotspot 2.0 profile management (load/watch/update/remove), matching logic (HESSID/realm/roaming consortium), and network-info integration.
- **Important symbols/config:** `struct hs20_config`, file watch callbacks, `hotspot_ops`, `hs20_config_new()`, HS20 extra IE builder.
- **Dependencies:** `knownnetworks`, `storage`, `scan`, `ie`, `network/common` abstractions, ELL dir watch/settings.
- **Integration role:** Supplies persisted HS2.0 credentials and matching heuristics into network selection/association pipeline.
- **Risks:** Dynamic file reload path has TODO for hotspot-specific modified settings; ownership of `hs20_settings` vs `known_networks` cleanup requires careful audit.
- **Study notes:** Focus on matching order and data normalization (`HESSID`, NAI realms, RC length constraints) and on encrypted profile sync/touch semantics.

