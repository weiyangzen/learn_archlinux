# Research: sources/base-system/systemd/src/libsystemd-network/sd-ndisc-router-solicit.c

Source group: `group-008690-0cef067f2fd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/libsystemd-network/sd-dns-resolver.c`
- **Purpose:** lifecycle helpers and parsers for `sd_dns_resolver`, plus DNR (DHCP/RA encrypted-DNS resolver metadata) conversion utilities.
- **Important symbols/config:** `sd_dns_resolver_done/unref`, getters (`*_get_*`), `dnr_parse_svc_params()`, `dns_resolvers_to_dot_addrs()/..._strv()`, `siphash24_compress_resolver()`.
- **Dependencies:** DNS option constants/types (`dns-packet.h`, `dns-resolver-internal.h`), memory/string utils, siphash, address helpers.
- **Integration role:** normalizes resolver records from network provisioning into transport flags/port/path and exports DoT-compatible address lists.
- **Risks:** strict RFC validation returns `-EBADMSG` often; `dnr_parse_svc_params()` returns `0` for “no useful transport” (not hard error), so callers must treat `0` distinctly from negative errors; getter APIs allocate copies for address arrays and shift ownership to caller.
- **Study notes:** ALPN parsing is key path for DoH/DoT/DoQ support; DoH path charset check is permissive but template semantics are not fully validated.

### FILE: `sources/base-system/systemd/src/libsystemd-network/sd-ipv4acd.c`
- **Purpose:** event-driven IPv4 Address Conflict Detection (RFC 5227-style probing/announcement/defense state machine).
- **Important symbols/config:** state enum `IPv4ACDState`, timing constants (`PROBE_*`, `ANNOUNCE_*`, `MAX_CONFLICTS`, defend/rate-limit windows), `sd_ipv4acd_start/stop`, `ipv4acd_on_timeout`, `ipv4acd_on_packet`, `ipv4acd_arp_conflict`.
- **Dependencies:** ARP helpers (`arp_send_probe/announcement`, `arp_update_filter`, raw bind), `sd_event`, interface/name/address validation utilities.
- **Integration role:** foundational conflict engine used directly and by higher-level link-local allocator (`sd_ipv4ll`).
- **Risks:** behavior is timer-sensitive and scaled by `time_unit_usec`; reset paths close FD and disable sources aggressively (good safety, but misordered user calls can trigger `-EBUSY`/state resets); conflict defense window can force relinquish after repeated rapid conflicts.
- **Study notes:** state transitions are explicit/logged; `set_address`/`set_mac` while running dynamically update ARP filter and may restart probing logic.

### FILE: `sources/base-system/systemd/src/libsystemd-network/sd-ipv4ll.c`
- **Purpose:** IPv4 link-local allocator built on `sd_ipv4acd`; selects, claims, and maintains 169.254/16 addresses.
- **Important symbols/config:** `ipv4ll_pick_address()`, seed struct (`value`, `generation`), hash keys `PICK_HASH_KEY`/`MAC_HASH_KEY`, ACD callback bridge `ipv4ll_on_acd`.
- **Dependencies:** `sd_ipv4acd`, siphash, endian/address utils.
- **Integration role:** wraps ACD with deterministic pseudo-random address selection and conflict retry policy.
- **Risks:** deterministic seed behavior means collisions can recur unless generation advances/reset strategy is understood; conflict handling differs pre-bind (auto-restart) vs post-bind (emit conflict to caller).
- **Study notes:** rejects reserved first/last /24 blocks inside 169.254/16; explicit `set_address_seed()` allows reproducible test/control behavior.

### FILE: `sources/base-system/systemd/src/libsystemd-network/sd-lldp-rx.c`
- **Purpose:** LLDP receiver maintaining neighbor table with TTL expiry and client callbacks.
- **Important symbols/config:** neighbor maps/queues (`neighbor_by_id`, `neighbor_by_expiry`), `lldp_rx_add_neighbor`, `lldp_rx_make_space`, `lldp_rx_keep_neighbor`, timer restart logic.
- **Dependencies:** LLDP parser objects (`sd_lldp_neighbor`), `hashmap`, `prioq`, raw LLDP socket bind, `sd_event`.
- **Integration role:** feeds higher layers with add/update/remove/refresh neighbor events and queryable neighbor snapshots/JSON.
- **Risks:** TTL and cap/filter decisions can silently drop data; eviction when `neighbors_max` is reached can remove valid entries; JSON build iterates hashmap (ordering not guaranteed).
- **Study notes:** updates with identical content trigger `REFRESHED` not `UPDATED`; stable ordering is only applied in `sd_lldp_rx_get_neighbors()` via sort.

