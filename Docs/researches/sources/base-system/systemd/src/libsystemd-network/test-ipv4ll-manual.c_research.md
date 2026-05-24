# Research: sources/base-system/systemd/src/libsystemd-network/test-ipv4ll-manual.c

Source group: `group-008691-632eeb68e20b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/libsystemd-network/test-dhcp-relay.c`
- Purpose: End-to-end unit test for DHCPv4 relay behavior, covering refcount/lifetime of relay+interfaces and bidirectional forwarding logic.
- Important symbols/config:
  - `TEST(sd_dhcp_relay_ref_unref)` validates ownership graph (`sd_dhcp_relay`, `sd_dhcp_relay_interface`, `relay->interfaces` hashmap).
  - `TEST(forwarding)` drives realistic message flow through fake upstream/downstream sockets.
  - Relay-agent option checks include `CIRCUIT_ID`, `REMOTE_ID`, `LINK_SELECTION`, `FLAGS`, `SERVER_IDENTIFIER_OVERRIDE`, `VIRTUAL_SUBNET_SELECTION`.
- Dependencies: `sd-event`, DHCP parser/builder (`dhcp_message_*`), UDP/IP helpers (`udp_packet_verify`, `dhcp_message_send_udp`), TLV helpers, hashmap utilities.
- Integration role: Guards relay correctness for systemd-network DHCP relay path, especially option insertion/removal and giaddr/hops semantics.
- Risks/gaps: Uses `AF_UNIX` socketpair, so true broadcast/unicast behavior cannot be fully asserted (explicitly noted for unicast relay-agent flag). Mostly functional logic coverage, less real-kernel/network behavior.
- Study notes: Good reference for expected relay-agent option composition and which malformed packets must be dropped in both downstream->upstream and upstream->downstream directions.

## `sources/base-system/systemd/src/libsystemd-network/test-dhcp-server.c`
- Purpose: Validates DHCPv4 server API behavior, pool/static lease policy, and request handling return decisions (`OFFER/ACK/NAK/0/error`).
- Important symbols/config:
  - `TEST(basic)` checks attach/detach/start/stop idempotence and pool configuration validation.
  - `TEST(dhcp_server_handle_message)` mutates a packed synthetic DHCP frame to test many protocol branches.
  - `TEST(sd_dhcp_server_set_static_lease)` verifies conflict detection and delete/update semantics.
  - `TEST(sd_dhcp_server_set_domain_name)` validates domain-name setter contract and validation.
- Dependencies: `sd-dhcp-server` public API plus internal handlers (`dhcp_server_handle_message`), event loop, socketpair test harness.
- Integration role: Defines expected state transitions and lease decision behavior used by higher-level networkd DHCP server integration.
- Risks/gaps: Contains explicit TODO about malformed end option handling (“shouldn’t this fail?”), signaling potential permissive parsing edge case.
- Study notes: The return-value contract (`0` for ignore/no reply vs protocol response type) is central and repeatedly asserted.

## `sources/base-system/systemd/src/libsystemd-network/test-dhcp6-client.c`
- Purpose: Large conformance/regression suite for DHCPv6 client: API setters, option parsing, lease parsing, state machine transitions, and wire-format message generation.
- Important symbols/config:
  - Fixture byte arrays (`msg_information_request`, `msg_solicit`, `msg_request`, `msg_release`, `msg_reply`, `msg_advertise`) define canonical expected packets.
  - Overrides of `dhcp6_network_bind_udp_socket` and `dhcp6_network_send_udp_socket` provide deterministic in-process transport.
  - Callback-driven flow in `test_client_callback` exercises information-request and managed-address paths including release/restart.
  - Regression tests for issue-specific malformed inputs (`issue_22099`, `issue_24002`).
- Dependencies: `sd-dhcp6-client`, lease internals, DHCPv6 option parser helpers, `sd-event`, time/address/string utils.
- Integration role: Primary behavior lock for DHCPv6 client protocol engine and lease extraction APIs consumed by networkd.
- Risks/gaps: Heavy reliance on static crafted packets; good protocol coverage but limited live timing/network variability. Global mutable test state (`test_client_sent_message_count`, `client_ref`) requires isolation.
- Study notes: Useful map of which options are expected in each client message type and which fields are intentionally nondeterministic (transaction ID, elapsed time).

## `sources/base-system/systemd/src/libsystemd-network/test-ip-util.c`
- Purpose: Verifies IPv4 checksum and UDP-over-IPv4 packet build/verify routines, including many malformed packet cases.
- Important symbols/config:
  - `TEST(ip_checksum)` checks known checksum vector.
  - `TEST(udp_packet_build_and_verify)` compares multi-iovec payload handling, packet reproducibility, and strict validator failures.
- Dependencies: `ip-util` (`ip_checksum`, `udp_packet_build`, `udp_packet_verify`), iovec wrapper helpers, random payload generation.
- Integration role: Foundation correctness test for packet helpers reused by DHCP relay/client paths that manipulate raw UDP/IP payloads.
- Risks/gaps: Randomized payload segmentation improves robustness but can complicate deterministic debugging if failures appear.
- Study notes: Clear checklist of validator invariants (IP version/header len/total len/protocol/checksum, UDP len/checksum/port).

