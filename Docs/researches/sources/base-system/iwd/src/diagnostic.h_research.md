# Research: sources/base-system/iwd/src/diagnostic.h

Source group: `group-003459-795a2bb1f3ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/src/crypto.c`
- Purpose: Core crypto utility implementation for iwd (hash/MAC wrappers, key derivation, AES wrap/SIV helpers, legacy ARC4, WPA/FT/SAE derivations).
- Important symbols/configuration: `crypto_dh5_prime`/`crypto_dh5_generator` (RFC3526 group 5), `hmac_*`, `cmac_aes`, `aes_wrap`/`aes_unwrap` (RFC3394), `aes_siv_encrypt`/`aes_siv_decrypt` (RFC5297), `crypto_kdf`/`prf_*`/`hkdf_*`, PTK/PMK-R0/R1/PMKID derivation helpers, SAE ECC helpers.
- Dependencies: ELL crypto/ECC APIs (`l_checksum`, `l_cipher`, `l_ecc_*`, `l_cert_pkcs5_pbkdf2`), Linux `ETH_ALEN`, local constants (`SSID_MAX_SIZE`).
- Integration role: Shared cryptographic backend used by authentication, handshake, DPP/SAE, FT roaming, and passphrase->PSK conversion paths.
- Risks: Includes legacy primitives (MD5/SHA1/ARC4) for compatibility; several APIs assume caller provides valid lengths/block alignment; `memcmp` is used for auth-tag comparison; misuse of generic helpers can silently weaken protocol behavior.
- Study notes: Track standards mapping in comments (802.11, RFC3394/5297/5869/5295); follow sensitive data cleanup via `explicit_bzero`; verify all call sites enforce expected key/input sizes.

### `sources/base-system/iwd/src/crypto.h`
- Purpose: Public crypto interface and Wi‑Fi cipher/AKM constants for the rest of iwd.
- Important symbols/configuration: `enum crypto_cipher`, `enum crypto_akm`, GTK/IGTK size macros, all exported KDF/HMAC/AES/SAE/PTK/FT prototypes.
- Dependencies: ELL checksum types, forward declarations for ECC types and `iovec`.
- Integration role: Contract layer consumed by handshake/EAP/DPP/station logic.
- Risks: API is low-level and permissive; incorrect lengths/types at call sites can produce invalid security material.
- Study notes: Use this file as the index for crypto call graph and protocol coverage.

### `sources/base-system/iwd/src/dbus.c`
- Purpose: D-Bus utility implementation (error construction, pending-reply helper, basic `{sv}` dict append, global bus lifecycle).
- Important symbols/configuration: `g_dbus`, `dbus_error_*` family, `dbus_error_from_errno`, `dbus_pending_reply`, `dbus_append_dict_basic`.
- Dependencies: ELL D-Bus APIs, `IWD_SERVICE` namespace, `agent_shutdown()`.
- Integration role: Shared error/pattern helpers used by many D-Bus-facing modules.
- Risks: Global singleton bus pointer; `dbus_append_dict_basic` only supports basic variant types; errno mapping may hide nuanced backend failures as generic `.Failed`.
- Study notes: Read alongside module D-Bus handlers to understand error surface consistency.

### `sources/base-system/iwd/src/dbus.h`
- Purpose: D-Bus namespace/path definitions and helper prototypes.
- Important symbols/configuration: `IWD_SERVICE`, all interface name macros (`IWD_DEVICE_INTERFACE`, `IWD_DPP_INTERFACE`, etc.), base/object paths, helper function declarations.
- Dependencies: ELL D-Bus types.
- Integration role: Single source of truth for exported D-Bus API naming.
- Risks: Renaming/breaking constants here affects all external clients.
- Study notes: Start here when mapping feature modules to D-Bus objects/interfaces.

