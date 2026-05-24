# Research: sources/base-system/iwd/src/auth-proto.h

Source group: `group-003458-389333fb29e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/src/80-iwd.link`
- **Purpose:** systemd `.link` rule for WLAN interfaces.
- **Important config:** `[Match] Type=wlan`; `[Link] NamePolicy=keep kernel` preserves kernel-provided names instead of predictable renaming.
- **Dependencies:** systemd-udevd link processing.
- **Integration role:** affects interface naming seen by IWD/netdev paths.
- **Risks:** if deployment expects renamed interfaces, this policy can conflict.
- **Study notes:** tiny but operationally important for stable interface identity.

### `sources/base-system/iwd/src/adhoc.c`
- **Purpose:** IWD module implementing IBSS/ad-hoc mode control via D-Bus (`Start`, `StartOpen`, `Stop`) and peer tracking.
- **Important symbols/config:** `struct adhoc_state`, `struct sta_state`; RSN setup via `adhoc_set_rsn_info`; per-peer dual handshake (`hs_auth` + `hs_sta`); properties `Started` and `ConnectedPeers`.
- **Dependencies:** `netdev`, `wiphy`, `nl80211`, `eapol`, `handshake`, `crypto`, `ie`, `dbus`, `rtnl`.
- **Integration role:** attaches `IWD_ADHOC_INTERFACE` to eligible netdevs through netdev watch and handles MLME station events.
- **Risks:** async teardown complexity (pending D-Bus replies, outstanding GTK/key queries); open vs secured path branching; GTK lifecycle assumptions tied to kernel behavior.
- **Study notes:** compare GTK logic with `ap.c` (very similar key add/set/get flow), and trace handshake-failure paths to ensure no double-free/state leaks.

### `sources/base-system/iwd/src/agent.c`
- **Purpose:** agent manager for user credential prompts over D-Bus (passphrase, username/password, private-key passphrase).
- **Important symbols/config:** `struct agent`, `struct agent_request`, `next_request_id`, request queueing, timeout (`agent_timeout_input_request()` default 120s), cancel reasons mapped to `Cancel(reason)`.
- **Dependencies:** `ell` D-Bus/timeouts/queues, `netconfig` agent registration helpers.
- **Integration role:** central broker between IWD core flows and external UI/agent processes registered on `IWD_AGENT_MANAGER_INTERFACE`.
- **Risks:** `agent->timeout_secs` is per-agent (not per-request), so queued mixed-timeout requests would interfere (currently all use same timeout); lifecycle is async-heavy (disconnect, cancel, pending trigger ownership).
- **Study notes:** request finalization order is critical (`agent_finalize_pending`); verify cancel paths for in-flight vs queued request behavior.

### `sources/base-system/iwd/src/agent.h`
- **Purpose:** public API for credential agent requests/cancellation.
- **Important symbols/config:** `enum agent_result`, callback typedefs, request functions (`agent_request_*`), `agent_request_cancel`.
- **Dependencies:** requires `struct l_dbus_message` types from ELL users.
- **Integration role:** used by authentication/network flows to request user secrets without embedding UI logic.
- **Risks:** callback contracts require careful trigger message ownership handling.
- **Study notes:** pair this header with `agent.c` comments on trigger-reference semantics.

### `sources/base-system/iwd/src/anqp.c`
- **Purpose:** sends ANQP/GAS requests and parses immediate GAS initial responses.
- **Important symbols/config:** `struct anqp_request`, randomized dialog token, `anqp_build_frame`, `anqp_response_frame_event`, timeout callback mapping to `ANQP_TIMEOUT`/`ANQP_FAILED`.
- **Dependencies:** `frame-xchg`, `mpdu`, `scan_bss`, ANQP/IE constants.
- **Integration role:** active query path for Hotspot 2.0 / interworking information retrieval.
- **Risks:** parser intentionally ignores malformed frames without completing exchange (waits for timeout); correctness depends on strict body-length checks and token match.
- **Study notes:** verify behavior for GAS comeback (not handled here); this implementation expects response in initial frame (`delay == 0`).

### `sources/base-system/iwd/src/anqp.h`
- **Purpose:** ANQP request API and result/callback contract.
- **Important symbols/config:** `enum anqp_result`, `anqp_request`, `anqp_cancel`.
- **Dependencies:** `scan_bss` and integer types.
- **Integration role:** consumed by higher-level roaming/interworking logic.
- **Risks:** callers must handle async completion and destroy callback discipline.
- **Study notes:** simple interface; semantics are fully defined by `anqp.c`.

