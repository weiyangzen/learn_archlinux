# Research: sources/base-system/systemd/src/network/networkd-dhcp-server-static-lease.h

Source group: `group-008738-e8aa611de9e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp-prefix-delegation.c`
- **Purpose:** Implements DHCP Prefix Delegation (PD) lifecycle for both DHCPv4 6rd and DHCPv6: discover delegated prefixes, split/assign `/64` subnets to links, install/remove routes or addresses, and sync RA/NFT set side effects.
- **Important symbols/configuration:**  
  `link_dhcp_pd_is_enabled()`, `dhcp_pd_is_uplink()`, `dhcp_pd_find_uplink()`, `dhcp_request_prefix_delegation()`, `dhcp4_pd_prefix_acquired()/lost()`, `dhcp6_pd_prefix_acquired()/lost()`, `dhcp_pd_remove()`, subnet selection via `dhcp_pd_subnet_id`, `Assign=` behavior (`dhcp_pd_assign`), `Announce=` (`dhcp_pd_announce`), `dhcp_pd_route_metric`, PD prefix route type parser.
- **Dependencies:** Heavy coupling with `Link/Manager/Network` state, route/address request queue handlers, DHCPv4/v6 lease APIs (`sd_dhcp_lease_*`, `sd_dhcp6_lease_*`), RA (`sd_radv`), nftables helper APIs, tunnel handling for 6rd.
- **Integration role:** Called by DHCPv4/DHCPv6 client event handlers on lease acquire/renew/loss; also participates in readiness gating (`link->dhcp_pd_messages`, `link_check_ready`) and cleanup on config changes.
- **Risks:**  
  Prefix assignment conflict logic relies on global maps/sets and “single uplink with PD” assumptions; race-sensitive async route/address callbacks; different behavior for `Assign=yes/no` can cause subtle mismatches (address vs route mode, NFT set source restrictions).
- **Study notes:** Focus on execution order: `prepare -> assign per prefix -> finalize`; and two-path model (DHCPv4 6rd computed prefix vs DHCPv6 advertised PD list).

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp-prefix-delegation.h`
- **Purpose:** Public API for PD operations and parsers.
- **Important symbols/configuration:** Exposes uplink detection, delegation request/removal, prefix acquired/lost handlers, address reconfigure, network adjustment, and parsers for subnet-id and prefix-route-type.
- **Dependencies:** `networkd-forward.h` types; consumed by DHCPv4/v6 modules and config parsing layer.
- **Integration role:** Contract boundary for PD orchestration.
- **Risks:** API breadth makes behavior spread across modules; correctness depends on callers honoring state-machine ordering.
- **Study notes:** Use this header as entry index before diving into `.c` call graph.

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp-relay.c`
- **Purpose:** Configures and starts DHCPv4 relay agent interfaces (upstream/downstream/compat), with validation and delayed setup.
- **Important symbols/configuration:**  
  `network_adjust_dhcp_relay()`, `link_request_dhcp_relay()`, `link_start_dhcp_relay()`, `link_dhcp_relay_address_dropped()`, interface mode enum parsing; validates conflicts with bond slave, DHCP server/client, and server address presence.
