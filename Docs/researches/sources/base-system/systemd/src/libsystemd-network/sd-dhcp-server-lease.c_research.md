# Research: sources/base-system/systemd/src/libsystemd-network/sd-dhcp-server-lease.c

Source group: `group-008689-969416b0960c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/libsystemd-network/network-common.c`
- **Purpose:** Shared low-level helpers for libsystemd-network: interface-name resolution, endian/time conversions, test-mode gate, timestamp extraction from socket control messages.
- **Important symbols/config:**
  - `get_ifname()` lazily fills `char **ifname` from ifindex.
  - `*_sec_to_usec` / `*_msec_to_usec` and reverse `usec_to_be*` map protocol fields with `UINT*_MAX` as optional infinity sentinel.
  - `time_span_to_stamp()` keeps `0` span as immediate-expire (`0`) instead of `base`.
  - `network_test_mode_enabled()` caches parsed `SYSTEMD_NETWORK_TEST_MODE`.
  - `triple_timestamp_from_cmsg()` prefers `SCM_TIMESTAMP`, falls back to current time.
- **Dependencies:** `format-ifname`, `unaligned`, `socket-util` cmsg helpers, `env-util`, `time-util`.
- **Integration role:** Used across DHCPv4/v6, RA, and lease code for protocol-safe time conversions and event timestamping.
- **Risks:** Conversion boundaries are subtle (`UINT32_MAX-1` finite cap); cached env var is process-lifetime (runtime env changes ignored after first call).
- **Study notes:** Track all callers that pass `max_as_infinity=true`; this affects lease expiry semantics.

### `sources/base-system/systemd/src/libsystemd-network/network-common.h`
- **Purpose:** Header surface for common network helpers and interface-scoped logging macros.
- **Important symbols/config:**
  - `log_interface_prefix_full_errno_zerook` / `_errno` macros auto-fetch ifname and standardize debug/error formatting.
  - Declares endian/usec conversion helpers, `network_test_mode_enabled()`, `triple_timestamp_from_cmsg()`.
  - `TRIPLE_TIMESTAMP_FROM_CMSG(mh)` convenience macro creates temporary destination object.
- **Dependencies:** `log-link.h`, `time-util.h`, `sparse-endian.h`, `sd-forward.h`.
- **Integration role:** Shared include for many DHCP/RA modules to keep logging and time handling consistent.
- **Risks:** Macro side effects/evaluation order need care when passing expressions.
- **Study notes:** Logging macros return negative errno value; callers often use directly in error returns.

### `sources/base-system/systemd/src/libsystemd-network/network-internal.c`
- **Purpose:** Serialization/deserialization helpers for IPv4/IPv6 address lists and DNR (Designated Resolver) arrays.
- **Important symbols/config:**
  - `serialize_in_addrs`/`deserialize_in_addrs`, `serialize_in6_addrs`/`deserialize_in6_addrs`.
  - `serialize_dnr()` converts resolver structs to dot-form strings.
  - `deserialize_dnr()` parses tokens into `sd_dns_resolver` entries, coalescing same `(family, auth_name)`.
  - New DNR entries default to `SD_DNS_ALPN_DOT`.
- **Dependencies:** `extract-word`, `in-addr-util`, `dns-resolver-internal`, `strv`, allocator helpers.
- **Integration role:** Persists/loads resolver and address lists in lease/config text formats.
- **Risks:** Invalid tokens are silently skipped for addr lists; DNR parser assumes DoT transport.
- **Study notes:** Coalescing logic is key: same auth domain accumulates multiple addresses under one resolver object.

### `sources/base-system/systemd/src/libsystemd-network/network-internal.h`
- **Purpose:** Internal API declarations for address and DNR (de)serialization utilities.
- **Important symbols/config:** Function prototypes for IPv4/IPv6 list serialization and DNR conversion.
- **Dependencies:** `sd-forward.h` types.
- **Integration role:** Consumed by lease/config code that stores or reloads network metadata.
- **Risks:** None in header itself; behavior risks are in implementation.
- **Study notes:** Keep this paired with `network-internal.c` when tracing lease file/string parsing.

### `sources/base-system/systemd/src/libsystemd-network/radv-internal.h`
- **Purpose:** Internal Router Advertisement (IPv6 ND) constants, state enum, and `sd_radv` struct layout.
- **Important symbols/config:**
  - RFC-derived min/max/default timers (`RADV_*`) for advert interval, lifetimes, delays, reachable/retransmit bounds.
  - `RAdvState` (`IDLE`, `ADVERTISING`).
  - `sd_radv` fields: interface identity, event objects, protocol params, option set, socket/event sources.
  - `log_radv*` macros wrap common interface logging.
- **Dependencies:** `network-common.h`, `time-util.h`, `sd-forward.h`.
- **Integration role:** Governs RA engine policy limits and runtime state container.
- **Risks:** Misconfigured lifetimes/timers can violate RFC bounds; many constants are protocol-critical.
- **Study notes:** Compare comments vs RFC errata note (MinRtrAdvInterval typo handling) to understand intentional divergence.