### `sources/base-system/iwd/src/anqputil.c`
- **Purpose:** utility parsers/iterators for ANQP and HS2.0 vendor-specific payloads.
- **Important symbols/config:** `anqp_iter_*`, `anqp_iter_is_hs20`, `anqp_parse_nai_realms`, `anqp_hs20_parse_osu_provider_nai`.
- **Dependencies:** IE constants, Wi-Fi Alliance OUI (`wifi_alliance_oui`), UTF-8 validation.
- **Integration role:** shared decoding helpers for consumers of ANQP response blobs.
- **Risks:** `anqp_hs20_parse_osu_provider_nai` uses a static buffer (`nai[256]`) -> non-reentrant/thread-unsafe; parser accepts some malformed-encoding cases with warnings.
- **Study notes:** iterator boundary checks are strict; inspect `realm_len`/method-list handling comments for parsing rationale.

### `sources/base-system/iwd/src/anqputil.h`
- **Purpose:** ANQP constants and parser helper declarations.
- **Important symbols/config:** element enums (`anqp_element`, `anqp_hs20_element`, auth parameter types), `struct anqp_iter`.
- **Dependencies:** stdint/bool; consumed widely by ANQP-capable modules.
- **Integration role:** canonical IDs for ANQP element dispatch.
- **Risks:** contains typo `ANQP_HS20_ICON_REQUST` (name typo only, value still explicit).
- **Study notes:** good reference sheet for element IDs when reading higher-level ANQP consumers.

### `sources/base-system/iwd/src/ap.c`
- **Purpose:** full AP mode implementation: start/stop AP, management-frame handling, RSN/WSC handshakes, station lifecycle, D-Bus API, optional IPv4 DHCP service.
- **Important symbols/config:** `struct ap_state`, `struct sta_state`; `ap_start/ap_shutdown/ap_free`; frame watchers for auth/assoc/probe/deauth/disassoc; beacon/IE builders; GTK management; rekey timer; WSC PBC logic; AP D-Bus methods (`Start`, `Stop`, `StartProfile`, `Scan`, `GetOrderedNetworks`).
- **Dependencies:** extensive: `nl80211`, `netdev`, `wiphy`, `frame-xchg`, `eapol/handshake`, `wsc/eap-wsc`, `scan`, `dbus`, `rtnl`, `dhcp server`, `ip-pool`, `storage`, `diagnostic`, `band`, `common`.
- **Integration role:** core AP subsystem module (`IWD_MODULE(ap, ...)`) exposing `IWD_AP_INTERFACE` + diagnostic interface and coordinating kernel/userland AP behavior.
- **Risks:** very high async/state complexity (netlink callbacks, frame exchanges, D-Bus pending, deferred frees via `in_event/free_pending`); security-sensitive paths (key setup/rekey/WSC enrollment); many config-conditional branches (HT, offload support, netconfig).
- **Study notes:** read in slices: (1) startup/config loading, (2) mgmt frame state machine, (3) key/handshake flow, (4) D-Bus layer. Track ownership of `ap` across callbacks carefully.

### `sources/base-system/iwd/src/ap.h`
- **Purpose:** AP subsystem public contract and event model.
- **Important symbols/config:** `enum ap_event_type`, event payload structs, `struct ap_ops` extension hooks for extra IEs, lifecycle APIs (`ap_start`, `ap_shutdown`, `ap_free`), control helpers (`ap_station_disconnect`, `ap_push_button`, `ap_update_beacon`).
- **Dependencies:** netdev/mmpdu types from other headers.
- **Integration role:** allows higher-level components to host AP mode and receive AP events.
- **Risks:** callers must obey ownership/lifecycle semantics during stop/free and event callbacks.
- **Study notes:** `ap_ops` IE hooks are key extension point for feature layering.

### `sources/base-system/iwd/src/auth-proto.h`
- **Purpose:** interface abstraction for authentication protocol drivers/state machines.
- **Important symbols/config:** `struct auth_proto` function pointers (`start`, `rx_authenticate`, `rx_associate`, `rx_oci`, timeout handlers), standardized return-code semantics in comments.
- **Dependencies:** errno codes; frame byte buffers.
- **Integration role:** unifies behavior across different auth protocol implementations.
- **Risks:** contract relies on precise error-code meaning; misclassification can alter state transitions.
- **Study notes:** inline wrappers provide safe defaults (`-ENOTSUP` / `false`), reducing null-check noise in callers.

### `sources/base-system/iwd/src/backtrace.c`
- **Purpose:** optional crash backtrace logging (`HAVE_BACKTRACE`) using `backtrace()` + external `addr2line`.
- **Important symbols/config:** `__iwd_backtrace_init`, `__iwd_backtrace_print`; installs signal handlers (SIGBUS/ILL/FPE/SEGV/ABRT/PIPE).
- **Dependencies:** glibc backtrace, `dladdr`, pipes/fork/exec, `/proc/self/exe`, ELL logging.
- **Integration role:** debugging aid for fatal signals in daemon runtime.
- **Risks:** signal-handler path uses non-async-signal-safe operations (logging, malloc-adjacent libc internals indirectly); best-effort diagnostic, not hardened crash handler.
- **Study notes:** child `execlp("addr2line", "-C", "-f", "-e", program_exec, NULL)` is unusual argv form but intentional for resolved symbols.