### FILE: `sources/base-system/systemd/src/libsystemd-network/sd-lldp-tx.c`
- **Purpose:** LLDP transmitter building TLV packets and scheduling periodic sends with jitter/fast-start behavior.
- **Important symbols/config:** interval constants (`LLDP_TX_INTERVAL_USEC`, jitter, `LLDP_FAST_TX_INIT`, `LLDP_TX_TTL`), packet builders (`packet_append_*`, `lldp_tx_create_packet`), send path `lldp_tx_send_packet`.
- **Dependencies:** hostname/machine-id utilities, URL validator, raw AF_PACKET socket sending, JSON describe API.
- **Integration role:** publishes local interface/system metadata (IDs, names, caps, optional MUD URL/VLAN TLV) to LAN peers.
- **Risks:** requires valid ifindex/mode/hwaddr before start; malformed/oversized custom strings are rejected; per-send socket creation has runtime overhead and possible transient send failures.
- **Study notes:** machine ID exposure is controlled by `SYSTEMD_LLDP_SEND_MACHINE_ID`; otherwise uses app-specific machine-id derivation.

### FILE: `sources/base-system/systemd/src/libsystemd-network/sd-ndisc-neighbor.c`
- **Purpose:** parse/accessor wrapper for ICMPv6 Neighbor Advertisement messages.
- **Important symbols/config:** `ndisc_neighbor_parse`, flag accessors (`is_router/solicited/override`), target/sender/mac getters.
- **Dependencies:** ICMP6 packet wrapper, NDisc option parser/set, IPv6 address validators.
- **Integration role:** typed message object handed to NDisc client callbacks.
- **Risks:** unsolicited NA target-address checks are strict and may discard unusual packets; if target missing/null getter falls back to sender for safety.
- **Study notes:** options are parsed into a set and queried by type (`TARGET_LL_ADDRESS`).

### FILE: `sources/base-system/systemd/src/libsystemd-network/sd-ndisc-redirect.c`
- **Purpose:** parse/accessor wrapper for ICMPv6 Redirect messages.
- **Important symbols/config:** `ndisc_redirect_parse`, getters for sender/target/destination MAC and redirected header option.
- **Dependencies:** ICMP6 packet layer, NDisc options, IPv6 address checks.
- **Integration role:** exposes validated redirect data to higher-level NDisc event consumers.
- **Risks:** strict RFC checks drop packets with multicast/null destination or invalid target relation; redirected header may be absent (`-ENODATA`).
- **Study notes:** sender address can be overridden via setter (useful for synthetic/test flows).

### FILE: `sources/base-system/systemd/src/libsystemd-network/sd-ndisc-router-solicit.c`
- **Purpose:** parse/accessor wrapper for Router Solicitation packets (primarily for radv responder path).
- **Important symbols/config:** `ndisc_router_solicit_parse`, sender address/MAC getters.
- **Dependencies:** ICMP6 packet parser, NDisc options, radv logging hooks.
- **Integration role:** validates RS before solicited RA response logic in `sd-radv`.
- **Risks:** rejects RS containing source LL option when sender IP is unspecified (RFC compliance), which may drop non-compliant peers.
- **Study notes:** minimal state object; most policy lives in caller (`sd-radv.c`).

### FILE: `sources/base-system/systemd/src/libsystemd-network/sd-ndisc-router.c`
- **Purpose:** parse/accessor/iterator API for Router Advertisement content and options.
- **Important symbols/config:** `ndisc_router_parse`, lifetime/preference/flag getters, option iterator (`option_rewind/next`), typed option getters via `DEFINE_GETTER`, timestamp conversion helpers.
- **Dependencies:** ICMP6 packet timestamps, NDisc option model, set iteration, string tables.
- **Integration role:** central RA data model consumed by network configuration logic (prefixes, routes, RDNSS, DNSSL, PREF64, encrypted DNS).
- **Risks:** option iteration is set-backed (not deterministic order); callers must handle `-EMEDIUMTYPE`/`-ENODATA`; reserved preference value normalized to medium.
- **Study notes:** `sd_ndisc_router_get_flags()` merges base RA flags with Flags Extension option.

### FILE: `sources/base-system/systemd/src/libsystemd-network/sd-ndisc.c`
- **Purpose:** IPv6 NDisc client engine for receiving RA/NA/Redirect and sending Router Solicitations with timers.
- **Important symbols/config:** event enum/callback dispatch, `sd_ndisc_start/stop`, `ndisc_recv`, handlers (`ndisc_handle_router/neighbor/redirect`), RS timeout logic (`ndisc_timeout`, `ndisc_timeout_no_ra`).
- **Dependencies:** ICMP6 bind/receive/send helpers, NDisc message wrappers, `sd_event`, randomization utilities.
- **Integration role:** main host-side IPv6 discovery component; multiplexes incoming ICMPv6 control messages into typed callbacks.
- **Risks:** strict source checks drop null-source/self-originated packets; retransmit backoff and timeout-no-RA behavior can affect boot/network bring-up timing; potential error-handling oddity: attach-event default-event failure path returns `0` instead of error.
- **Study notes:** disables solicitation timers immediately after a valid RA; NA/Redirect are still delivered through same socket path.