### `sources/base-system/systemd/src/libsystemd-network/sd-dhcp-client-id.c`
- **Purpose:** Manage DHCPv4 Client Identifier data model (set/get/raw/string/hash/JSON).
- **Important symbols/config:**
  - Setters/getters: `sd_dhcp_client_id_set*`, `get*`, `is_set`, `clear`.
  - Special IAID+DUID constructor (`type=255`) via `sd_dhcp_client_id_set_iaid_duid`.
  - `sd_dhcp_client_id_to_string()` human-readable formatting by type class.
  - Hash/compare helpers for hashmap keys; JSON dispatcher parses byte arrays.
- **Dependencies:** `dhcp-client-id-internal`, `unaligned`, `siphash24`, `json-util`, utf8/string helpers.
- **Integration role:** Shared identifier handling for DHCP client and server lease maps.
- **Risks:** Type-specific stringification is partial (DUID rendered generically); raw setter requires strict size validity.
- **Study notes:** `client_id_compare_func` uses length-aware `memcmp_nn`, so binary IDs are safely ordered.

### `sources/base-system/systemd/src/libsystemd-network/sd-dhcp-client.c`
- **Purpose:** Core DHCPv4 client state machine, configuration API, IO/event handling, retransmit/restart logic.
- **Important symbols/config:**
  - States transition via `client_set_state`; retries/timers in `client_timeout_resend`.
  - Backoff knobs: `MAX_REQUEST_ATTEMPTS`, reboot-specific limits, NAK restart delay clamp.
  - Lease lifecycle: parse message -> enter REQUESTING/BOUND -> arm T1/T2/expire timers.
  - Supports anonymize, rapid-commit, custom options, IAID+DUID synthesis, IPv6-only preferred behavior.
- **Dependencies:** internal DHCP parser/sender/lease modules, `sd-event`, socket/time/random utilities, network-common helpers.
- **Integration role:** Main DHCPv4 acquisition engine used by higher-level network management.
- **Risks:**
  - Callback reentrancy noted by FIXME (state callback may mutate/stop client mid-transition).
  - Complex state-dependent retry behavior can cause subtle regressions.
  - Raw vs UDP receive paths differ (checksum/auxdata handling).
- **Study notes:** Start tracing from `sd_dhcp_client_start()` -> `client_start_transaction` equivalents (`client_start_delayed`) -> `client_timeout_resend()`.

### `sources/base-system/systemd/src/libsystemd-network/sd-dhcp-duid.c`
- **Purpose:** Build/parse/format DHCP DUID and IAID values for DHCPv4/v6 identity.
- **Important symbols/config:**
  - DUID constructors: LLT, LL, EN, UUID, raw.
  - `sd_dhcp_duid_set_en()` derives stable hashed ID from machine-id; test mode uses fixed machine-id.
  - `dhcp_identifier_set_iaid()` hashes persistent interface name or MAC; preserves legacy byte-order mode when requested.
  - String table for DUID type labels.
- **Dependencies:** machine-id APIs, siphash, unaligned/endian helpers, network test mode.
- **Integration role:** Identity backbone for both DHCP clients; server-side matching indirectly via client IDs.
- **Risks:** IAID legacy byte-order compatibility is intentional but easy to misuse; DUID-EN test assertions rely on deterministic constants.
- **Study notes:** Distinguish `legacy_unstable_byteorder=true` callers (compat path) from fixed behavior.

### `sources/base-system/systemd/src/libsystemd-network/sd-dhcp-lease.c`
- **Purpose:** DHCPv4 lease object API plus message-to-lease parsing logic.
- **Important symbols/config:**
  - Public getters for address, routes, DNS/NTP/SIP, lifetime timestamps, 6rd, domains, captive portal, timezone.
  - `dhcp_lease_new_from_message()` enforces mandatory fields and fallback/default behavior.
  - Lifetime normalization: fallback lease lifetime, minimum 30s floor, T1/T2 sanity/defaulting.
  - Parses many options with “log and ignore” policy for non-fatal parse failures.
- **Dependencies:** DHCP option parsing, route parsing, dns resolver helpers, time utilities, network test mode for IPv6-only preferred minimum handling.
- **Integration role:** Central decoded lease representation consumed by DHCPv4 client and external API users.
- **Risks:** Many soft-fail paths can hide server misconfig; option interactions (rapid commit, BOOTP mode, fallback lifetime) alter behavior significantly.
- **Study notes:** For debugging renewal timing, inspect `timestamp + lifetime/t1/t2` getters and client-side fuzzing in `sd-dhcp-client.c`.

### `sources/base-system/systemd/src/libsystemd-network/sd-dhcp-relay.c`
- **Purpose:** Basic DHCP relay object lifecycle and configuration setters.
- **Important symbols/config:**
  - Allocation/refcount/free, running-state check.
  - Event loop attach/detach.
  - Server address/port, remote-id, server-identifier-override, extra options.