## `sources/base-system/systemd/src/libsystemd-network/test-ipv4ll-manual.c`
- Purpose: Manual/integration-style executable to run IPv4LL client on a real interface with optional seed or start address.
- Important symbols/config:
  - CLI takes `<ifname> [<seed>|<start_address>]`.
  - Uses rtnetlink query (`RTM_GETLINK`) to resolve ifindex and MAC before starting client.
  - Callback logs `BIND`, `CONFLICT`, `STOP` events.
- Dependencies: `sd-ipv4ll`, `sd-event`, `sd-netlink`, address/parse utilities.
- Integration role: Operator/developer tool for live validation outside pure unit-test harness.
- Risks/gaps: Depends on host network environment and privileges; assertions make it brittle as a general CLI utility.
- Study notes: Good reference for minimal real-world setup sequence for `sd_ipv4ll`.

## `sources/base-system/systemd/src/libsystemd-network/test-ipv4ll.c`
- Purpose: Unit tests for IPv4LL public API setters and core probing/bind event flow using mocked ARP/network functions.
- Important symbols/config:
  - Mocked hooks: `arp_send_packet`, `arp_update_filter`, `arp_network_bind_raw_socket`.
  - `test_public_api_setters` covers parameter validation and ref/unref behavior.
  - `test_basic_request` exercises startup prerequisites, probe sends, bind callback, stop callback.
- Dependencies: `sd-ipv4ll`, `sd-event`, ARP structs/utilities, test socketpair.
- Integration role: Locks API contract and basic state transitions for IPv4LL client implementation.
- Risks/gaps: Simulated ARP payload is empty (`struct ether_arp` zeroed), so semantics of actual ARP contents are not validated here.
- Study notes: Distinguishes API precondition failures (`-EINVAL`) from successful no-op/idempotent operations.

## `sources/base-system/systemd/src/libsystemd-network/test-lldp-rx.c`
- Purpose: Tests LLDP receiver parsing, neighbor storage/sorting, OUI TLV traversal, and VLAN ID extraction/JSON export.
- Important symbols/config:
  - Mock transport via `lldp_network_bind_raw_socket`.
  - `start_lldp_rx`/`stop_lldp_rx` helper lifecycle wrappers.
  - Test cases: basic packet, incomplete mandatory TLVs, OUI-rich packet, multi-neighbor sorting, VLAN ID JSON field.
- Dependencies: `sd-lldp-rx`, `lldp-neighbor` internals, `sd-json`, `sd-event`.
- Integration role: Validates parser acceptance/rejection and deterministic ordering behavior used by topology discovery consumers.
- Risks/gaps: Frame fixtures are synthetic and short; does not cover all vendor OUIs or malformed length corner cases beyond selected examples.
- Study notes: Neighbor ordering test indicates explicit sorted ordering expectation by chassis/port identifiers.

## `sources/base-system/systemd/src/libsystemd-network/test-ndisc-ra.c`
- Purpose: Tests Router Advertisement daemon (`sd_radv`) configuration validation and generated RA packet content.
- Important symbols/config:
  - `TEST(radv)` covers setter parameter boundaries and option add/remove APIs (RDNSS, DNSSL, home agent, MTU, prefix).
  - `TEST(ra)` builds full RA with multiple prefixes and DNS options, then validates emitted bytes.
  - `TEST(ra_ifindex_mismatch)` checks inbound RS with wrong ifindex is ignored.
- Dependencies: `sd-radv`, NDISC protocol constants, `sd-event`, socketpair transport, helper `icmp6-test-util`.
- Integration role: Regression guard for RA construction logic and filtering behavior in networkd router-advertisement path.
- Risks/gaps: `verify_message` partially compares known bytes and allows zeroed header on stop; not a full parser-based validation.
- Study notes: Prefix add semantics intentionally test duplicate-prefix rejection by varying prefixlen for same address region.

## `sources/base-system/systemd/src/libsystemd-network/test-ndisc-rs.c`
- Purpose: Tests NDISC client-side router solicitation handling of RA/NA reception, option parsing, ifindex filtering, and solicitation timeout backoff behavior.
- Important symbols/config:
  - `router_dump` and `neighbor_dump` inspect parsed RA/NA fields via public API.
  - `send_ra`, `send_ra_invalid_domain`, `send_na` craft incoming ICMPv6 messages.
  - `TEST(timeout)` checks retransmit backoff remains within randomized RFC-style bounds.
- Dependencies: `sd-ndisc`, ICMPv6 packet helpers, event loop, in6/string utilities.
- Integration role: Protects RA/NA parser behavior and solicitation state machine timing used by IPv6 autoconfiguration.
- Risks/gaps: Uses internal fields in timeout test (`nd->retransmit_time`, `nd->timeout_event_source`), coupling test to internal struct layout/behavior.
- Study notes: Includes robustness case for invalid DNSSL encoding to ensure parser resilience.