### FILE: `sources/base-system/systemd/src/libsystemd-network/sd-radv.c`
- **Purpose:** IPv6 Router Advertisement daemon, including unsolicited periodic RA and solicited replies to RS.
- **Important symbols/config:** `sd_radv_start/stop/send`, `radv_send_router`, timer scheduling bounds per RFC, RA header setters, option management APIs (`add_prefix`, `add_route`, `add_rdnss`, etc.).
- **Dependencies:** ICMP6 bind/send/receive, NDisc option encoding, `sd_event`, random scheduling.
- **Integration role:** router-side counterpart to NDisc client, advertising prefixes/routes/DNS and related policy.
- **Risks:** configuration validity is partly runtime-asserted (lifetime bounds); transient send errors are logged and retried (good resilience, but repeated failure may hide persistent misconfig); attach-event has same suspicious `return 0` on `sd_event_default()` failure path.
- **Study notes:** stop path emits final lifetime=0 RA per RFC guidance; prefix conflict detection prevents overlapping contradictory prefix entries.

### FILE: `sources/base-system/systemd/src/libsystemd-network/test-acd.c`
- **Purpose:** manual/integration test binary for IPv4 ACD behavior on a real interface.
- **Important symbols/config:** `client_run`, event callback `acd_handler`, uses rtnetlink query for ifindex/MAC.
- **Dependencies:** `sd_ipv4acd`, `sd_event`, `sd_netlink`, address parsing/logging test helpers.
- **Integration role:** smoke-test harness outside unit-style fake sockets.
- **Risks:** requires real interface + privileges/network conditions; not deterministic in CI-like isolated environments.
- **Study notes:** callback only logs state events; no assert-heavy protocol validation here.

### FILE: `sources/base-system/systemd/src/libsystemd-network/test-dhcp-client-id.c`
- **Purpose:** unit test for DHCP client-id compare/hash consistency.
- **Important symbols/config:** `client_id_hash_helper`, `TEST(client_id_hash)`.
- **Dependencies:** internal client-id hashing/comparison, siphash test key, test framework.
- **Integration role:** guards hash-map key semantics for DHCP client-id structures.
- **Risks:** narrow scope (mostly equality/size/data-change checks); does not fuzz malformed lengths.
- **Study notes:** verifies compare and hash stay aligned under size/value mutations.

### FILE: `sources/base-system/systemd/src/libsystemd-network/test-dhcp-client.c`
- **Purpose:** comprehensive state-machine test harness for DHCPv4 client using fake server over socketpair.
- **Important symbols/config:** `setup()`, request/reply builders/parsers, many scenario tests (`basic`, `anonymize`, `rapid_commit`, `init_reboot`, `ipv6_only`, `discover_attempt`).
- **Dependencies:** `sd_dhcp_client`, `sd_dhcp_message`, lease parsing, timer/event sources, TLV/iovec helpers.
- **Integration role:** regression coverage for client behavior across handshake modes, renew/rebind/release, decline, option sets, IPv6-only preferred interactions.
- **Risks:** static counters inside handlers create tight coupling to exact event ordering; fragile if timing/state transitions change; tests rely on internal fields/timeouts.
- **Study notes:** excellent protocol-path coverage including anonymization and advanced options; includes synthetic timer acceleration hooks.

### FILE: `sources/base-system/systemd/src/libsystemd-network/test-dhcp-duid.c`
- **Purpose:** validates IAID derivation/endian behavior for DHCP identifier logic.
- **Important symbols/config:** `dhcp_identifier_set_iaid` test with legacy/new byte-order flags.
- **Dependencies:** dhcp-duid internals, endian macros, hwaddr utilities.
- **Integration role:** prevents regressions in stable client identity generation across architectures.
- **Risks:** single fixture/value; limited collision/property coverage.
- **Study notes:** explicitly checks little/big-endian expectations and legacy compatibility.

### FILE: `sources/base-system/systemd/src/libsystemd-network/test-dhcp-message.c`
- **Purpose:** deep unit tests for DHCP message option append/parse/build/json/send/dump paths.
- **Important symbols/config:** many `verify_*` helpers, `TEST(dhcp_message)`, `TEST(domains)`, `TEST(dnr)`, `TEST(dump_vendor)`.
- **Dependencies:** DHCP message/route/protocol modules, DNS resolver parsing for DNR option, TLV/iovec/socket helpers, JSON APIs.
- **Integration role:** primary correctness net for option encoding/decoding edge cases and protocol serialization roundtrips.
- **Risks:** large monolithic test with many asserts; failures can be hard to localize; some checks depend on exact normalization/option merge semantics.
- **Study notes:** especially valuable for DNR parsing compliance and compressed-domain parser robustness (invalid pointer/loop/unterminated cases).

### FILE: `sources/base-system/systemd/src/libsystemd-network/test-dhcp-option.c`
- **Purpose:** low-level DHCP option parser/appender/removal tests over raw `DHCPMessage` buffers.
- **Important symbols/config:** `option_tests[]` vectors, callback `test_options_cb`, `test_option_set`, `test_option_removal`.
- **Dependencies:** `dhcp-option.h`, raw DHCP packet structs, test logging/assert helpers.
- **Integration role:** validates option traversal including overload into `file`/`sname`, padding/end handling, and append boundaries.
- **Risks:** handcrafted byte fixtures are easy to misread; callback logic depends on mutable global-like descriptor state and ordering assumptions.
- **Study notes:** good for parser boundary conditions (`-EINVAL`, malformed lengths, missing message type) and in-place option mutation behavior.

