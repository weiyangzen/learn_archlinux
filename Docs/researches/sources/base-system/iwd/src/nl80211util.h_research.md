# Research: sources/base-system/iwd/src/nl80211util.h

Source group: `group-003465-d4250c98feaa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/src/nl80211util.c`
- **Purpose:** Shared nl80211 helper layer for iwd: validates/parses generic netlink attributes and builds many common nl80211 command messages (disconnect/deauth, key ops, frame tx, station flags, external auth, channel definitions, RSN attrs).
- **Important symbols/config:**
  - Attribute extraction functions (`extract_ifindex`, `extract_ssid`, `extract_nested`, etc.) enforce strict type/length checks.
  - `parse_attrs()` + `handler_for_nl80211()/handler_for_*()` implement varargs-driven required-attribute parsing with explicit error codes (`-ENOSYS`, `-EINVAL`, `-ENOENT`, `-EALREADY`).
  - Message builders like `nl80211_build_new_key_group()`, `nl80211_build_cmd_frame()`, `nl80211_append_rsn_attributes()`.
- **Dependencies:** ELL genl APIs, Linux `nl80211.h` constants, iwd `band`, `ie`, `handshake`, `util`.
- **Integration role:** Centralizes low-level netlink serialization/parsing so higher modules (P2P/offchannel/wiphy/netdev flows) don’t duplicate nl80211 wire handling.
- **Risks/edge cases:**
  - Varargs API is type/order fragile; caller mismatch can corrupt parsing.
  - Some extracted values are pointers into message memory (`iovec`, MAC/name pointers), so lifetime must remain within message scope.
  - Strict required-attribute semantics can reject partially valid kernel replies.
- **Study notes:** Start from `nl80211_parse_attrs()` call sites to understand required vs optional attrs; nested parsing (`NL80211_ATTR_KEY`, survey) is a recurring pattern.

## `sources/base-system/iwd/src/nl80211util.h`
- **Purpose:** Public interface for `nl80211util.c`.
- **Important symbols:** Declarations for attribute parsing helpers and all nl80211 message builders, plus frequency/channel and RSN append helpers.
- **Dependencies:** Forward declarations of `band_chandef`, `scan_freq_set`, `band`, `handshake_state`, ELL genl types.
- **Integration role:** Used broadly by modules needing nl80211 request/response glue.
- **Risks:** Wide surface area; API changes ripple across many modules.
- **Study notes:** Pair each declaration with implementation to map which flows still use flat attrs vs nested key attrs.

## `sources/base-system/iwd/src/offchannel.c`
- **Purpose:** Implements off-channel “remain-on-channel” work scheduling/cancellation around nl80211 ROC and cancel ROC commands.
- **Important symbols/config:**
  - `struct offchannel_info` tracks command IDs, cookies, callbacks, cancellation state.
  - Uses `wiphy_radio_work_*` queueing to serialize radio work by wiphy.
  - MLME notify handler (`offchannel_mlme_notify`) reconciles async events with ACK timing (`early_cookie`, `needs_cancel`).
- **Dependencies:** ELL genl/queue, nl80211 constants, `wiphy` work framework, iwd module lifecycle.
- **Integration role:** Reusable primitive for components that need temporary channel ownership without taking over full interface state.
- **Risks/edge cases:**
  - Complex races between command ACK, event ordering, and user cancellation.
  - Duplicate/early events from external processes are handled heuristically via cookie matching.
  - Destroy callback can be invoked early with `-ECANCELED`; callers must tolerate partial start.
- **Study notes:** Trace the state machine across `offchannel_start()` → `offchannel_work_ready()` → `offchannel_roc_cb()` + MLME notifications + `offchannel_cancel()`.

## `sources/base-system/iwd/src/offchannel.h`
- **Purpose:** Public API for offchannel operations.
- **Important symbols:** `offchannel_start()`, `offchannel_cancel()`, `offchannel_started_cb_t`, `offchannel_destroy_cb_t`.
- **Dependencies:** Fixed-width integer types and callback conventions.
- **Integration role:** Allows higher modules to request/cancel ROC sessions without direct nl80211 logic.
- **Risks:** Caller must retain `wdev_id`/work `id` and handle async destroy semantics correctly.
- **Study notes:** Treat returned ID as radio-work handle, not nl80211 command ID.

## `sources/base-system/iwd/src/ofono.c`
- **Purpose:** oFono integration plugin providing SIM/USIM/ISIM auth services for EAP-SIM/AKA/AKA’ via iwd `simauth`.
- **Important symbols/config:**
  - `struct sa_data` stores app paths and one outstanding request (`pending`, `serial`).
  - Driver hooks: `ofono_sim_auth_run_gsm`, `ofono_sim_auth_check_milenage`, cancel/remove callbacks.
  - Discovery chain: service watch → modem list (`GetModems`) → interface detection → `GetProperties`/`GetApplications` → register `iwd_sim_auth`.