## `sources/base-system/systemd/src/libsystemd-network/test-ndisc-send.c`
- Purpose: Standalone CLI tool to send crafted ICMPv6 NDISC messages (RS/RA/NS/NA/Redirect) with selectable options.
- Important symbols/config:
  - Mandatory CLI options: `--interface`, `--type`.
  - Per-message controls: RA flags/timers/preference, NA flags, target/redirect addresses.
  - Optional TLVs: source/target LL addr, redirected header (base64), MTU.
  - Message builders: `send_router_solicit`, `send_router_advertisement`, `send_neighbor_solicit`, `send_neighbor_advertisement`, `send_redirect`.
- Dependencies: `icmp6_bind`, `ndisc_send`, `ndisc_option_add_*`, netlink interface resolution, parse/time/address helpers.
- Integration role: Developer diagnostic/injection tool for on-wire NDISC testing against peers/stacks.
- Risks/gaps: Limited semantic validation of option combinations; user can construct protocol-incoherent packets that still send.
- Study notes: Good concrete example of using `ndisc_send` API with dynamically assembled option `Set`.

## `sources/base-system/systemd/src/libsystemd-network/test-tlv-util.c`
- Purpose: Comprehensive unit tests for TLV helper behavior (append/remove/get/build/parse/JSON-adjacent semantics indirectly).
- Important symbols/config:
  - Uses `TLV_DHCP4` mode to verify DHCP-style constraints (`PAD`, `END`, `MERGE`).
  - Validates splitting of oversized values into multiple entries and reconstruction via `tlv_get_alloc`.
  - Confirms deterministic serialized output ordering and parse/build round-trip reproducibility.
- Dependencies: `tlv-util`, hashmap, iovec wrappers, random payload generator, DHCP option constants.
- Integration role: Behavioral contract for generic TLV engine used by DHCP option/suboption handling.
- Risks/gaps: Focused on DHCPv4 flag set; other modes (`U16/U32` tags, JSON parse/build directly) get less explicit coverage in this file.
- Study notes: `tlv_size()` expectation and byte-by-byte `tlv_build()` checks document exact wire encoding rules.

## `sources/base-system/systemd/src/libsystemd-network/tlv-util.c`
- Purpose: Core implementation of generic TLV container with configurable tag/length widths, PAD/END handling, merge/split behavior, and JSON conversion.
- Important symbols/config:
  - `TLV_MAX_ENTRIES` hard cap (`4096`) for abuse/overflow control.
  - `tlv_flags_verify` enforces invariant combinations (e.g., PAD/END only with U8 tags).
  - Storage model: hashmap from tag -> `iovec_wrapper` list; `n_entries` tracks total segments.
  - `TLV_TEMPORARY` toggles ownership/copy semantics.
  - `TLV_MERGE` enables append-time splitting and get-time concatenation.
  - Build path sorts tags for reproducibility (`hashmap_dump_keys_sorted`).
- Dependencies: alloc/hashmap/iovec/json/unaligned utility layers.
- Integration role: Shared low-level primitive for DHCPv4 options and other TLV-based network metadata.
- Risks/gaps:
  - `tlv_append`/`tlv_parse`/`tlv_append_tlv` do not rollback on mid-operation failure; caller must discard object on error.
  - Mixed ownership mode (`TLV_TEMPORARY`) can be risky if backing memory lifetime is shorter than TLV usage.
- Study notes: Error surface is explicit (`-EINVAL`, `-EBADMSG`, `-ENODATA`, `-E2BIG`, `-ENOBUFS`); consumers should treat partial mutation as non-transactional.

## `sources/base-system/systemd/src/libsystemd-network/tlv-util.h`
- Purpose: Public/internal interface and flag model for TLV container.
- Important symbols/config:
  - `TLVFlag` defines encoding dimensions (`TLV_TAG_U8/U16/U32`, `TLV_LENGTH_U8/U16/U32`) and behavior bits (`PAD`, `END`, `APPEND_END`, `MERGE`, `TEMPORARY`).
  - Predefined profiles: `TLV_DHCP4`, `TLV_DHCP4_SUBOPTION`, `TLV_DHCP4_VENDOR_IDENTIFYING_OPTION`.
  - API surface includes lifecycle (`tlv_new/ref/unref/done`), mutation (`append/remove/append_tlv`), access (`get/get_full/get_alloc`), serialization (`parse/build`, JSON parse/build).
- Dependencies: `sd-forward.h`, hashmap and iovec types via included headers.
- Integration role: Contract boundary for all TLV consumers in libsystemd-network.
- Risks/gaps: API exposes flexible but easy-to-misuse combinations; callers must choose flags carefully to match protocol wire format.
- Study notes: Inline helpers (`tlv_contains`, `tlv_get`) simplify common lookups; `tlv_get` returns non-owning slices unless using `tlv_get_alloc`.

