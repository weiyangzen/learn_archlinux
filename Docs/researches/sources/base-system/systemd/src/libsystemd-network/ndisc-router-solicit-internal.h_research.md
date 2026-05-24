# Research: sources/base-system/systemd/src/libsystemd-network/ndisc-router-solicit-internal.h

Source group: `group-008688-f82c86681b7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-server-request.c`
- **Purpose:** Parses incoming DHCPv4 client packets, normalizes them into `DHCPRequest`, dispatches by message type (`DISCOVER/REQUEST/DECLINE/RELEASE`), and wires receive socket events.
- **Important symbols/config:** `ensure_sane_request()`, `parse_request()`, `dhcp_server_handle_message()`, `dhcp_server_process_*()`, `dhcp_server_setup_io_event_source()`. Lease lifetime is clamped by `default_lease_time` and `max_lease_time`.
- **Dependencies:** DHCP option parser, lease map/hashmap APIs, `server_send_offer_or_ack()` / `server_send_nak_or_ignore()`, `sd-event`, socket helpers, timestamp helpers.
- **Integration role:** Core DHCP server ingress path between raw UDP datagram and lease/send logic; enforces RFC-state checks before ACK/NAK/OFFER.
- **Risks:** Some checks are intentionally loose (`INIT-REBOOT` TODO), `DECLINE` quarantine TODO not implemented, invalid packets are often silently ignored (good for robustness, harder for diagnosis).
- **Study notes:** Address selection uses stable siphash(client-id) offset into pool for pseudo-sticky assignment; rapid-commit is only honored on DISCOVER path.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-server-request.h`
- **Purpose:** Defines parsed request object (`DHCPRequest`) and ingress API.
- **Important symbols/config:** `DHCPRequest` fields split into received message, parsed options, derived/acquired data.
- **Dependencies:** DHCP protocol structs, client-id internals, lease type, timestamps.
- **Integration role:** Shared contract between request parser and send/lease modules.
- **Risks:** Holds raw pointers into option buffer (`agent_info_option`, request list), so lifetime must not exceed original message storage.
- **Study notes:** `dhcp_request_get_lifetime_timestamp()` is the key time projection helper for lease expiration math.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-server-send.c`
- **Purpose:** Builds and transmits DHCPv4 server replies (OFFER/ACK/NAK/FORCERENEW), including option assembly and delivery mode selection.
- **Important symbols/config:** `dhcp_server_send_message()` RFC 2131 routing logic (`giaddr`, `ciaddr`, broadcast flag, raw L2 unicast fallback), `server_send_offer_or_ack()`, `server_send_nak_or_ignore()`.
- **Dependencies:** DHCP option builder, packet/header builders, DNS name wire-format helpers, event-source socket FD, extra/vendor options containers.
- **Integration role:** Egress half paired with `dhcp-server-request.c`; converts `DHCPRequest + server config` into wire packets.
- **Risks:** Option-space pressure (`max_optlen`) may drop relay-agent option reinsertion when tight; raw-socket unicast path depends on valid hwaddr and interface state.
- **Study notes:** Correctly gates IPv6-Only Preferred (RFC 8925) on client PRL presence; static hostname emits option 12 or option 81 depending on label type.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-server-send.h`
- **Purpose:** Public internal prototypes for DHCPv4 server send helpers.
- **Important symbols/config:** `server_send_offer_or_ack()`, `server_send_nak_or_ignore()`.
- **Dependencies:** `DHCPRequest` and `sd_dhcp_server`.
- **Integration role:** Keeps request-handling module decoupled from packet-construction details.
- **Risks:** None beyond caller correctness (request must be prevalidated).

## `sources/base-system/systemd/src/libsystemd-network/dhcp6-client-internal.h`
- **Purpose:** Small internal API for DHCPv6 client state callback wiring/query.
- **Important symbols/config:** `dhcp6_client_set_state_callback()`, `dhcp6_client_get_state()`.
- **Dependencies:** `sd_dhcp6_client` core type.
- **Integration role:** Lets adjacent modules subscribe to internal state transitions.
- **Risks:** Callback/userdata lifecycle ownership is external.

## `sources/base-system/systemd/src/libsystemd-network/dhcp6-internal.h`
- **Purpose:** Main internal definition of `sd_dhcp6_client` and key network/send entry points.
- **Important symbols/config:** client FSM timers/sources, IA containers (`ia_na`, `ia_pd`), request options (`req_opts`, classes, FQDN, MUD URL), `rapid_commit`, `send_release`.
- **Dependencies:** event loop, device object, DUID/IA structs, ordered maps/sets, protocol/option modules.
- **Integration role:** Central state carrier across DHCPv6 TX/RX, timers, lease parsing, and callback signaling.
- **Risks:** Many mutable timers and state fields; invariants around IAID, retransmit logic, and lease replacement are subtle.
- **Study notes:** `request_ia` bitmask controls IA_NA/IA_PD behavior; separate `callback` and `state_callback` channels.

## `sources/base-system/systemd/src/libsystemd-network/dhcp6-lease-internal.h`
- **Purpose:** Internal DHCPv6 lease representation and mutator/parser API.
- **Important symbols/config:** identity fields (`clientid/serverid`), lifetimes (`t1/t2/valid`), IA pointers, DNS/NTP/SIP/domain/FQDN/captive portal/vendor storage.
- **Dependencies:** DHCPv6 option/protocol structs, resolver type, time helpers.
- **Integration role:** Output object consumed by higher-level network config after DHCPv6 reply parsing.
- **Risks:** Multiple dynamically allocated arrays/strv/sets; parser must avoid partial leaks and inconsistent iterators.
- **Study notes:** Iterator macros (`FOREACH_DHCP6_ADDRESS`, `FOREACH_DHCP6_PD_PREFIX`) indicate expected consumer traversal style.

## `sources/base-system/systemd/src/libsystemd-network/dhcp6-network.c`
- **Purpose:** DHCPv6 UDP socket bind/send primitives.
- **Important symbols/config:** bind to client port 546 on interface scope, send to server port 547.
- **Dependencies:** socket utils (`setsockopt_int`), protocol constants.
- **Integration role:** Thin platform I/O layer used by DHCPv6 client FSM.
- **Risks:** Assumes valid link-local/address setup and ifindex; minimal policy checks by design.

## `sources/base-system/systemd/src/libsystemd-network/dhcp6-option.c`
- **Purpose:** DHCPv6 option policy (`can_request`), encoding helpers, and robust parsers for generic/IA/specific option payloads.
- **Important symbols/config:** huge `dhcp6_option_can_request()` table, `dhcp6_option_append_*()`, `dhcp6_option_parse_ia()` and IA sub-option validators, vendor option object/ref/hash ops.
- **Dependencies:** DNS wire-format parsing, string/strv helpers, unaligned reads/writes, client logging.
- **Integration role:** Shared serialization/deserialization backbone for DHCPv6 client message build and reply interpretation.
- **Risks:** Large switch table can drift from IANA updates; parser deliberately tolerates many malformed sub-options (logs/ignores), which is robust but may mask peer bugs.
- **Study notes:** IA parsing distinguishes critical vs non-critical errors: allocation failures are fatal, many content issues are downgraded to ignore.

## `sources/base-system/systemd/src/libsystemd-network/dhcp6-option.h`
- **Purpose:** Declares DHCPv6 option wire/data structs and option parse/build APIs.
- **Important symbols/config:** `DHCP6Option`, `DHCP6IA`, `DHCP6Address`, IA header/address/prefix structs, `dhcp6_option_hash_ops`.
- **Dependencies:** list macros, endian helpers, client forward types.
- **Integration role:** Type contract between DHCPv6 parser, lease, and client modules.
- **Risks:** Packed-wire structs require careful alignment-safe access (handled by unaligned helpers in .c).

## `sources/base-system/systemd/src/libsystemd-network/dhcp6-protocol.c`
- **Purpose:** String tables for DHCPv6 state/message/status enums and status→errno mapping.
- **Important symbols/config:** `dhcp6_state_to_string()`, `dhcp6_message_type_to_string()`, `dhcp6_message_status_to_string()`, `dhcp6_message_status_to_errno()`.
- **Dependencies:** string-table macros.
- **Integration role:** Logging/user-visible diagnostics and limited semantic mapping.
- **Risks:** `status_to_errno` is intentionally sparse (most map to `-EINVAL`), so callers needing richer handling must inspect raw status.

## `sources/base-system/systemd/src/libsystemd-network/dhcp6-protocol.h`
- **Purpose:** DHCPv6 wire constants, timers, enums, and message struct definitions.
- **Important symbols/config:** ports 546/547, retransmit constants (`SOL/REQ/REN/REB`), `DHCP6MessageType`, `DHCP6Status`, FQDN flags.
- **Dependencies:** endian/time/common forward headers.
- **Integration role:** Canonical protocol constants used across DHCPv6 modules.
- **Risks:** Timer constants are policy defaults; behavior tuning elsewhere must remain consistent.

## `sources/base-system/systemd/src/libsystemd-network/dns-resolver-internal.h`
- **Purpose:** Internal representation for encrypted/designated DNS resolver metadata and conversion helpers.
- **Important symbols/config:** `sd_dns_resolver` fields (priority, auth name, addrs, transports, port, DoH path); parse/transform/free APIs.
- **Dependencies:** netlink addr union type, ALPN flags.
- **Integration role:** Consumed by NDisc encrypted-DNS option parsing/building and DNS config export.
- **Risks:** Resolver arrays require explicit cleanup (`sd_dns_resolver_done`, `dns_resolver_free_array`).

## `sources/base-system/systemd/src/libsystemd-network/fuzz-dhcp-client.c`
- **Purpose:** Fuzzer harness for DHCPv4 client parse + message JSON and binary roundtrip consistency.
- **Important symbols/config:** forces test mode, socketpair-backed fake socket, state pinned to `SELECTING`, validates `iovw_equal()` after parse/rebuild cycle.
- **Dependencies:** DHCP client internals, message serializer/deserializer, event loop.
- **Integration role:** Regression guard for parser robustness and serialization determinism.
- **Risks:** Uses internal state pokes (`client->xid/state`), so structural changes may require harness updates.

## `sources/base-system/systemd/src/libsystemd-network/fuzz-dhcp-relay.c`
- **Purpose:** Fuzzer harness for DHCP relay upstream/downstream message processors.
- **Important symbols/config:** configures relay, remote/circuit/VSS options, socketpair interfaces, calls both process paths on same input.
- **Dependencies:** relay internals, address parsing, event attachment.
- **Integration role:** Exercises packet transformation/validation code under malformed input.
- **Risks:** Broadly ignores return values from processors by design; only crash/UB detection focus.

## `sources/base-system/systemd/src/libsystemd-network/fuzz-dhcp-server.c`
- **Purpose:** Fuzzer harness for DHCP server message handling plus lease save/load path.
- **Important symbols/config:** seeds dynamic and static leases, starts server with socketpair fd, calls `dhcp_server_handle_message()`, then persistence cycle.
- **Dependencies:** server internals, hashmap, temp dir/file helpers.
- **Integration role:** Covers parser + lease allocation + persistence integration under arbitrary packets.
- **Risks:** Manual direct lease struct setup may miss future invariants unless updated.

## `sources/base-system/systemd/src/libsystemd-network/fuzz-dhcp6-client.c`
- **Purpose:** Fuzzer harness for DHCPv6 client state transitions and message handling.
- **Important symbols/config:** overrides `dhcp6_network_*` with test stubs, fuzzes INFORMATION-REQUEST/SOLICIT/REQUEST states, seeds optional request features (FQDN/MUD/classes/vendor opts).
- **Dependencies:** DHCPv6 client internals, event loop, option API.
- **Integration role:** Exercises client FSM and option build/parse behaviors with synthetic transport.
- **Risks:** State assertions encode expected transitions; protocol behavior changes can produce false positives until harness is adjusted.

## `sources/base-system/systemd/src/libsystemd-network/fuzz-dhcp6-client.options`
- **Purpose:** LibFuzzer configuration.
- **Important symbols/config:** `max_len = 65536`.
- **Integration role:** Caps input size for DHCPv6 harness.
- **Risks:** Large max length may still stress memory paths; intentional for coverage.

## `sources/base-system/systemd/src/libsystemd-network/fuzz-lldp-rx.c`
- **Purpose:** Fuzzer harness for LLDP receive path and JSON neighbor export.
- **Important symbols/config:** overrides raw-socket bind via socketpair, runs RX event, builds neighbor JSON, dumps variant.
- **Dependencies:** LLDP RX internals, JSON utilities.
- **Integration role:** Validates LLDP parser robustness and output formatting path.
- **Risks:** Input upper bound is moderate; deep semantic LLDP correctness is secondary to crash safety.

## `sources/base-system/systemd/src/libsystemd-network/fuzz-lldp-rx.options`
- **Purpose:** LibFuzzer configuration.
- **Important symbols/config:** `max_len = 2048`.
- **Integration role:** Keeps LLDP fuzz inputs bounded to typical frame-scale sizes.

## `sources/base-system/systemd/src/libsystemd-network/fuzz-ndisc-rs.c`
- **Purpose:** Fuzzer harness spanning `sd_ndisc`, `sd_radv`, and raw ICMPv6 packet/option parse-send-parse loop.
- **Important symbols/config:** three test paths (`test_with_sd_ndisc`, `test_with_sd_radv`, `test_with_icmp6_packet`), shared test fd plumbing.
- **Dependencies:** ICMPv6 test utility stubs, NDisc option parser, event loop.
- **Integration role:** Broad robustness check across RA/RS and low-level option handling.
- **Risks:** Complex fd ownership juggling; harness assumes certain close behavior from tested objects.

## `sources/base-system/systemd/src/libsystemd-network/fuzz-ndisc-rs.options`
- **Purpose:** LibFuzzer configuration.
- **Important symbols/config:** `max_len = 2048`.
- **Integration role:** Limits NDisc fuzz packet size.

## `sources/base-system/systemd/src/libsystemd-network/icmp6-packet.c`
- **Purpose:** Refcounted ICMPv6 packet object creation, receive, basic validation, metadata access (sender/timestamp/type).
- **Important symbols/config:** `icmp6_packet_receive()`, `icmp6_packet_verify()`, `ICMP6_MAX_NORMAL_PAYLOAD_SIZE` enforcement.
- **Dependencies:** lower-level `icmp6_receive()`, timestamp helpers, address checks.
- **Integration role:** Shared packet abstraction for NDisc/RAdv parsers.
- **Risks:** Strict full-size reads (`next_datagram_size_fd` then exact receive) means truncated/short reads are treated as errors.

## `sources/base-system/systemd/src/libsystemd-network/icmp6-packet.h`
- **Purpose:** ICMPv6 packet type definition and API declarations.
- **Important symbols/config:** flexible array storage, sender/ifindex/timestamp fields, getter/setter APIs.
- **Integration role:** Common interface between raw receive and protocol-specific handlers.

## `sources/base-system/systemd/src/libsystemd-network/icmp6-test-util.c`
- **Purpose:** Test stub implementations of ICMPv6 bind/send/receive.
- **Important symbols/config:** global `test_fd`, `test_ifindex`, deterministic dummy link-local sender, synthetic timestamp via `triple_timestamp_now()`.
- **Dependencies:** used by tests/fuzzers to avoid raw socket/network dependencies.
- **Integration role:** Enables deterministic user-space-only test execution.
- **Risks:** Simplified semantics can hide kernel-behavior differences.

## `sources/base-system/systemd/src/libsystemd-network/icmp6-test-util.h`
- **Purpose:** Exposes shared test globals for stubbed ICMPv6 transport.
- **Integration role:** Cross-file linkage for test harnesses.

## `sources/base-system/systemd/src/libsystemd-network/icmp6-util.c`
- **Purpose:** Real ICMPv6 socket bind/send/receive helpers with validation of hop-limit/source/interface/timestamp cmsgs.
- **Important symbols/config:** joins all-routers/all-nodes multicast per role, applies ICMP6 filter, enforces hoplimit 255, link-local/null source checks.
- **Dependencies:** socket helpers, address helpers, recvmsg cmsg parsing.
- **Integration role:** OS-facing transport layer for NDisc and router advertisement/solicitation logic.
- **Risks:** Security-sensitive validation path; incorrect cmsg handling could accept spoofed packets.
- **Study notes:** comment documents choosing `IPV6_MULTICAST_IF` over `IPV6_PKTINFO` based on empirical behavior.

## `sources/base-system/systemd/src/libsystemd-network/icmp6-util.h`
- **Purpose:** ICMPv6 transport API and multicast constants.
- **Important symbols/config:** `IN6_ADDR_ALL_ROUTERS_MULTICAST`, `IN6_ADDR_ALL_NODES_MULTICAST`, `icmp6_bind/send/receive`.
- **Integration role:** Public internal header for NDisc/RAdv networking.

## `sources/base-system/systemd/src/libsystemd-network/ip-util.c`
- **Purpose:** IPv4/UDP checksum, packet header construction, and packet verification utilities.
- **Important symbols/config:** one's-complement sum helpers, `udp_packet_build()`, `udp_packet_verify()`, strict length/protocol/checksum checks.
- **Dependencies:** iovec/iovec-wrapper helpers, log helpers, endian utilities.
- **Integration role:** Used when constructing/verifying DHCP packets with explicit IP/UDP headers.
- **Risks:** Manual checksum and odd-byte handling are correctness-critical; subtle bugs here affect interoperability.
- **Study notes:** verifier trusts UDP header payload length over trailing input bytes, intentionally tolerating garbage tail.

## `sources/base-system/systemd/src/libsystemd-network/ip-util.h`
- **Purpose:** Declarations and protocol size constants for `ip-util.c`.
- **Important symbols/config:** `IPV4_MIN_REASSEMBLY_SIZE`, `UDP_PAYLOAD_MAX_SIZE`, checksum/build/verify prototypes.
- **Integration role:** Shared low-level IPv4/UDP helper API.

## `sources/base-system/systemd/src/libsystemd-network/lldp-neighbor.c`
- **Purpose:** LLDP neighbor object lifecycle, parsing TLVs from Ethernet frames, canonical getters/string conversions, TTL scheduling, JSON export.
- **Important symbols/config:** hash/compare for `LLDPNeighborID`, `lldp_neighbor_parse()`, `lldp_neighbor_start_ttl()`, TLV iterator APIs, OUI-specific parsers (MUD URL, VLAN ID).
- **Dependencies:** LLDP RX internal containers (hashmap/prioq), escape/hex/address utilities, timestamp helpers, JSON builders.
- **Integration role:** Core semantic parser and data model consumed by LLDP receiver and user-facing API.
- **Risks:** Strict mandatory TLV checks reject malformed frames; duplicate TLVs can hard-fail packet. Parsing private TLVs must remain conservative.
- **Study notes:** String fields are escaped for safety; unknown ID subtypes fall back to hex rendering.

## `sources/base-system/systemd/src/libsystemd-network/lldp-neighbor.h`
- **Purpose:** LLDP neighbor/id structs, inline TLV accessors, and exported parser/helper declarations.
- **Important symbols/config:** `LLDP_NEIGHBOR_RAW`, `LLDP_NEIGHBOR_TLV_TYPE/LENGTH/DATA`.
- **Integration role:** Shared interface for LLDP RX core and API consumers.
- **Risks:** Inline accessors rely on valid `rindex` invariants maintained by parser/iterator functions.

## `sources/base-system/systemd/src/libsystemd-network/lldp-network.c`
- **Purpose:** Creates AF_PACKET LLDP raw socket with BPF prefilter and multicast memberships.
- **Important symbols/config:** BPF allows only destination `01:80:c2:00:00:{00,03,0e}` and `ETH_P_LLDP`.
- **Dependencies:** Linux packet socket APIs, socket util helpers.
- **Integration role:** Efficiently filters LLDP frames before they reach userspace parser.
- **Risks:** Linux-specific behavior; BPF or membership mistakes could miss valid frames or accept noise.

## `sources/base-system/systemd/src/libsystemd-network/lldp-network.h`
- **Purpose:** Declares LLDP raw socket bind helper.
- **Integration role:** Narrow network abstraction for LLDP RX module.

## `sources/base-system/systemd/src/libsystemd-network/lldp-rx-internal.h`
- **Purpose:** Internal state for LLDP receiver object.
- **Important symbols/config:** io/timer event sources, neighbor indexes (`Prioq` by expiry and `Hashmap` by ID), capability mask/address filter, callback.
- **Dependencies:** event loop, shared network-common logging macros.
- **Integration role:** Owner context for neighbor lifecycle and receive scheduling.

## `sources/base-system/systemd/src/libsystemd-network/meson.build`
- **Purpose:** Build graph for `libsystemd-network` sources, tests, and fuzz targets.
- **Important symbols/config:** `libsystemd_network_sources` list, static library target, `network_test_template`, `network_fuzz_template`, per-target source wiring.
- **Dependencies:** `libshared`, `userspace` deps, shared test/fuzz templates.
- **Integration role:** Declares how all analyzed modules are compiled and exercised.
- **Risks:** Source list drift can silently drop coverage if new files are not added.

## `sources/base-system/systemd/src/libsystemd-network/ndisc-internal.h`
- **Purpose:** Internal `sd_ndisc` object and constants for Router Solicitation behavior.
- **Important symbols/config:** solicitation interval/max/backoff constants, fd/event/timer fields, link-local/mac state, callback.
- **Dependencies:** event system, time utilities.
- **Integration role:** Core state carrier for IPv6 Neighbor Discovery client behavior.
- **Risks:** Timer coordination (`timeout_event_source`, `timeout_no_ra`) is central to correct RS/RA behavior.

## `sources/base-system/systemd/src/libsystemd-network/ndisc-neighbor-internal.h`
- **Purpose:** Internal model for parsed Neighbor Advertisement/Solicitation peer data.
- **Important symbols/config:** holds `ICMP6Packet`, flags, target address, parsed options set.
- **Integration role:** Parser output object used by NDisc event flow.

## `sources/base-system/systemd/src/libsystemd-network/ndisc-option.c`
- **Purpose:** Comprehensive parser/builder/store for ICMPv6 NDisc options (PI, RDNSS, DNSSL, MTU, route, PREF64, captive portal, encrypted DNS, etc.).
- **Important symbols/config:** `ndisc_parse_options()`, per-option `add/parse/build` functions, set hash/compare semantics, `MAX_OPTIONS` cap, `ndisc_send()` option serialization.
- **Dependencies:** ICMP6 packet APIs, DNS parser/encoder/resolver internals, address/mask helpers, set/siphash infra.
- **Integration role:** Shared option engine for both receiving RA/NA/redirect and sending RS/RA-like packets.
- **Risks:** High complexity and many RFC corner cases; parser intentionally logs-and-ignores many invalid options, which can hide sender problems. Encrypted DNS option parsing is particularly intricate.
- **Study notes:** `offset==0` convention means locally set/send path and allows overwrite; non-zero offset means received packet and duplicates become conflicts (`-EEXIST`).

## `sources/base-system/systemd/src/libsystemd-network/ndisc-option.h`
- **Purpose:** Type definitions and API surface for NDisc option subsystem.
- **Important symbols/config:** `sd_ndisc_option` tagged union, lifetime-bearing structs with `valid_until`, add/set helper inlines, PREF64 constants and PLC enum.
- **Dependencies:** DNS resolver type, ICMP6 packet type, time utilities.
- **Integration role:** Contract used by NDisc/RAdv parsers and senders.
- **Risks:** API exposes many option-specific setters; callers must match type-specific invariants (prefixlen, lifetime ranges, etc.).

## `sources/base-system/systemd/src/libsystemd-network/ndisc-redirect-internal.h`
- **Purpose:** Internal object for parsed ICMPv6 Redirect messages.
- **Important symbols/config:** stores target/destination addresses plus option set and raw packet ref.
- **Integration role:** Redirect-specific parse product used in NDisc callback paths.

## `sources/base-system/systemd/src/libsystemd-network/ndisc-router-internal.h`
- **Purpose:** Internal object for parsed Router Advertisement data and option iteration.
- **Important symbols/config:** header-derived fields (hop limit, flags, preference, lifetimes), option set iterator, helper lookup declarations.
- **Dependencies:** ICMP6 packet and ndisc option modules.
- **Integration role:** Main RA semantic container for consumers configuring routes/DNS/prefixes.

## `sources/base-system/systemd/src/libsystemd-network/ndisc-router-solicit-internal.h`
- **Purpose:** Internal object for parsed Router Solicitation packets in `sd_radv` context.
- **Important symbols/config:** stores packet ref and option set; parser prototype `ndisc_router_solicit_parse()`.
- **Integration role:** Bridges incoming RS packets to router-advertisement daemon behavior.