- **Dependencies:** ELL DBus, iwd `dbus`, `simauth`, module framework, oFono DBus interfaces (`org.ofono.*`).
- **Integration role:** Bridges cellular SIM auth backend into Wi-Fi EAP flows; dynamically registers/unregisters providers as modem/ofono state changes.
- **Risks/edge cases:**
  - Single in-flight auth per modem (`-EBUSY`); no request queueing.
  - Many parse paths fail soft and return null auth data; robust error handling is critical for callers.
  - Interface disappearance/service drop must fully clean pending DBus serials and callbacks.
- **Study notes:** The file intentionally serializes async discovery to reduce concurrency complexity; review cleanup paths (`modem_destroy`, `ofono_disappeared`) for lifecycle guarantees.

## `sources/base-system/iwd/src/owe.c`
- **Purpose:** OWE (Opportunistic Wireless Encryption) state machine: select ECC group, build DH parameter IE, derive PMK/PMKID from peer DH key.
- **Important symbols/config:**
  - `struct owe_sm` holds handshake state, ECC keys, retry/group selection.
  - `owe_reset()` rotates groups (`l_ecc_supported_ike_groups`) or forces group 19 when configured.
  - `owe_compute_keys()` performs ECDH + HKDF + PMKID derivation (RFC 8110 logic).
- **Dependencies:** ELL ECC/checksum APIs, iwd `crypto`, `ie`, `handshake`, `mpdu`, auth status codes.
- **Integration role:** Plugged into association/auth handshake pipeline for open-but-encrypted OWE networks.
- **Risks/edge cases:**
  - Only group 19/20 hash mapping is handled; others fail.
  - Sensitive material zeroization is partial (`ss_buf` path); transient buffers (`prk`, `pmk`) remain stack-resident.
  - Peer DH IE validation is strict and returns protocol errors.
- **Study notes:** Follow `owe_sm_new()` → `owe_build_dh_ie()` → `owe_process_dh_ie()`; group retry (`owe_next_group`) is key for interoperability.

## `sources/base-system/iwd/src/owe.h`
- **Purpose:** Public OWE state-machine API.
- **Important symbols:** `owe_sm_new/free`, `owe_build_dh_ie`, `owe_process_dh_ie`, `owe_next_group`.
- **Dependencies:** handshake state forward declaration.
- **Integration role:** Minimal interface consumed by handshake/auth layers.
- **Risks:** Caller owns sequencing and buffer sizing for IE output.
- **Study notes:** `owe_build_dh_ie` requires caller-provided buffer; length returned via `len_out`.

## `sources/base-system/iwd/src/p2p.c`
- **Purpose:** Full Wi-Fi P2P subsystem: device discovery, peer DBus model, GO negotiation, WSC provisioning, group/client connect flows, WFD service integration, and teardown.
- **Important symbols/config:**
  - Core objects: `struct p2p_device`, `p2p_peer`, `p2p_wfd_properties`, discovery-user tracking.
  - Discovery loop mixes active scans and remain-on-channel listen windows (`scan_active_full`, ROC timers, frame watches).
  - Connection pipeline: Provision Discovery ↔ GO Negotiation ↔ interface creation ↔ WSC enrollee/AP startup ↔ WPA2 connect ↔ DHCP/netconfig.
  - DBus interfaces: `IWD_P2P_INTERFACE`, peer interface, WFD interface, service manager methods.
  - Config knobs: `[P2P].ConfigurationMethods`, `[P2P].DeviceType`, `[P2P].DHCPTimeout`; defaults include GO intent 2 and social channels 1/6/11.
- **Dependencies:** Very broad: nl80211/genl, wiphy/scan/netdev/ap/netconfig/frame-xchg, WSC/P2P parsers/builders, DBus, crypto/handshake/band utilities.
- **Integration role:** High-level orchestration layer connecting kernel nl80211 events + frame exchanges + userspace DBus control into usable P2P features.
- **Risks/edge cases:**
  - Large asynchronous state machine with many race-prone transitions (disconnect, disable, pending frame exchanges, interface creation).
  - Several TODO/interop compromises (channel-list validation stub, scan/ROC heuristics, assumptions around peer behavior).
  - Sensitive material handling exists (`explicit_bzero` for PIN/PSK) but depends on all failure paths reaching reset logic.
  - Global/static shared state (`p2p_own_wfd`, global queues) increases coupling across devices.
- **Study notes:** Best read by flow:  
  1) discovery (`p2p_device_discovery_start`, `p2p_scan_notify`, probe handling),  
  2) connection setup (`p2p_peer_connect` onward),  
  3) GO vs client split (`p2p_group_start` vs `p2p_try_connect_group`),  
  4) cleanup (`p2p_connect_failed`, `p2p_connection_reset`, `p2p_device_free`).

## `sources/base-system/iwd/src/p2p.h`
- **Purpose:** Public entry points for lifecycle sync with netlink interface updates.
- **Important symbols:** `p2p_device_update_from_genl()`, `p2p_device_destroy()`, `p2p_device_find()`.
- **Dependencies:** `struct l_genl_msg`, `struct p2p_device`, `bool`.
- **Integration role:** Used by higher-level interface-management code to create/update/remove P2P device objects from nl80211 notifications.
- **Risks:** `p2p_device_update_from_genl` has dual create/update behavior; callers must pass correct `create` mode.
- **Study notes:** This header intentionally exposes minimal control; most behavior is internal to `p2p.c`.