- **Dependencies:** `sd_dhcp_relay` APIs, link readiness checks, static IPv4 address objects, manager-wide relay settings (`ServerAddress`, `RemoteId`, extra options).
- **Integration role:** Runs as queued link request after addresses become ready; participates in runtime recovery when agent address disappears.
- **Risks:** Misconfiguration silently downgrades to disabled relay with warnings; relay startup depends on precise static-address readiness and carrier timing.
- **Study notes:** `COMPAT` mode creates an extra unbound upstream interface; important for legacy relay behavior.

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp-relay.h`
- **Purpose:** Declares relay interface mode enum and relay control/parsing entry points.
- **Important symbols/configuration:** `DHCPRelayInterfaceMode` (`UPSTREAM`, `DOWNSTREAM`, `COMPAT`), parser prototype.
- **Dependencies:** Forward declarations only.
- **Integration role:** Shared type/API for network config and link runtime code.
- **Risks:** None standalone; behavior risk is in `.c`.
- **Study notes:** Enum includes `_INVALID = -EINVAL` pattern used across networkd parsers.

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp-server-bus.c`
- **Purpose:** Exposes DHCP server runtime state over D-Bus (`org.freedesktop.network1.DHCPServer`).
- **Important symbols/configuration:** `Leases`, `PoolSize`, `PoolOffset` properties; `dhcp_server_callback()` emits property change on lease updates.
- **Dependencies:** `sd-bus`, `sd_dhcp_server` internals (`bound_leases_by_client_id`), link bus path helpers.
- **Integration role:** Observability surface for external consumers (monitoring/control tools).
- **Risks:** Lease payload schema is compact binary arrays; consumer parsing must match tuple layout exactly.
- **Study notes:** Property getter returns “not supported” if link has no DHCP server instance.

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp-server-bus.h`
- **Purpose:** Declares DHCP server D-Bus object implementation and callback.
- **Important symbols/configuration:** `dhcp_server_object`, `dhcp_server_callback`.
- **Dependencies:** Forward types.
- **Integration role:** Wiring point between DHCP server core and bus layer.
- **Risks:** None standalone.
- **Study notes:** Minimal API, all logic in `.c`.

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp-server-static-lease.c`
- **Purpose:** Manages `[DHCPServerStaticLease]` parsing, storage, validation, and cleanup.
- **Important symbols/configuration:** `DHCPStaticLease` lifecycle (`lease_new_static`, `dhcp_static_lease_free`), parse handlers for `Address=`, `MACAddress=`, `Hostname=`, `network_drop_invalid_static_leases()`.
- **Dependencies:** Config section identity map (`hashmap` keyed by `ConfigSection`), DNS name validation, MAC parsing.
- **Integration role:** Produces validated static lease objects consumed during DHCP server configuration.
- **Risks:** Validation currently does not ensure address lies inside DHCP pool (`TODO`); malformed sections are invalidated and dropped.
- **Study notes:** MAC is encoded into DHCP client-id format (`type=1 + 6 bytes`), not stored as raw MAC only.

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp-server-static-lease.h`
- **Purpose:** Defines `DHCPStaticLease` struct and parser/validation APIs.
- **Important symbols/configuration:** Fields: `address`, `client_id(+size)`, `hostname`, owning `network/section`.
- **Dependencies:** Forward types + `in_addr`.
- **Integration role:** Data contract between parser and DHCP server setup.
- **Risks:** Struct correctness depends on parser/validator guarantees.
- **Study notes:** `client_id` is generic binary blob, not limited to MAC in future extensions.

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp-server.c`
- **Purpose:** Full DHCPv4 server control plane: config normalization, server instance creation, option population, lease persistence, start/stop behavior, and parser helpers.
- **Important symbols/configuration:**  
  `network_adjust_dhcp_server()`, `link_request_dhcp_server()`, `dhcp4_server_configure()`, `link_start_dhcp4_server()`, `manager_toggle_dhcp4_server_state()`, `address_acquire_from_dhcp_server_leases_file()`, parsers for emit/address/v6-only-preferred/persist-leases.