### `sources/base-system/iwd/src/defs.h`
- Purpose: Small shared definitions header.
- Important symbols/configuration: `SSID_MAX_SIZE` set to `32`.
- Dependencies: None beyond include guard.
- Integration role: Used by crypto/DPP/settings paths for SSID bounds.
- Risks: Any change alters many validation and buffer-size assumptions.
- Study notes: Keep aligned with 802.11 SSID length constraints.

### `sources/base-system/iwd/src/device.c`
- Purpose: Implements `net.connman.iwd.Device` D-Bus object behavior per netdev.
- Important symbols/configuration: `struct device` state (`powered`, `dbus_powered`, `wiphy_rfkill_watch`), property getters/setters (`Name`, `Address`, `Powered`, `Adapter`, `Mode`), async set callbacks and destroy handlers.
- Dependencies: netdev/wiphy watchers, D-Bus helpers, util address formatting.
- Integration role: Bridges kernel netdev/wiphy events into stable D-Bus properties/mutations.
- Risks: Async property set lifetime must stay correct; mode/power races possible across concurrent netdev events; unsupported iftypes are filtered/ignored.
- Study notes: Follow watcher flow (`device_netdev_notify`, `device_wiphy_state_changed_event`) to understand reconciliation between requested vs actual powered state.

### `sources/base-system/iwd/src/diagnostic.c`
- Purpose: Diagnostic data formatting/mapping helpers.
- Important symbols/configuration: `diagnostic_info_to_dict` (station metrics -> `{sv}`), `diagnostic_akm_suite_to_security` (AKM enum -> user-facing security string).
- Dependencies: `diagnostic.h`, `dbus_append_dict_basic`, RSN AKM enums from `ie.h`.
- Integration role: Shared by station/AP diagnostic D-Bus surfaces.
- Risks: Unknown/new MCS/AKM values degrade to omitted/`"Unknown"`; relies on flags for field presence.
- Study notes: Useful for tracing what telemetry fields are intentionally exposed vs suppressed.

### `sources/base-system/iwd/src/diagnostic.h`
- Purpose: Declares diagnostic station info structure and helper APIs.
- Important symbols/configuration: `enum diagnostic_mcs_type`, `struct diagnostic_station_info` with presence bitfields.
- Dependencies: forward-declared `enum ie_rsn_akm_suite`.
- Integration role: Data contract between lower-level stats collection and D-Bus/reporting layers.
- Risks: Bitfield-driven optionality requires careful initialization to avoid stale/garbage fields appearing.
- Study notes: Read with netlink stats producers to see how each `have_*` bit is set.

### `sources/base-system/iwd/src/dpp-util.c`
- Purpose: DPP helper library for URI/config parsing, DPP attribute encoding/decoding, AES-SIV wrapping, ECC/HKDF-based DPP and PKEX key/auth derivations, ASN.1 point conversion.
- Important symbols/configuration: URI helpers (`dpp_generate_uri`, `dpp_parse_uri`), config JSON helpers, attr iterators (`dpp_attr_iter_*`), wrapped data helpers, key derivation functions (`dpp_derive_*`), static OIDs for P-256/P-384.
- Dependencies: crypto helpers (`aes_siv_*`, `hkdf_*`, `prf_plus`), band/channel conversion, JSON parser, scan freq set, ELL ECC/ASN.1/base64 APIs.
- Integration role: Cryptographic and serialization substrate used directly by the DPP state machine in `dpp.c`.
- Risks: `dpp_configuration_to_json` interpolates strings without JSON escaping; URI parser currently ignores/stubs some tokens (`H`,`I`); many varargs builders rely on strict caller correctness.
- Study notes: Validate DPP spec section references in comments; focus on AD0/AD1 handling rules because they are easy to misuse.

### `sources/base-system/iwd/src/dpp-util.h`
- Purpose: DPP types/constants/API declarations.
- Important symbols/configuration: DPP frame/status/attribute enums, `dpp_uri_info`, `dpp_configuration`, attr iterator struct, all helper prototypes.
- Dependencies: `defs.h` for SSID bounds, ELL forward decls, RSN AKM enum.
- Integration role: Public contract between DPP engine (`dpp.c`) and utility implementations.
- Risks: Enum values are wire-format critical; accidental drift breaks interoperability.
- Study notes: Use as quick map of which protocol primitives are implemented in-tree.