### `sources/base-system/iwd/src/backtrace.h`
- **Purpose:** conditional declarations for backtrace helpers.
- **Important symbols/config:** declarations guarded by `#ifdef HAVE_BACKTRACE`.
- **Dependencies:** build-time feature macro.
- **Integration role:** keeps call sites build-portable when backtrace support is disabled.
- **Risks:** none beyond feature-flag mismatch.
- **Study notes:** minimal header.

### `sources/base-system/iwd/src/band.c`
- **Purpose:** radio-band utilities: channel/frequency conversions, operating-class/OCI validation, and PHY rate estimation (non-HT/HT/VHT/HE).
- **Important symbols/config:** `band_estimate_*_rate`, `band_ofdm_rate`, HE/VHT/HT rate tables and RSSI thresholds, Annex E operating-class tables, `oci_verify/oci_from_chandef`, `band_freq_to_ht_chandef`.
- **Dependencies:** `band.h`, `netdev` iftype constants, ELL helpers.
- **Integration role:** shared math/standards logic used by scan/roam/AP/channel-security decisions.
- **Risks:** many spec assumptions/heuristics (RSSI thresholds from non-normative sources, SGI assumptions, fallback country/opclass mapping); subtle regulatory correctness issues possible.
- **Study notes:** this file is both standards mapping and heuristic estimator; treat estimator outputs as preference signals, not guaranteed throughput.

### `sources/base-system/iwd/src/band.h`
- **Purpose:** public data structures/enums/APIs for band and channel definitions.
- **Important symbols/config:** `enum band_freq`, `enum band_chandef_width`, `struct band`, `struct band_chandef`, `struct band_freq_attrs`, rate-estimation and OCI conversion APIs.
- **Dependencies:** basic integer types; consumed across multiple modules.
- **Integration role:** foundational contract for PHY/capability and channelization handling.
- **Risks:** API consumers must respect units (Hz, Mbps-derived bps, channel numbers) and width semantics.
- **Study notes:** `band_freq_attrs` bitfields encode regulatory/channel constraints used by AP/channel selection.

### `sources/base-system/iwd/src/blacklist.c`
- **Purpose:** in-memory timed blacklist for BSS entries, supporting different reasons and exponential-style timeout growth.
- **Important symbols/config:** config knobs `[Blacklist] InitialTimeout`, `InitialAccessPointBusyTimeout`, `Multiplier`, `MaximumTimeout`; `blacklist_add_bss`, prune-on-access model, reason severity handling.
- **Dependencies:** IWD config (`iwd_get_config`), ELL queue/time utilities.
- **Integration role:** used by connect/roam logic to avoid repeatedly bad or busy APs.
- **Risks:** non-persistent (resets on restart); timeout growth is based on original `added_time`/window math, so behavior may be non-intuitive; deprecated key support adds config ambiguity.
- **Study notes:** reason ordering matters (`CONNECT_FAILED` vs `AP_BUSY`) because “more severe” is inferred by enum ordinal comparison.

### `sources/base-system/iwd/src/blacklist.h`
- **Purpose:** blacklist reason enum and API declarations.
- **Important symbols/config:** `BLACKLIST_REASON_CONNECT_FAILED`, `BLACKLIST_REASON_AP_BUSY`; add/query/remove functions.
- **Dependencies:** stdint-sized MAC pointer usage.
- **Integration role:** policy hook surface for connection-management components.
- **Risks:** semantic coupling to enum ordering in `blacklist.c`.
- **Study notes:** comments clearly distinguish autoconnect suppression vs roam-avoidance semantics.

### `sources/base-system/iwd/src/common.c`
- **Purpose:** shared security-type conversions and derivation from RSN/capability data.
- **Important symbols/config:** `security_to_str`, `security_from_str`, `security_determine`; AKM classification macros (`AKM_IS_PSK`, `AKM_IS_8021X`).
- **Dependencies:** `ie.h` RSN AKM constants.
- **Integration role:** normalizes security labeling for scans/network objects/AP listings.
- **Risks:** classification is AKM-driven and simplified; mixed/edge AKM combinations may collapse to one category.
- **Study notes:** OWE is explicitly mapped to `SECURITY_NONE` despite RSN presence, matching user-visible “open-like” semantics.

### `sources/base-system/iwd/src/common.h`
- **Purpose:** declarations for security enum and helper functions.
- **Important symbols/config:** `enum security` and `security_*` prototypes.
- **Dependencies:** `ie_rsn_info` forward declaration.
- **Integration role:** lightweight shared header used across scan/network/AP code paths.
- **Risks:** none significant.
- **Study notes:** acts as canonical source of user-facing security class vocabulary.

