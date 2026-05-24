# Research: sources/base-system/iwd/src/vendor_quirks.c

Source group: `group-003467-29b271ce5e15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/src/simauth.c`
- **Purpose:** Runtime registry/lifecycle for SIM/AKA auth providers used by EAP-SIM/EAP-AKA flows.
- **Important symbols/config:** `struct iwd_sim_auth`, global `auth_providers`, capability flags (`sim_supported`, `aka_supported`), `pending` request ID, unregister watchers.
- **Dependencies:** ELL queue (`l_queue_*`), `watchlist`, driver vtable from `simauth.h`, module hooks via `IWD_MODULE`.
- **Integration role:** Exposes provider creation/registration/lookup/cancel/remove APIs consumed by EAP/auth paths; picks first provider matching requested SIM/AKA capability.
- **Risks:** Only one `pending` ID is tracked per provider (overwritten by next request); no explicit locking; caller must avoid use-after-remove.
- **Study notes:** Trace callers of `iwd_sim_auth_find`, `sim_auth_check_milenage`, and provider driver implementations to understand request concurrency guarantees.

## `sources/base-system/iwd/src/simauth.h`
- **Purpose:** Public contract for SIM auth providers and request callbacks.
- **Important symbols/config:** key length constants (`EAP_AKA_*`, `EAP_SIM_*`, `NUM_RANDS_MAX`), callback typedefs, `struct iwd_sim_auth_driver`.
- **Dependencies:** basic integer/bool types; opaque `struct iwd_sim_auth`.
- **Integration role:** Defines driver ABI used by modem/SIM backends and station/EAP consumers.
- **Risks:** API contracts rely on callback NULL/non-NULL conventions for error/sync-failure; misuse can silently break auth logic.
- **Study notes:** Validate each driver implements callback semantics exactly as documented (especially AUTS/sync-failure cases).

## `sources/base-system/iwd/src/simutil.c`
- **Purpose:** EAP-SIM/EAP-AKA crypto and packet helpers (PRFs, MAC handling, TLV helpers, header/attribute builders).
- **Important symbols/config:** custom SHA1 block function `G`, `eap_aka_derive_primes`, `eap_aka_prf_prime`, `eap_sim_fips_prf`, `eap_sim_verify_mac`, TLV iterator functions.
- **Dependencies:** ELL checksum/HMAC APIs, local crypto wrappers (`hmac_sha1/sha256`), EAP internals (`eap_state`, `eap_method_respond`), constants in `simutil.h`.
- **Integration role:** Shared utility layer used by EAP method code to derive keys, build/verify protocol payloads, and parse attributes.
- **Risks:** Several routines assume caller-valid lengths (`identity`, output sizes, `olen` multiple expectations); some casts/alignment assumptions (`(uint32_t *)block`) require careful platform behavior.
- **Study notes:** Cross-check with RFC 4186/4187/5448 and 3GPP TS 33.402 to verify interop-sensitive byte ordering and field composition.

## `sources/base-system/iwd/src/simutil.h`
- **Purpose:** Shared constants/enums/API declarations for EAP-SIM/EAP-AKA utility logic.
- **Important symbols/config:** key size constants, padding modes, `EAP_SIM_ROUND`, `enum eap_sim_at`, error/fail enums, TLV iterator struct/API.
- **Dependencies:** depends on external `enum eap_type`/`struct eap_state` declarations from EAP internals.
- **Integration role:** Central protocol contract used by SIM/AKA packet builders/parsers and method implementations.
- **Risks:** Length/padding conventions are strict; wrong `ptype` or field lengths will break packet parsing/MAC verification.
- **Study notes:** Keep this header aligned with RFC-defined attribute IDs and any future AKA’ extensions.

## `sources/base-system/iwd/src/station.c`
- **Purpose:** Core station state machine for scanning, connecting, roaming, autoconnect, DBus APIs, and per-interface lifecycle.
- **Important symbols/config:** `struct station`, `station_enter_state`, scan pipeline (`station_scan_trigger`, quick/full/DBus scans), roam pipeline (neighbor reports, FT/preauth/reassoc), ANQP/OWE handling, signal agent support.
- **Dependencies:** large integration surface: `netdev`, `scan`, `wiphy`, `network`, `handshake`, `eap`, `netconfig`, `pmksa`, `sysfs`, `vendor_quirks`, `watchlist`, DBus.
- **Integration role:** Orchestrates almost all client-mode Wi-Fi behavior and exports `IWD_STATION_INTERFACE` (+ diagnostic/debug interfaces).
- **Risks:** High complexity and many async callbacks/timers; subtle state races (connect/disconnect/scan overlap), roaming fallback edge cases, and behavior coupled to kernel/driver quirks and config values.
- **Study notes:** Best read by flows: (1) autoconnect startup, (2) connect callbacks/error retry, (3) roaming decision tree, (4) DBus method entrypoints and pending message handling.