- **Dependencies:** `sd-event`, hashmap/prioq containers, iovec/TLV helpers.
- **Integration role:** Control-plane object for relay mode; actual forwarding logic is outside this file.
- **Risks:** Many setters require stopped state; misuse while running returns `-EBUSY`.
- **Study notes:** This file is scaffolding/state management; packet-path behavior likely lives in other relay internals.

### `sources/base-system/systemd/src/libsystemd-network/sd-dhcp-server-lease.c`
- **Purpose:** DHCP server lease bookkeeping (bound/static maps), JSON persistence/load, expiration cleanup.
- **Important symbols/config:**
  - Hash maps keyed by address and client-id with custom hash ops.
  - `dhcp_server_set_lease()` updates or creates bound lease from request.
  - Static lease management via `sd_dhcp_server_set_static_lease()`.
  - Save/load lease file with boot-id-aware time mapping (`ExpirationUSec` vs realtime).
- **Dependencies:** JSON dispatch/build, event clock APIs, filesystem/tempfile/rename helpers, DNS name validation.
- **Integration role:** Persistent lease state layer used by DHCP server engine across restarts.
- **Risks:**
  - Dual-map consistency must be preserved on updates/removals.
  - Boot-time vs realtime mapping errors could expire leases incorrectly after reboot.
  - Duplicate leases on load are silently ignored (`-EEXIST`).
- **Study notes:** Follow `dhcp_server_save_leases()` and `dhcp_server_load_leases()` as a pair; boot-id comparison drives expiration interpretation.

### `sources/base-system/systemd/src/libsystemd-network/sd-dhcp-server.c`
- **Purpose:** DHCPv4 server object lifecycle, pool configuration, runtime start/stop, and server option setters.
- **Important symbols/config:**
  - Pool math in `sd_dhcp_server_configure_pool()` validates subnet/broadcast exclusions and default offset/size.
  - Start path: update null server-option addresses -> setup IO -> load persisted leases.
  - Config APIs for lease times, rapid commit, IPv6-only preferred timeout, DNS/NTP/SIP etc., static lookup by hostname.
  - Lease-file path handling with safe path checks and directory fd rebinding.
- **Dependencies:** server request/lease modules, socket/event utilities, network-common test-mode gate.
- **Integration role:** Main DHCP server control surface used by networkd-style orchestrators.
- **Risks:** Pool boundary mistakes can hand out invalid/reserved addresses; some setters don’t enforce stopped state (intentional for certain fields).
- **Study notes:** `dhcp_server_address_is_in_pool()` and `dhcp_server_address_available()` are key to allocation correctness.

### `sources/base-system/systemd/src/libsystemd-network/sd-dhcp6-client.c`
- **Purpose:** DHCPv6 client state machine and API: solicitation/request/renew/rebind/info-request/release flows.
- **Important symbols/config:**
  - Identity setup (`client_ensure_iaid`, `client_ensure_duid`) before start.
  - Message builder includes ORO, elapsed time, DUID, IA options, optional FQDN/user/vendor/mud URL.
  - Retransmission logic follows DHCPv6 timers with randomized adjustments and state-specific bounds.
  - Receive path validates transaction ID and dispatches by state/message type.
- **Dependencies:** DHCPv6 option/lease/internal modules, event/socket/random/time utilities, network-common helpers.
- **Integration role:** Primary IPv6 address/prefix acquisition engine.
- **Risks:**
  - State transitions are strict; unexpected messages are ignored/logged, which can mask interop issues.
  - Release send failure intentionally ignored on stop (socket teardown proceeds).
  - Running-mode constraints on many setters; mis-ordering configuration causes `-EBUSY`.
- **Study notes:** Start with `sd_dhcp6_client_start()` then `client_start_transaction()` and `client_timeout_resend()` to understand full exchange.

### `sources/base-system/systemd/src/libsystemd-network/sd-dhcp6-lease.c`
- **Purpose:** DHCPv6 lease parse/store/access layer, including IA lifetimes, DNS/NTP/SIP/domain/DNR/vendor options.
- **Important symbols/config:**
  - `dhcp6_lease_parse_message()` parses options with per-option handlers and validation.
  - Lifetime derivation in `dhcp6_lease_set_lifetime()` computes effective T1/T2/valid across IA_NA/IA_PD data.
  - Timestamp-based getters convert relative lifetimes to absolute stamps using `time_span_to_stamp`.
  - Supports DNRv6 parsing with RFC9463 checks (reject multicast/localhost resolver addrs).
- **Dependencies:** DHCPv6 option parsing, DNS resolver internals, sets/strv/sort, network-common time conversion helpers.
- **Integration role:** Parsed lease artifact consumed by DHCPv6 client state machine and external getters.
- **Risks:**
  - Strict client-id/server-id and IA presence checks reject malformed but possibly partially usable replies.
  - Option parsing mixes hard-fail and soft-fail paths; behavior differs by option class.
  - Cached sorted vendor options must stay in sync with underlying set contents.
- **Study notes:** Focus on final validation block in `dhcp6_lease_parse_message()`; it determines accept/reject after per-option parsing.

