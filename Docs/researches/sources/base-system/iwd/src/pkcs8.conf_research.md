# Research: sources/base-system/iwd/src/pkcs8.conf

Source group: `group-003466-134dc373bf58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/src/p2putil.c`
- Purpose: Implements Wi-Fi P2P/WFD IE parsing, validation, memory cleanup, and frame construction for management/action frames (beacon/probe/assoc/GO negotiation/invitation/provision discovery/presence/NOA).
- Important symbols/configuration: `p2p_attr_iter_*`, `wfd_subelem_iter_*`, `p2p_parse_attrs(...)` with `REQUIRED/OPTIONAL`, large `extract_p2p_*`/`p2p_build_*` families, `p2p_build_action_frame`, and `p2p_clear_*` ownership helpers.
- Dependencies: ELL (`l_queue`, alloc/free, endian helpers), `ie_tlv_extract_*`/encapsulation from `ie.h`, WSC parsing/building from `wscutil`.
- Integration role: Core serialization/deserialization layer used by higher-level scan/P2P logic; it turns raw IEs into typed structs and vice versa.
- Risks: `extract_p2p_session_info` copies from `data` instead of `attr` (likely bug), no bounds check against fixed `session_info.data[144]`, strict duplicate/unknown-attr handling can hurt interoperability, `p2p_build_group_info` appears inconsistent with parser format and has suspect iterator progression (`entry2 = entry->next`).
- Study notes: Trace `p2p_parse_*` + corresponding `p2p_build_*` pairs and ensure caller always uses matching `p2p_clear_*` on error paths.

## `sources/base-system/iwd/src/p2putil.h`
- Purpose: Public contract for P2P/WFD attribute enums, frame/attribute structs, parser/build/clear APIs.
- Important symbols/configuration: `enum p2p_attr`, `enum p2p_attr_status_code`, action frame enums, `struct p2p_*` payload models, iterators, and all `p2p_parse_*` / `p2p_build_*` / `p2p_clear_*` prototypes.
- Dependencies: `defs.h` (`SSID_MAX_SIZE`), `wscutil.h`, `struct l_queue`.
- Integration role: Shared type boundary between low-level wire encoding and modules that consume P2P metadata.
- Risks: Many structs contain internal dynamic pointers (`l_queue*`, `char*`, `wfd`) and require explicit clear functions; fixed-size arrays (`device_name[33]`, `data[144]`) require careful length handling.
- Study notes: Treat these structs as ownership-bearing objects, not PODs, once parse/build paths allocate internals.

## `sources/base-system/iwd/src/pkcs8.conf`
- Purpose: Requests boot-time loading of `pkcs8_key_parser` kernel module.
- Important symbols/configuration: Single entry `pkcs8_key_parser`; comment explains need when kernel parser is modular.
- Dependencies: Linux module loading policy/distribution boot config.
- Integration role: Operational packaging support so key loading via `keyctl(2)` works for PKCS#8.
- Risks: If ignored by distro init/module policy, PKCS#8 private key loading can fail at runtime.
- Study notes: This is deployment glue, not runtime C logic.

## `sources/base-system/iwd/src/pmksa.c`
- Purpose: PMKSA cache module with expiration ordering, lookup, insertion, expiry, flush, and optional driver sync callbacks.
- Important symbols/configuration: `dot11RSNAConfigPMKLifetime` (12h), `pmksa_cache_capacity` (default 255, configurable), heap helpers (`min_heap`, `ops`), driver hooks (`driver_add/remove/flush`).
- Dependencies: ELL minheap internals (`__minheap_sift_*`), module framework, settings (`__pmksa_set_config`).
- Integration role: Central store for PMK/PMKID entries reused for roaming/fast re-auth and mirrored to driver when callbacks are wired.
- Risks: Full-cache replacement path frees root and inserts new entry without calling `driver_add` for replacement entry; `akm` match uses bit-overlap (`akm & pmksa->akm`) not strict equality; no explicit locking (assumes single-threaded event loop discipline).
- Study notes: Follow lifecycle `put -> (optional driver_add) -> get/expire/flush -> remove/free` and verify driver callback expectations.