## `sources/base-system/iwd/src/station.h`
- **Purpose:** Public station API and state/event enums.
- **Important symbols/config:** `enum station_state`, `enum station_event`, watch callback typedefs, connection/disconnection and scan-result APIs.
- **Dependencies:** opaque forward declarations (`netdev`, `network`, `scan_bss`, etc.).
- **Integration role:** Interface boundary used by other modules to observe/control station behavior.
- **Risks:** External callers must respect state machine assumptions (e.g., when calling connect/disconnect helpers).
- **Study notes:** Map each exported function to its `station.c` path to understand side effects and required preconditions.

## `sources/base-system/iwd/src/storage.c`
- **Purpose:** Persistent storage layer for profiles, known frequencies, EAP-TLS cache, and optional profile encryption.
- **Important symbols/config:** `storage_path`, `storage_hotspot_path`, transactional `write_file`, profile encrypt/decrypt (`__storage_encrypt`, `__storage_decrypt`), system key derivation (`storage_init` with HKDF).
- **Dependencies:** filesystem/syscalls, ELL settings/string helpers, crypto (`aes_siv_*`, `hkdf_*`), security type helpers.
- **Integration role:** Backend for network provisioning/state persistence and TLS session cache wiring.
- **Risks:** static global paths/key state; encryption metadata mismatch yields profile unreadability; comment notes TLS cache secrets are written plaintext (permission-protected but not encrypted).
- **Study notes:** Follow call chain from profile load/sync sites and verify behavior when system key is absent/changed/corrupted.

## `sources/base-system/iwd/src/storage.h`
- **Purpose:** Storage API declarations for file I/O, profile operations, cache sync, and encryption init/deinit.
- **Important symbols/config:** variadic `read_file`/`write_file`, network profile helpers, `storage_init/storage_exit`, internal encrypt/decrypt entrypoints.
- **Dependencies:** `struct l_settings`, `enum security`, std types.
- **Integration role:** Shared include used across modules needing durable state.
- **Risks:** `__storage_*` are low-level and easy to misuse without matching caller assumptions.
- **Study notes:** Prefer higher-level `storage_network_*`/`storage_decrypt` unless extending encryption pipeline.

## `sources/base-system/iwd/src/sysfs.c`
- **Purpose:** Small helper layer for checking/writing IPv4/IPv6 sysctl interface settings under `/proc/sys/net/.../conf/...`.
- **Important symbols/config:** `sysfs_supports_ipv{4,6}_setting`, `sysfs_write_ipv{4,6}_setting`, internal `write_string`.
- **Dependencies:** basic file/stat syscalls, ELL logging/helpers.
- **Integration role:** Used by station code to toggle ARP/ND/traffic-drop kernel knobs on connect/roam/disconnect.
- **Risks:** write return handling is raw byte count; partial writes are not retried; failures are logged but not escalated.
- **Study notes:** Audit consumers for fallback behavior when knobs are unsupported or writes fail.

## `sources/base-system/iwd/src/sysfs.h`
- **Purpose:** Public declarations for sysfs/proc sysctl capability probes and writes.
- **Important symbols/config:** four small APIs (supports/write for v4/v6).
- **Dependencies:** none beyond basic C headers.
- **Integration role:** Thin cross-module interface used primarily by station logic.
- **Risks:** no typed enums for setting names; string misuse is possible.
- **Study notes:** Candidate for stronger typing if more kernel knobs are added.

## `sources/base-system/iwd/src/udev.c`
- **Purpose:** Listens to udev netlink uevents for network subsystem and logs interface add events.
- **Important symbols/config:** netlink socket setup, classic BPF filter (`subsys_filter`) keyed to `libudev` magic and `net` subsystem hash, group membership (`GROUP_UDEV`).
- **Dependencies:** netlink socket APIs, ELL I/O loop/module framework.
- **Integration role:** Auxiliary module for observing udev events; currently mostly informational (`l_info` on ACTION=add).
- **Risks:** hardcoded subsystem hash/magic assumptions; limited event handling (only parses a few properties, only logs add).
- **Study notes:** If expanding behavior, confirm compatibility of udev header/hash semantics across environments.

