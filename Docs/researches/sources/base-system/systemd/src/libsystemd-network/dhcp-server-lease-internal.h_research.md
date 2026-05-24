# Research: sources/base-system/systemd/src/libsystemd-network/dhcp-server-lease-internal.h

Source group: `group-008687-dab703421e4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/libsystemd-network/arp-util.c`
- **Purpose:** ARP helper implementation for socket setup, kernel BPF filtering, and probe/announcement packet emission.
- **Important symbols/config:** `arp_update_filter()`, `arp_network_bind_raw_socket()`, `arp_send_packet()`. BPF enforces ARP/Ethernet/IPv4 shape, ignores self-MAC sender, matches SPA/TPA against target IPv4, accepts request/reply.
- **Dependencies:** Linux packet sockets (`AF_PACKET`), `SO_ATTACH_FILTER`, `ether_arp`, endian/unaligned helpers, `socket-util` wrappers.
- **Integration role:** Used by DHCP/IPv4 conflict detection paths to send gratuitous/probe ARP and listen only for relevant ARP traffic.
- **Risks:** BPF offset assumptions are protocol-struct sensitive; strict filter may drop unexpected-but-valid variants; relies on correct `mac`/`a` inputs.
- **Study notes:** Compare with ARP state machine callers to confirm announce/probe timing and how accepted packets are consumed.