- **Dependencies:** `sd_dhcp_server`, link address/route data, uplink discovery, DNS/NTP/domain/timezone helpers, static lease map, persistence file APIs.
- **Integration role:** Runs on links marked with `DHCPServer=`; can switch to relay compatibility mode when old relay-target settings are used.
- **Risks:** Complex fallback paths (uplink-propagated servers vs resolve.conf vs explicit config); persistence readiness (`-EBUSY`) can defer effective startup; many partial failures are warning-only.
- **Study notes:** Good file to study networkd’s “adjust config first, queue request later” pattern and runtime/global setting precedence.

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp-server.h`
- **Purpose:** DHCP server public API and persist-leases enum.
- **Important symbols/configuration:** `DHCPServerPersistLeases` (`no/yes/runtime`) and related parser prototype.
- **Dependencies:** Forward declarations.
- **Integration role:** Shared interface for link manager and parser code.
- **Risks:** Enum defaults/invalid values must be handled by parsers.
- **Study notes:** Exposes both link-level start and manager-level restart toggling entry points.

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp4-bus.c`
- **Purpose:** D-Bus exposure for DHCPv4 client state.
- **Important symbols/configuration:** Property `State` under `org.freedesktop.network1.DHCPv4Client`; callback emits property changes on client events.
- **Dependencies:** `sd-bus`, DHCP client internal state-to-string.
- **Integration role:** Runtime introspection channel for DHCPv4 FSM state.
- **Risks:** Low; only state reporting.
- **Study notes:** Returns `"disabled"` when client object is absent.

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp4-bus.h`
- **Purpose:** Declares DHCPv4 bus object and callback.
- **Important symbols/configuration:** `dhcp_client_object`, `dhcp_client_callback_bus`.
- **Dependencies:** Forward types.
- **Integration role:** Glue between DHCPv4 runtime and bus registration.
- **Risks:** None standalone.
- **Study notes:** Mirrors DHCPv6 bus structure for consistency.

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp4.c`
- **Purpose:** Implements DHCPv4 client configuration and event-driven lease handling, including addresses, routes, MTU/hostname/timezone use, server filtering, IPv4LL fallback, and 6rd PD handoff.
- **Important symbols/configuration:**  
  `network_adjust_dhcp4()`, `dhcp4_configure()`, `dhcp4_handler()`, `dhcp_lease_acquired/renew/lost`, `dhcp4_request_address_and_routes()`, `link_request_dhcp4_client()`, `link_drop_dhcp4_config()`, multiple config parsers (`ClientIdentifier`, `MaxAttempts`, TOS, socket priority, fallback lifetime, label).
- **Dependencies:** `sd_dhcp_client` APIs, route/address manager, DNS/NTP/domain-use helpers, PD module, IPv4LL module, hostname/timezone manager hooks.
- **Integration role:** Core DHCPv4 FSM for networkd link state machine; drives route/address convergence and notifies readiness.
- **Risks:** Route computation is nuanced (classless/static/router precedence, semi-static gateway lookup); many config flags interact (`Anonymize`, `RapidCommit`, `KeepConfiguration`, IPv6-only mode), increasing regression surface.
- **Study notes:** Key pattern: mark existing configs, request new ones asynchronously, then remove marked leftovers once ready.

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp4.h`
- **Purpose:** DHCPv4 client API and `DHCPClientIdentifier` enum.
- **Important symbols/configuration:** start/renew/lost/check/update/drop entry points; parser prototypes.
- **Dependencies:** Forward types.
- **Integration role:** Public surface consumed by link orchestration and config parser registration.
- **Risks:** None standalone.
- **Study notes:** `dhcp4_start()` is inline wrapper over `dhcp4_start_full(..., true)`.

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp6-bus.c`
- **Purpose:** D-Bus exposure for DHCPv6 client state.
- **Important symbols/configuration:** Property `State` under `org.freedesktop.network1.DHCPv6Client`; callback emits state changes.
- **Dependencies:** `sd-bus`, DHCPv6 client internals.
- **Integration role:** Introspection for DHCPv6 FSM.
- **Risks:** Low.
- **Study notes:** Same pattern as DHCPv4 bus code.

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp6-bus.h`
- **Purpose:** Declares DHCPv6 bus object and callback.
- **Important symbols/configuration:** `dhcp6_client_object`, `dhcp6_client_callback_bus`.
- **Dependencies:** Forward types.
- **Integration role:** Bus wiring interface.
- **Risks:** None standalone.
- **Study notes:** Minimal declarations only.

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp6.c`
- **Purpose:** Implements DHCPv6 client setup, start policy (RA-triggered vs explicit modes), lease processing (IA_NA and PD), address management, and teardown.
- **Important symbols/configuration:**  
  `link_get_dhcp6_client_start_mode()`, `dhcp6_start()/dhcp6_start_on_ra()`, `dhcp6_configure()`, `dhcp6_handler()`, `dhcp6_check_ready()`, `dhcp6_address_acquired()`, `link_request_dhcp6_client()`, parser for PD prefix hint and start mode.