## `sources/base-system/iwd/src/util.c`
- **Purpose:** General utility helpers: SSID/address parsing, identity splitting, IPv4 prefix parsing, linear mapping, scan frequency set container/ops, decay table.
- **Important symbols/config:** `util_ssid_to_utf8`, `util_ssid_is_hidden`, `util_string_to_address`, `util_ip_prefix_tohl`, `struct scan_freq_set` and full API, `util_exponential_decay`.
- **Dependencies:** ELL utilities, networking headers, band conversion helpers.
- **Integration role:** Widely reused foundational helpers, especially `scan_freq_set` used heavily by station/scan logic.
- **Risks:** several functions return static buffers (non-reentrant/thread-unsafe); frequency set channel limits are encoded by fixed ranges.
- **Study notes:** For scan behavior analysis, focus on `scan_freq_set_constrain/clone/foreach` and channel-band conversions.

## `sources/base-system/iwd/src/util.h`
- **Purpose:** Public utility API/macros and inline constant-time selection helpers.
- **Important symbols/config:** `MAC`/`MAC_STR` macros, secure select/fill helpers, IP/netmask helpers, `scan_freq_set` API declarations.
- **Dependencies:** standard integer/types + ELL cleanup macro support.
- **Integration role:** Shared include across most modules; central low-level helper contract.
- **Risks:** inline helpers rely on caller-provided valid sizes/prefix values; static buffer semantics from `util.c` aren’t visible at header level.
- **Study notes:** Keep security-sensitive callers on `util_secure_select*` instead of branch-based alternatives.

## `sources/base-system/iwd/src/vendor_quirks.c`
- **Purpose:** Maintains AP vendor OUI quirk mapping and string rendering.
- **Important symbols/config:** static `oui_quirk_db`, `vendor_quirks_append_for_oui`, `vendor_quirks_to_string`.
- **Dependencies:** minimal (`memcmp`, ELL macros).
- **Integration role:** Injects vendor-specific behavior modifiers into scan/BSS handling (e.g., roam candidate handling, replay counter mismatch).
- **Risks:** static table is small/manual; missing delimiters in `vendor_quirks_to_string` can concatenate flags ambiguously.
- **Study notes:** Track where quirks are consumed (notably roaming/handshake paths) before adding new flags.

## `sources/base-system/iwd/src/vendor_quirks.h`
- **Purpose:** Defines `struct vendor_quirk` bitfields and export APIs.
- **Important symbols/config:** flags `ignore_bss_tm_candidates`, `replay_counter_mismatch`.
- **Dependencies:** stdint + bool.
- **Integration role:** Shared contract between parser/population sites and behavior consumers.
- **Risks:** bitfield growth requires careful backward compatibility and string/debug updates.
- **Study notes:** Ensure any new quirk has clear activation conditions and bounded scope in consumers.

## `sources/base-system/iwd/src/watchlist.c`
- **Purpose:** Generic observer list management with safe removal during notification.
- **Important symbols/config:** `watchlist_init/add/link/remove/destroy`, stale marking (`id=0`), `pending_destroy`, `__watchlist_prune_stale`.
- **Dependencies:** ELL queue and allocation utilities.
- **Integration role:** Core event mechanism reused throughout IWD (station events, SIM auth unregistration, etc.).
- **Risks:** ID counter increment (`next_id`) is simple and not wrap-guarded; misuse around notify/destroy ordering can leak assumptions.
- **Study notes:** Pair with macro behavior in `watchlist.h`; correctness depends on using notify macros rather than ad-hoc iteration.

## `sources/base-system/iwd/src/watchlist.h`
- **Purpose:** Watchlist data structures and notification macros.
- **Important symbols/config:** `struct watchlist{...}`, `WATCHLIST_NOTIFY*` macros handling `in_notify`, stale pruning, deferred destroy.
- **Dependencies:** relies on ELL queue entry API and `watchlist.c` semantics.
- **Integration role:** Provides standardized callback fan-out pattern with safe mutation during iteration.
- **Risks:** macro-based control flow can hide complexity; callbacks that recursively trigger same list operations must respect deferred-destroy model.
- **Study notes:** When debugging event behavior, inspect macro expansion order and `pending_destroy/stale_items` transitions.