## `sources/base-system/iwd/src/pmksa.h`
- Purpose: Exposes PMKSA entry schema and cache API.
- Important symbols/configuration: `struct pmksa` (addresses, SSID, AKM, PMKID, PMK, expiration), callback typedefs, cache CRUD/maintenance functions.
- Dependencies: `struct l_settings` consumer in config setter.
- Integration role: Interface used by auth/driver integration code to manage PMKSA state.
- Risks: Raw pointer/ownership API (`pmksa*`) requires strict caller discipline.
- Study notes: `__pmksa_cache_get_all` is internal-style API; prefer targeted cache ops unless inspection is needed.

## `sources/base-system/iwd/src/resolve.c`
- Purpose: DNS/domain/mDNS resolver backend abstraction with pluggable methods (`systemd-resolved`, `resolvconf`, `none`).
- Important symbols/configuration: `resolve_ops`, method registry, config key `Network.NameResolvingService` (default `systemd`), `systemd_state` service watch, `resolvconf_path` discovery.
- Dependencies: D-Bus layer, netconfig gating, module system, external `resolvconf` command.
- Integration role: Net configuration path calls `resolve_set_*`/`revert` per interface, backend applies changes to host resolver stack.
- Risks: `resolvconf` path uses shell command construction via `popen`; backend readiness failures mostly logged and dropped; wrapper `resolve_set_dns` ignores empty lists (clearing depends on `revert` path).
- Study notes: Compare behavior differences: systemd is D-Bus transactional per link; resolvconf is process-based state push/delete.

## `sources/base-system/iwd/src/resolve.h`
- Purpose: Minimal public API for resolver object lifecycle and updates.
- Important symbols/configuration: `resolve_new`, `resolve_set_dns`, `resolve_set_domains`, `resolve_set_mdns`, `resolve_revert`, `resolve_free`.
- Dependencies: Opaque `struct resolve` from implementation.
- Integration role: Stable interface for network config components.
- Risks: Semantics depend heavily on selected backend.
- Study notes: Call `resolve_revert` on teardown to avoid stale per-link settings.

## `sources/base-system/iwd/src/rfkill.c`
- Purpose: Tracks WLAN rfkill state, maps rfkill IDs to wiphy IDs, offers soft-block control and watch callbacks.
- Important symbols/configuration: `rfkill_map_entry`, `/dev/rfkill` reader (`rfkill_read`), `/sys/class/rfkill/.../device/index` mapping, watch list (`rfkill_watch_add/remove`).
- Dependencies: Linux rfkill API/events, ELL I/O/queue utilities.
- Integration role: Provides central rfkill status and control used by device/state management.
- Risks: Event/read failures stop handler path; mapping depends on sysfs readability; callback consumers must tolerate rapid updates.
- Study notes: Event ops handled: add/change/del only for `RFKILL_TYPE_WLAN`.

## `sources/base-system/iwd/src/rfkill.h`
- Purpose: Public rfkill API for watches, querying hard/soft state, and setting soft state.
- Important symbols/configuration: `rfkill_state_cb_t`, `rfkill_watch_add/remove`, `rfkill_get_*`, `rfkill_set_soft_state`.
- Dependencies: Requires rfkill module initialization.
- Integration role: Consumer-facing interface for radio kill-switch behavior.
- Risks: `rfkill_set_soft_state` can fail if mapping missing or write fails.
- Study notes: State is per `wiphy_id`, not per netdev directly.

## `sources/base-system/iwd/src/rrm.c`
- Purpose: Implements station-side 802.11 Radio Resource Measurement handling (currently beacon measurement requests and reports).
- Important symbols/configuration: request-rate cap (`MAX_REQUESTS_PER_SEC=2`), request parsing (`rrm_handle_beacon_request`), scan integration (`scan_active_full/passive_full`), report builder (`rrm_build_measurement_report`).
- Dependencies: `station`, `scan`, `netdev`, `frame-xchg`, `wiphy`, `nl80211` frame TX.
- Integration role: Receives measurement action frames via frame watch, runs scan/table lookup, sends measurement reports back to AP.
- Risks: Fixed `frame[512]` for multi-report response can overflow if many BSS entries are appended; only subset of beacon request subelements/modes supported; repeated/autonomous reporting mostly rejected.
- Study notes: Main flow is `rrm_frame_watch_cb -> rrm_handle_beacon_request -> scan/table path -> rrm_report_beacon_results -> rrm_send_response`.