## `sources/base-system/systemd/src/libsystemd-network/arp-util.h`
- **Purpose:** Public internal API for ARP filter/bind/send helpers.
- **Important symbols/config:** `arp_send_probe()` and `arp_send_announcement()` inline wrappers over `arp_send_packet(..., announce)`.
- **Dependencies:** `sd-forward.h` for shared forward declarations/types.
- **Integration role:** Lightweight contract between ARP utility and DHCP/address-conflict logic.
- **Risks:** Header API exposes low-level fd/ifindex contract; misuse can silently mis-send ARP.
- **Study notes:** Track all include sites to map who uses probe vs announcement semantics.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-client-id-internal.h`
- **Purpose:** Internal representation/limits for DHCPv4 Client Identifier option (61).
- **Important symbols/config:** `sd_dhcp_client_id` union with type-specific layouts (`gen`, `eth`, `ll`, `ns`), size bounds macros, validators.
- **Dependencies:** Ethernet constants, DUID internals for RFC4361 node-specific format, endian types.
- **Integration role:** Shared by client/server parsing/building and hashing/comparison utilities.
- **Risks:** Packed union + variable-size semantics require strict `size` handling; malformed size could corrupt interpretation.
- **Study notes:** Read `sd_dhcp_client_id_*` implementation to see canonicalization and JSON behavior.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-client-internal.h`
- **Purpose:** Full internal state model for DHCPv4 client.
- **Important symbols/config:** `struct sd_dhcp_client` fields for sockets/events/state/xid/options/lease/timers/privacy flags; callback/logging macros.
- **Dependencies:** Event loop, TLV, network-common/hw-address abstractions, lease/client-id types.
- **Integration role:** Central context shared across send/receive/state-transition modules.
- **Risks:** Large mutable struct increases coupling; timer/socket lifecycle bugs can cause stuck states.
- **Study notes:** Pair with state-machine code to understand how each timer/state field is advanced.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-client-send.c`
- **Purpose:** DHCP client transmit path: socket lifecycle, inbound BPF hardening, DHCP message construction, and per-state send routing.
- **Important symbols/config:** `client_set_bpf()`, `client_open_raw_socket()`, `client_open_udp_socket()`, `client_send_raw/udp()`, `client_new_message()`, `dhcp_client_send_message()`.
- **Dependencies:** `dhcp-message` API, `sd-event`, Linux BPF/filter, socket opts (`SO_TIMESTAMP`, `PACKET_AUXDATA`, `IP_FREEBIND`, etc.).
- **Integration role:** Bridges high-level DHCP state to actual wire packets and receive event source updates.
- **Risks:** BPF filter complexity (fragment handling, indirect offsets) is correctness-critical; state-conditioned option population must match RFC requirements.
- **Study notes:** Verify with receive-path checks (xid/htype/hlen/chaddr expectations) for end-to-end consistency.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-client-send.h`
- **Purpose:** Declaration of client send entrypoint.
- **Important symbols/config:** `dhcp_client_send_message(sd_dhcp_client*, uint8_t type)`.
- **Dependencies:** Forward declarations via `sd-forward.h`.
- **Integration role:** Narrow surface used by client state machine.
- **Risks:** Message type validity enforced in implementation, not signature.
- **Study notes:** Grep callers to map state transitions that invoke DISCOVER/REQUEST/RELEASE/DECLINE.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-duid-internal.h`
- **Purpose:** Internal DUID model and bounds for DHCP identifier handling.
- **Important symbols/config:** `DUIDType`, `struct duid` variants (`LLT`, `EN`, `LL`, `UUID`), `SYSTEMD_PEN`, size validators.
- **Dependencies:** `sd-id128`, hw-address utilities, endian helpers.
- **Integration role:** Used when forming node-specific client IDs and DHCP identity persistence.
- **Risks:** Vendor-ID length for `DUID-EN` is locally fixed (8 bytes), which is an implementation choice to remember.
- **Study notes:** Review serialization/parsing functions (`dhcp_duid_to_string_internal`, IAID derivation) for exact behavior.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-lease-internal.h`
- **Purpose:** Internal lease object layout for parsed DHCP offer/ack data.
- **Important symbols/config:** `struct sd_dhcp_lease` with timers, address set, router/DNS/routes, MTU, host/domain/timezone, 6rd, DNR.
- **Dependencies:** DHCP message/options/client-id types.
- **Integration role:** Output container of `dhcp_client_parse_message()`, consumed by network configuration logic.
- **Risks:** Many optional dynamic arrays/strings; ownership and partial-population handling are error-prone.
- **Study notes:** Read lease parse and renewal logic to see precedence among classless/static routes and DNS options.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-message-dump.c`
- **Purpose:** Diagnostic pretty-printer for DHCP headers/options with typed decoding.
- **Important symbols/config:** `dump_dhcp_message()`, option-type classifier (`dhcp_option_type_from_code()`), per-type dump functions, vendor-suboption drilldowns.
- **Dependencies:** table formatting, TLV parsing, DNS resolver helpers, route/FQDN/domain parsers.
- **Integration role:** Debug/inspection tooling for DHCP messages, useful for tests and troubleshooting.
- **Risks:** Parser fallback paths may mask malformed options as hex; large switch maps require maintenance with new options.
- **Study notes:** Compare output expectations with existing tests to validate option decoding coverage.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-message-dump.h`
- **Purpose:** Interface for DHCP dump functionality.
- **Important symbols/config:** `DumpDHCPMessageFlag` (`LEGEND`, `FULL`), `dump_dhcp_message(...)`.
- **Dependencies:** `dhcp-message.h`.
- **Integration role:** Small API exposed to callers needing human-readable DHCP introspection.
- **Risks:** Flag semantics are presentation-only; no validation changes.
- **Study notes:** Check CLI/debug call sites to see how args map to selected option decoding.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-message.c`
- **Purpose:** Core DHCPv4 message object lifecycle, option append/get APIs, parse/build, JSON conversion, and send helpers (UDP/raw).
- **Important symbols/config:** `dhcp_message_init_header()`, broad option append/get family, `dhcp_message_parse()/build()`, overload handling, DNR/6rd/domain/FQDN parsers, `dhcp_message_send_udp/raw()`.
- **Dependencies:** TLV engine, DNS/domain utilities, route and iovec helpers, socket/IP packet builders.
- **Integration role:** Foundational abstraction used by client, relay, and server logic for protocol-safe encode/decode.
- **Risks:** High complexity in option parsing (compressed domain pointers, classless routes, DNR) and size bounds; subtle RFC compliance issues can break interoperability.
- **Study notes:** This is a key deep-dive file; map each public API to its caller module and RFC references in comments.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-message.h`
- **Purpose:** Public internal API for DHCP message object manipulation.
- **Important symbols/config:** Full constructor/append/get/parse/build/send declarations.
- **Dependencies:** client-id type, TLV, forward declarations.
- **Integration role:** Contract layer that decouples protocol message handling from client/relay/server state logic.
- **Risks:** API breadth increases misuse risk if call ordering/uniqueness constraints are not respected.
- **Study notes:** Use as function index when tracing behavior in `dhcp-message.c`.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-network.c`
- **Purpose:** Socket-level network helpers shared by DHCP components.
- **Important symbols/config:** `dhcp_network_bind_udp_socket()`, `dhcp_network_send_raw_socket()`.
- **Dependencies:** socket options (`SO_REUSEADDR`, `SO_BROADCAST`, `IP_PKTINFO`, `IP_FREEBIND`, `IP_TOS`), iovec wrapper.
- **Integration role:** Utility layer for consistent DHCP socket setup/transmit behavior.
- **Risks:** Different behavior by role/port (server/client) makes correct caller parameters important.
- **Study notes:** Compare this with client/relay bespoke socket setup to identify duplicated logic.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-network.h`
- **Purpose:** Declarations for DHCP network helper functions.
- **Important symbols/config:** UDP bind + raw send prototypes.
- **Dependencies:** forward/network endian types.
- **Integration role:** Shared include for components that avoid direct socket boilerplate.
- **Risks:** Thin API; correctness depends on caller-provided sockaddr/iovec content.
- **Study notes:** Track usage in server/relay/client modules.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-option.c`
- **Purpose:** Legacy/packet-struct oriented DHCP option append/find/remove/parse helpers.
- **Important symbols/config:** `dhcp_option_append()`, overload-area writing (`options/file/sname`), `dhcp_option_parse()`, string/hostname parsers.
- **Dependencies:** `dhcp-protocol.h`, hostname/DNS validators, safe string utilities.
- **Integration role:** Supports code paths manipulating raw `DHCPMessage` buffers directly (older API/fuzz/tests/packet helpers).
- **Risks:** Manual buffer offset arithmetic and overload handling are fragile; parser callback model can miss strict type checks unless caller enforces them.
- **Study notes:** Distinguish this from newer `sd_dhcp_message` + TLV APIs to avoid mixing abstractions accidentally.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-option.h`
- **Purpose:** Header for DHCP raw option helpers and server-data struct.
- **Important symbols/config:** `DHCPServerData`, parse/append function contracts, callback type.
- **Dependencies:** protocol and forward types.
- **Integration role:** Shared interface between legacy message handling and server/client code needing raw option operations.
- **Risks:** Callback-based parser exposes raw bytes; callers must validate lengths/content.
- **Study notes:** Inspect who still consumes `dhcp_option_parse()` vs new message APIs.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-packet.c`
- **Purpose:** Helpers for initializing BOOTP/DHCP raw packet structs and prepending IP/UDP headers.
- **Important symbols/config:** `bootp_message_init()`, `dhcp_message_init()`, `dhcp_packet_append_ip_headers()`.
- **Dependencies:** `dhcp-option`, UDP/IP packet builder.
- **Integration role:** Lower-level packet path used where contiguous `DHCPPacket` struct handling is needed.
- **Risks:** Struct-field direct manipulation; assumes caller-managed memory and lengths.
- **Study notes:** Compare with `dhcp_message_send_raw()` path to understand coexistence of old/new packet construction flows.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-packet.h`
- **Purpose:** Declarations for packet-level DHCP/BOOTP init helpers.
- **Important symbols/config:** Prototypes mirror `dhcp-packet.c`; note argument names differ (`source`/`destination` ports).
- **Dependencies:** protocol + forward headers.
- **Integration role:** Shared include for low-level packet users.
- **Risks:** Interface is low-level and easy to misuse without length checks.
- **Study notes:** Verify current in-tree callers to assess deprecation potential.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-protocol.c`
- **Purpose:** String-table mappings for DHCP/BOOTP enums and option code names.
- **Important symbols/config:** `bootp_message_type_to_string`, `dhcp_message_type_to_string`, `dhcp_option_code_to_string`, `dhcp_state_to_string`.
- **Dependencies:** `string-table` macros.
- **Integration role:** Logging, dump output, and debug readability across DHCP modules.
- **Risks:** Needs maintenance alignment with enum additions in headers.
- **Study notes:** Quick reference file when reading logs and dumps.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-protocol.h`
- **Purpose:** Core DHCPv4 protocol structs/constants/enums used across libsystemd-network.
- **Important symbols/config:** `DHCPMessageHeader`, `DHCPMessage`, `sd_dhcp_message`, `DHCPPacket`, magic cookie, size constants, ports, overload flags, states.
- **Dependencies:** kernel IP/UDP headers, time/TLV helpers, exported `sd-dhcp-protocol.h`.
- **Integration role:** Canonical schema for packet/message encoding and state naming.
- **Risks:** Packed layout and constant correctness are foundational; any drift breaks wire compatibility.
- **Study notes:** Treat as protocol contract baseline before reviewing parser/builders.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-relay-downstream.c`
- **Purpose:** Downstream-side DHCP relay behavior (client-facing receive/process/send).
- **Important symbols/config:** downstream option setters, registration/hash identity by `giaddr+circuit_id+vss`, `downstream_process_message()`, `downstream_send_message()` path selection.
- **Dependencies:** DHCP message APIs, relay internals, hashmap/TLV/iovec/socket helpers.
- **Integration role:** Implements RFC-driven relay logic: add/remove option 82 metadata, hop handling, giaddr rules, forwarding to upstream and clients.
- **Risks:** Ambiguous downstream lookup fallback (same `giaddr` across interfaces) intentionally drops packet; strict RFC checks may expose interop edge cases.
- **Study notes:** Cross-read with upstream module to verify symmetric option-82 handling and forwarding rules.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-relay-interface.c`
- **Purpose:** Lifecycle and IO plumbing for relay interfaces (upstream/downstream).
- **Important symbols/config:** object alloc/free, setters (`address`, `port`, TOS), `sd_dhcp_relay_interface_start/stop()`, shared receive callback.
- **Dependencies:** `sd-event`, socket setup helpers, upstream/downstream registries, hashmap.
- **Integration role:** Runtime control plane that owns sockets/event sources and dispatches packets by direction.
- **Risks:** Mixed ownership mode (`socket_fd` external vs internal) requires careful fd lifetime handling; start precondition checks enforce address readiness.
- **Study notes:** Good place to trace relay startup sequence and error paths.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-relay-internal.h`
- **Purpose:** Internal data model and function contracts for DHCP relay subsystem.
- **Important symbols/config:** `sd_dhcp_relay`, `sd_dhcp_relay_interface`, upstream/downstream-specific union fields, special ifindex `DHCP_RELAY_IFINDEX_UNBOUND`.
- **Dependencies:** DHCP message, TLV, hw-address/network common utilities.
- **Integration role:** Shared internal ABI among relay implementation units.
- **Risks:** Union fields depend on `upstream` boolean discipline; misuse can corrupt interpretation.
- **Study notes:** Use as map for which module owns which fields.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-relay-upstream.c`
- **Purpose:** Upstream-side relay behavior (server-facing receive/process/send) and priority selection.
- **Important symbols/config:** priority queue management, `upstream_process_message()`, `upstream_send_message()`.
- **Dependencies:** DHCP message APIs, relay internals, prioq/hashmap helpers.
- **Integration role:** Selects active upstream interface, forwards BOOTREQUEST to server, receives BOOTREPLY, resolves downstream, strips option 82.
- **Risks:** Catch-all interface filtering by `pktinfo->ipi_ifindex` is subtle; wrong setup can blackhole replies.
- **Study notes:** Validate interaction with `downstream_get()` for multi-interface/multi-VRF deployments.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-route.c`
- **Purpose:** Minimal getters for `sd_dhcp_route` fields.
- **Important symbols/config:** `sd_dhcp_route_get_destination*`, `sd_dhcp_route_get_gateway`.
- **Dependencies:** public lease API type exposure.
- **Integration role:** Public accessor layer for route data in leases.
- **Risks:** Low; straightforward argument validation.
- **Study notes:** Mostly API completeness shim.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-route.h`
- **Purpose:** Route struct definition used in DHCP options/leases.
- **Important symbols/config:** `struct sd_dhcp_route { dst_addr, gw_addr, dst_prefixlen }`.
- **Dependencies:** IPv4 address utilities.
- **Integration role:** Shared data object for static/classless route encode/decode.
- **Risks:** None beyond consumer validation.
- **Study notes:** Keep in sync with route option parser assumptions.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-server-internal.h`
- **Purpose:** Internal state definition for DHCPv4 server.
- **Important symbols/config:** `struct sd_dhcp_server` fields for pool config, DNS/router/boot info, lease maps, timing, callbacks, raw/udp sockets; `DHCPRawOption` enum.
- **Dependencies:** server public header, option/TLV/network helpers.
- **Integration role:** Central server runtime context used by lease management and request processing modules.
- **Risks:** Large mutable state and multiple lease indexes require strict consistency on updates.
- **Study notes:** Pair with server request/lease source files to follow allocation and persistence flow.

## `sources/base-system/systemd/src/libsystemd-network/dhcp-server-lease-internal.h`
- **Purpose:** Internal lease object and lease-table operation contracts for DHCP server.
- **Important symbols/config:** `sd_dhcp_server_lease` (client ID, hw identity, address, gateway, expiration, hostname), APIs for put/set/cleanup/load/save/JSON.
- **Dependencies:** client-id internals, server internals, request parsing types.
- **Integration role:** Encapsulates lease persistence and lookup behavior for dynamic/static leases.
- **Risks:** Dual keying by client-id/address can desync without atomic update discipline.
- **Study notes:** Review implementation to confirm expiration cleanup and file format compatibility guarantees.