### `sources/base-system/iwd/src/dpp.c`
- Purpose: Full DPP + PKEX protocol engine, including D-Bus control plane, off-channel scheduling, frame TX/RX handling, authentication/configuration flow, and profile write/connect orchestration.
- Important symbols/configuration: `struct dpp_sm` state machine context; enums `dpp_state`/`dpp_interface`; timeouts/retry constants; handlers for each DPP frame type; D-Bus methods (`StartEnrollee`, `StartConfigurator`, `ConfigureEnrollee`, PKEX methods); offchannel + frame-watch integration.
- Dependencies: Very broad: netdev/wiphy/station/scan/network/handshake/storage/frame-xchg/offchannel/nl80211/json/crypto/dpp-util/dbus.
- Integration role: High-level orchestrator connecting cryptographic DPP primitives, wireless frame exchange, and iwd profile management.
- Risks: High complexity and many asynchronous edges (offchannel timeouts, retries, station-state races, agent callbacks); subtle AD construction correctness is protocol-critical; one suspicious validation uses `if (*ptr != 0x1a && *(ptr + 1) != 1)` which may allow partial mismatch.
- Study notes: Best read by lifecycle: creation/reset, enrollee flow, configurator flow, PKEX flow, then shared MLME retry/offchannel logic; `dpp_reset()` is the key cleanup boundary.

### `sources/base-system/iwd/src/eap-aka.c`
- Purpose: EAP-AKA and EAP-AKA' client method implementation (identity/challenge/notification handling, SIM-backed auth, key derivation, response MAC building).
- Important symbols/configuration: `struct eap_aka_handle`, state enum, AKA constants, `handle_challenge`, `check_milenage_cb`, `eap_aka_finish`, method registrations for `EAP_TYPE_AKA` and `EAP_TYPE_AKA_PRIME`.
- Dependencies: EAP core/private APIs, SIM auth provider (`sim_auth_*`), shared crypto helpers for PRFs/HMAC/KDF operations.
- Integration role: Pluggable EAP method for enterprise/cellular-auth Wi‑Fi environments.
- Risks: Strict state/attribute validation can hard-fail interop with nonconforming peers; sensitive material handling depends on reset/free paths; async SIM backend disappearance causes method error.
- Study notes: Compare AKA vs AKA' branches (`AT_KDF`, prime derivation path) and protected result-indication behavior.

### `sources/base-system/iwd/src/eap-gtc.c`
- Purpose: Minimal EAP-GTC method (password challenge-response).
- Important symbols/configuration: `EAP_GTC_MAX_PASSWORD_LEN`, `struct eap_gtc_state`, settings lookup keys (`<prefix>Password`, fallback `<prefix>GTC-Secret`), secret prompting logic.
- Dependencies: EAP core/private APIs, settings/secret queue helpers.
- Integration role: Optional legacy/simple EAP plugin.
- Risks: GTC is plaintext-password style and weak unless tunneled (typically inside TLS methods); method marks success immediately after one response.
- Study notes: Security posture depends almost entirely on outer EAP method deployment context.

### `sources/base-system/iwd/src/eap-md5.c`
- Purpose: EAP-MD5 challenge method implementation.
- Important symbols/configuration: `struct eap_md5_state`, MD5 response computation using EAP identifier + secret + challenge, settings lookup with `<prefix>Password`/`<prefix>MD5-Secret`.
- Dependencies: EAP core/private APIs, ELL MD5 checksum.
- Integration role: Legacy EAP method plugin.
- Risks: Cryptographically obsolete (MD5, no mutual auth, no key export); implementation reports success after response generation, so actual trust relies on external EAP success signaling.
- Study notes: Keep for compatibility only; prefer stronger tunneled methods in production.