## `sources/base-system/iwd/src/sae.c`
- Purpose: Full SAE auth state machine (commit/confirm/accepted), including ECC PWE derivation, key derivation (KCK/PMK/PMKID), retransmission/sync handling, and AP interop handling.
- Important symbols/configuration: `enum sae_state`, retry limits (`SAE_RETRANSMIT_TIMEOUT`, `SAE_SYNC_MAX`, `SAE_MAX_ASSOC_RETRY`), mode switch (`CRYPTO_SAE_LOOPING` vs `CRYPTO_SAE_HASH_TO_ELEMENT`), env debug flag `IWD_SAE_DEBUG`.
- Dependencies: ECC/crypto helpers, handshake state, IE parsing, auth protocol framework, MPDU encoding.
- Integration role: Authentication backend used by handshake layer; emits auth/assoc frames via callbacks and installs PMK/PMKID into handshake state on success.
- Risks: Hunt-and-pecking loop uses 30 iterations (commented tradeoff vs spec recommendation); many interop workarounds (e.g., unsupported-group handling) can complicate strict spec behavior; complex parser/state transitions are high-risk for edge-case regressions.
- Study notes: Read verification functions by state (`sae_verify_*`) first, then process functions (`sae_process_commit/confirm`), then key derivation.

## `sources/base-system/iwd/src/sae.h`
- Purpose: SAE public entry points for creating/controlling SAE auth state machine.
- Important symbols/configuration: callback typedefs for auth/assoc TX, `sae_sm_new`, `sae_sm_is_h2e`, force toggles (`sae_sm_force_hunt_and_peck`, `sae_sm_force_default_group`).
- Dependencies: `auth_proto`, `handshake_state`.
- Integration role: Handshake layer plugs these callbacks/APIs into connection workflow.
- Risks: Force APIs intentionally override negotiated behavior; use only for compatibility/testing.
- Study notes: Mode selection depends on RSNXE + available SAE PTs at construction.

## `sources/base-system/iwd/src/scan.c`
- Purpose: Core scan orchestration engine: builds nl80211 scan commands, queues prioritized scan work, handles kernel scan events/results, parses BSS IEs, ranks candidates, and manages periodic scanning.
- Important symbols/configuration: `scan_context`, `scan_request`, `scan_periodic`; config keys `Scan.InitialPeriodicScanInterval`, `Scan.MaximumPeriodicScanInterval`, `Scan.DisablePeriodicScan`, `Scan.DisableMacAddressRandomization`, `Rank.BandModifier*`, `Rank.HighUtilizationThreshold`, `Rank.HighStationCountThreshold`.
- Dependencies: nl80211/genl, wiphy/radio-work scheduler, known networks, IE/P2P parsers, vendor quirks, band utilities.
- Integration role: Shared scanning substrate for station logic, RRM, hidden/OWE follow-up scans, and external firmware-scan fetches.
- Risks: High state complexity around concurrent/external scans, cancellation, and regdom updates; behavior differences across drivers/features (flush/random-MAC/dwell support); ranking heuristics are config-sensitive and can bias selection strongly.
- Study notes: Follow state machine from `scan_common` enqueue to `scan_notify` event handling to `scan_get_results`; then study IE parsing (`scan_parse_bss_information_elements`) and rank computation.

## `sources/base-system/iwd/src/scan.h`
- Purpose: Public scan API and scan result data model.
- Important symbols/configuration: `struct scan_bss`, `struct scan_parameters`, scan start/stop/cancel APIs, periodic scan APIs, firmware scan fetch, helper comparators/security extraction.
- Dependencies: `defs.h`, vendor-quirk definitions, opaque IE/P2P/Wiphy types.
- Integration role: Contract for all modules that request scans or consume scan results.
- Risks: `scan_bss` carries many allocated subfields requiring `scan_bss_free`; callback ownership (`scan_notify_func_t` return value) controls who frees result queues.
- Study notes: Pay attention to ownership conventions and `scan_notify_func_t` semantics (`true` means caller takes BSS list ownership).