- **Dependencies:** `sd_dhcp6_client`/lease APIs, PD module, NDisc coordination, hostname manager, address/route queues.
- **Integration role:** DHCPv6 FSM integrated with RA and PD logic; contributes to link readiness and stacked netdev requests.
- **Risks:** Dual-mode startup (RA/no-RA) is stateful and restart-sensitive; address conflict handling with NDisc (`verify_dhcp6_address`) can suppress DHCP addresses depending on existing autonomous config.
- **Study notes:** Even with `UseAddress=no`, code may still request IA_NA under PD-related conditions for solicit-mode behavior.

## FILE: `sources/base-system/systemd/src/network/networkd-dhcp6.h`
- **Purpose:** DHCPv6 API and `DHCP6ClientStartMode` enum declarations.
- **Important symbols/configuration:** update/start/request/drop/serialize APIs; parser prototypes and start-mode string table lookup.
- **Dependencies:** Forward types + `FILE*` for serialization API.
- **Integration role:** Shared interface for runtime orchestration and config parsing.
- **Risks:** Mis-set start mode can prevent client start until RA or force immediate solicit.
- **Study notes:** Serialization only exports IAID/DUID for state files.

## FILE: `sources/base-system/systemd/src/network/networkd-dns.c`
- **Purpose:** DNS-related policy resolution and parsers for domains, DNS servers, and DNSSEC NTAs.
- **Important symbols/configuration:**  
  `link_get_use_domains()`, `link_get_use_dns()`, `link_get_use_dnr()` precedence logic; parsers `config_parse_domains`, `config_parse_dns`, `config_parse_dnssec_negative_trust_anchors`, enum table for `UseDomains`.
- **Dependencies:** DNS name helpers, ordered/set containers, link/network/manager config structures.
- **Integration role:** Common utility used by DHCPv4/v6, NDisc, and other networkd paths to decide whether to import/emit DNS-domain data.
- **Risks:** Precedence chain spans per-link compat/global knobs; misread can produce unexpected domain routing/search behavior.
- **Study notes:** Special handling for route domains (`~`, root `.`, `*`) and port normalization (53/853 -> unset) in DNS parser.

## FILE: `sources/base-system/systemd/src/network/networkd-dns.h`
- **Purpose:** Declares DNS policy enum/helpers and parser prototypes.
- **Important symbols/configuration:** `UseDomains` (`no/yes/route`) and lookup declarations.
- **Dependencies:** Forward types and shared util types.
- **Integration role:** Interface shared across parser and runtime modules.
- **Risks:** None standalone.
- **Study notes:** Includes legacy compat parser `config_parse_dhcp_use_dns` declaration.

## FILE: `sources/base-system/systemd/src/network/networkd-forward.h`
- **Purpose:** Central forward-declaration header to break include cycles and reduce compile dependencies.
- **Important symbols/configuration:** Forward declarations for core networkd structs/enums (`Link`, `Network`, `Manager`, `Address`, `Route`, etc.).
- **Dependencies:** Pulls parser/shared forward headers.
- **Integration role:** Widely included foundational header for type references.
- **Risks:** Changing names/signatures here affects many translation units.
- **Study notes:** Keeps interfaces lightweight before full struct definitions.

## FILE: `sources/base-system/systemd/src/network/networkd-gperf.gperf`
- **Purpose:** gperf mapping table from config keys (`Section.Key`) to parser function + destination offset/type info for manager/network config ingestion.
- **Important symbols/configuration:** Entries for `UseDomains`, DHCPv4/v6 DUID/client ID defaults, DHCP server persist leases, DHCP relay globals, deprecated aliases.
- **Dependencies:** Parser function symbols across networkd modules; `offsetof(Manager, ...)` storage targets.
- **Integration role:** Core dispatch table in config parser pipeline; ties text config to internal fields.
- **Risks:** Incorrect entry metadata (parser, type arg, offset) causes silent misparse or wrong field writes.
- **Study notes:** Good reference for global (`networkd.conf`) key coverage and deprecated key compatibility mapping.

