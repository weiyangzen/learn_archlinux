# Research: sources/base-system/systemd/src/systemd/sd-ndisc-router-solicit.h

Source group: `group-008845-22c15e33bfa5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/systemd/sd-lldp.h`
- **Purpose:** Public constants for LLDP parsing/serialization in `libsystemd`, mapping IEEE 802.1AB TLV types, subtypes, capabilities, and selected OUIs/subtypes.
- **Important symbols/config:** `SD_LLDP_TYPE_*`, `SD_LLDP_CHASSIS_SUBTYPE_*`, `SD_LLDP_PORT_SUBTYPE_*`, `SD_LLDP_SYSTEM_CAPABILITIES_*`, `SD_LLDP_OUI_*` byte-sequence macros, and `*_ALL_ROUTERS` convenience mask.
- **Dependencies:** `_sd-common.h`; uses fixed-width integer types/macros (`UINT16_MAX`).
- **Integration role:** Shared protocol vocabulary for LLDP consumers/producers so higher-level code can decode TLVs and vendor extensions consistently.
- **Risks:** Numeric constants are protocol ABI; any mismatch with IEEE/IANA assignments would break interoperability. Byte-array macros rely on caller using correct lengths and lifetime assumptions.
- **Study notes:** Track distinction between base TLVs vs private TLV (`type 127`) and OUI+subtype composition, since many APIs will expose opaque payloads keyed by these constants.

### `sources/base-system/systemd/src/systemd/sd-login.h`
- **Purpose:** Login/session/seat/user/machine query API backed by runtime kernel/userspace state (`/proc`, cgroups, `/run`), plus monitoring.
- **Important symbols/config:** Large getter surface split by subject (`sd_pid_*`, `sd_pidfd_*`, `sd_peer_*`, `sd_uid_*`, `sd_session_*`, `sd_seat_*`, `sd_machine_*`, `sd_get_*`) and `sd_login_monitor*` lifecycle/event functions.
- **Dependencies:** `_sd-common.h`; Linux concepts (PIDFDs, AF_UNIX peer creds, cgroups, seats/sessions managed by logind).
- **Integration role:** Canonical read-only introspection layer for daemons/tools needing identity/session topology without parsing internals directly.
- **Risks:** Semantics differ for system vs user/shared processes; many calls can legitimately return errors (`-ENODATA`-like situations). Callers must free returned allocations correctly.
- **Study notes:** The API contract explicitly uses negative errno and nullable arrays; this is central for robust callers and test cases.

### `sources/base-system/systemd/src/systemd/sd-messages.h`
- **Purpose:** Registry of stable journald `MESSAGE_ID` constants (binary `sd_id128` and string forms) for systemd events.
- **Important symbols/config:** `SD_MESSAGE_*` and `SD_MESSAGE_*_STR` pairs; comments enforce random ID generation (`systemd-id128 new`) and message catalog synchronization.
- **Dependencies:** `_sd-common.h`, `sd-id128.h`.
- **Integration role:** Enables structured log filtering/correlation by machine-readable IDs across systemd components and external consumers.
- **Risks:** IDs are effectively external ABI; changing/removing/reusing IDs would break log analytics and docs. Misleading historical names (documented in comments) can cause interpretation errors.
- **Study notes:** Group IDs by domain (journal lifecycle, units/jobs, power keys, TPM, DNSSEC, etc.) when building lookup or alerting logic.

### `sources/base-system/systemd/src/systemd/sd-ndisc-neighbor.h`
- **Purpose:** Accessor API for parsed IPv6 Neighbor Advertisement/Solicitation neighbor objects.
- **Important symbols/config:** Opaque `sd_ndisc_neighbor`; ref/unref helpers; getters for sender/target IPv6, target MAC, raw flags, and derived booleans (`is_router/solicited/override`).
- **Dependencies:** `_sd-common.h`; forward declarations for `in6_addr` and `ether_addr`.
- **Integration role:** Typed read interface for NDP event payloads delivered by higher-level NDISC client.
- **Risks:** Callers must understand RFC 4861 target-address semantics and object lifetime/refcounting.
- **Study notes:** Boolean helpers likely decode NA flag bits; prefer them over manual bit tests when possible.

### `sources/base-system/systemd/src/systemd/sd-ndisc-protocol.h`
- **Purpose:** Public protocol constants for IPv6 NDP options and route preference values.
- **Important symbols/config:** `SD_NDISC_OPTION_*` values (RFC/IANA mapped, including modern options like captive portal, PREF64, encrypted DNS) and `SD_NDISC_PREFERENCE_*`.
- **Dependencies:** `_sd-common.h`.
- **Integration role:** Shared enum space for router/redirect/neighbor parsers and option iterators.
- **Risks:** Option-code drift against IANA would cause decode bugs; reserved/unassigned ranges imply callers must handle unknown types safely.
- **Study notes:** Presence of `ENCRYPTED_DNS` and `PREF64` indicates API tracks newer RA extensions beyond classic SLAAC/DNS options.

### `sources/base-system/systemd/src/systemd/sd-ndisc-redirect.h`
- **Purpose:** Access API for ICMPv6 Redirect message objects.
- **Important symbols/config:** Opaque `sd_ndisc_redirect`; ref/unref; sender setter/getter plus target/destination/target-MAC/redirected-header getters.
- **Dependencies:** `_sd-common.h`; `in6_addr`, `ether_addr`, `ip6_hdr` forward declarations.
- **Integration role:** Lets network stack consumers inspect redirect advice and embedded original packet header.
- **Risks:** Security-sensitive path; redirect acceptance must be policy-checked elsewhere. Embedded header parsing requires careful bounds/validity handling.
- **Study notes:** Unusual inclusion of a sender setter suggests objects can be normalized/mutated by internal pipeline before consumption.

### `sources/base-system/systemd/src/systemd/sd-ndisc-router-solicit.h`
- **Purpose:** Read API for Router Solicitation message objects.
- **Important symbols/config:** Opaque `sd_ndisc_router_solicit`; ref/unref; sender IPv6 and sender MAC getters.
- **Dependencies:** `_sd-common.h`; `in6_addr`, `ether_addr`.
- **Integration role:** Complements router advertisement/neighbor APIs in full NDP event handling.
- **Risks:** Minimal API surface; missing fields are intentional, so callers should not assume full RS wire exposure.
- **Study notes:** Likely used in listener/monitoring scenarios rather than host autoconf state.

### `sources/base-system/systemd/src/systemd/sd-ndisc-router.h`
- **Purpose:** Rich accessor API for parsed Router Advertisements and their options.
- **Important symbols/config:** Opaque `sd_ndisc_router`; base RA getters (hop limit, flags, preference, lifetimes, MTU, captive portal), generic option iterator (`option_rewind/next/get_type/get_raw`), and typed option readers for Prefix, Route Info, RDNSS, DNSSL, PREF64, Encrypted DNS (`sd_dns_resolver`).
- **Dependencies:** `_sd-common.h`; `in6_addr`, `ether_addr`; `clockid_t`/time semantics.
- **Integration role:** Core interface for SLAAC and RA-derived configuration consumers.
- **Risks:** Lifetime/timestamp APIs depend on clock choice; callers can mis-handle expiry if mixing clocks. Option iteration statefulness can cause misuse if not rewound.
- **Study notes:** Combination of generic raw option API plus typed helpers is important for forward compatibility with new NDP options.

### `sources/base-system/systemd/src/systemd/sd-ndisc.h`
- **Purpose:** Top-level NDISC client object API (start/stop, event integration, callback delivery).
- **Important symbols/config:** Opaque `sd_ndisc`; `sd_ndisc_event_t` (`TIMEOUT`, `ROUTER`, `NEIGHBOR`, `REDIRECT`); callback signature carries event-specific `message` pointer; interface/link-local/MAC setters.
- **Dependencies:** `_sd-common.h`; re-exports `sd-ndisc-*` headers; `sd_event`.
- **Integration role:** Event-driven front door for receiving NDP traffic and routing it to typed payload APIs.
- **Risks:** `void *message` requires correct casting by event type; wrong dispatch handling can crash. Interface identity (`ifindex`/ifname/link-local/MAC) must be set coherently.
- **Study notes:** Header is orchestration layer; detailed payload parsing lives in per-message headers.

### `sources/base-system/systemd/src/systemd/sd-netlink.h`
- **Purpose:** Comprehensive user-facing netlink/rtnetlink/generic-netlink API for message I/O, async handlers, and typed attribute/message builders/parsers.
- **Important symbols/config:** Core objects (`sd_netlink`, `sd_netlink_message`, `sd_netlink_slot`), sync/async call paths, event-loop attachment, attribute append/read helpers, container/array traversal, rtnl message constructors/getters/setters for addr/link/route/neigh/rules/tc, genl helpers, slot metadata APIs.
- **Dependencies:** `<linux/rtnetlink.h>`, `_sd-common.h`, many socket/network structs, `sd_event`.
- **Integration role:** Foundational plumbing used by higher systemd networking modules to talk kernel netlink safely with structured helpers.
- **Risks:** Large surface means high misuse potential (attribute type/size mismatch, container traversal errors, timeout/serial confusion). ABI stability is critical for external consumers.
- **Study notes:** Distinguish three layers: transport/session (`sd_netlink_*`), generic attribute codec (`sd_netlink_message_*`), and protocol-specific wrappers (`sd_rtnl_*`, `sd_genl_*`).

### `sources/base-system/systemd/src/systemd/sd-network.h`
- **Purpose:** Query API for `systemd-networkd` runtime state (global + per-link), DNS/NTP/domains, online criteria, and change monitoring.
- **Important symbols/config:** `sd_network_get_*` global state getters; extensive `sd_network_link_get_*`; monitor object `sd_network_monitor`; documented state strings and return-code meanings.
- **Dependencies:** `_sd-common.h`; runtime data under `/run`; `struct stat`.
- **Integration role:** Stable consumer API for tools/services that need networkd’s computed view rather than raw kernel/netlink state.
- **Risks:** String-valued states are open to evolution; callers should not hard-fail on unknown values. Data availability depends on networkd awareness of link.
- **Study notes:** Pay attention to “required for online” semantics and per-link DNS policy getters (LLMNR, mDNS, DNSSEC, DoT), useful for diagnostics.

### `sources/base-system/systemd/src/systemd/sd-path.h`
- **Purpose:** Path lookup API exposing standardized system/user/systemd directory locations and search paths.
- **Important symbols/config:** Large enum `SD_PATH_*` covering temp, vendor/system/user dirs, search paths, systemd unit/generator/env-generator dirs, credential stores, and projects; lookup APIs `sd_path_lookup()` and `sd_path_lookup_strv()`.
- **Dependencies:** `_sd-common.h`.
- **Integration role:** Centralizes path policy so consumers avoid hardcoded distro/build-dependent paths.
- **Risks:** Enum values are API contract; additions must preserve compatibility. Callers must choose singular vs search-path lookups correctly.
- **Study notes:** Comments note naming normalization relative to `systemd.pc`; useful when mapping pkg-config variables to API constants.

### `sources/base-system/systemd/src/systemd/sd-radv.h`
- **Purpose:** Router Advertisement sender/builder API for emitting IPv6 RAs with configurable header and options.
- **Important symbols/config:** Opaque `sd_radv`; start/stop/send and event integration; setters for RA header bits/timers; option mutators for prefixes/routes/RDNSS/DNSSL/MTU/home-agent/captive-portal/PREF64.
- **Dependencies:** `_sd-common.h`; `sd_event`; `in6_addr`, `ether_addr`.
- **Integration role:** Counterpart to NDISC receive APIs, enabling networkd-like components to advertise IPv6 network parameters.
- **Risks:** Lifetime/unit correctness is crucial (`usec`, absolute valid-until timestamps). Misconfiguration can break client autoconfiguration.
- **Study notes:** API distinguishes “lifetime duration” vs “valid until timestamp”, indicating internal time bookkeeping for periodic re-announcements.

### `sources/base-system/systemd/src/systemd/sd-resolve.h`
- **Purpose:** Asynchronous DNS/name resolution session API with optional event-loop integration, wrapping getaddrinfo/getnameinfo-style operations.
- **Important symbols/config:** Opaque `sd_resolve` and `sd_resolve_query`; callbacks for addrinfo/nameinfo completion; poll-style fd/events/timeout/process/wait; query userdata/destroy/floating controls.
- **Dependencies:** `_GNU_SOURCE` requirement, `<sys/socket.h>`, `_sd-common.h`, `sd_event`, libc `addrinfo`/`sockaddr`.
- **Integration role:** Legacy/simple resolver abstraction for components wanting async resolution without custom thread management.
- **Risks:** Callback lifecycle and floating ownership can be mismanaged; mixed synchronous waiting and external loop usage needs care to avoid stalls.
- **Study notes:** `sd_resolve_default()` suggests shared/default resolver context; verify threading expectations in implementation/docs before concurrent use.

### `sources/base-system/systemd/src/systemd/sd-varlink-idl.h`
- **Purpose:** C representation, formatting, parsing, and validation support for Varlink IDL schemas plus JSON validation hooks.
- **Important symbols/config:** Type/flag enums for interfaces/symbols/fields; core structs (`sd_varlink_field`, `sd_varlink_symbol`, `sd_varlink_interface`); macro DSL (`SD_VARLINK_DEFINE_*`) to define interfaces at compile time; dump/format/parse/free APIs.
- **Dependencies:** `<stdio.h>`, `_sd-common.h`, `sd-json.h`.
- **Integration role:** Schema layer for varlink services/clients, enabling static definitions and potential runtime checks/introspection-like tooling.
- **Risks:** Macro-heavy definitions can be compiler-version sensitive (`__VA_OPT__` guards shown). Incorrect symbol/field references can silently produce invalid schemas if not validated.
- **Study notes:** Internal comment symbols/fields are represented explicitly, so schema trees may include non-semantic entries that consumers must handle.

### `sources/base-system/systemd/src/systemd/sd-varlink.h`
- **Purpose:** Full minimal Varlink transport/client/server API used by systemd (JSON-native, sd-event-integrated, access-control aware).
- **Important symbols/config:** Connection APIs (`connect_*`), sync and async call patterns (`send/call/collect/invoke/observe`), reply/error/notify APIs, upgrade-to-raw-I/O calls, fd-passing controls, peer credential getters, server construction/listen/bind/interface registration, quotas and shutdown controls, canonical/local error IDs.
- **Dependencies:** `_sd-common.h`, `sd-event.h`, `sd-json.h`, `sd-varlink-idl.h`, Linux `ucred`.
- **Integration role:** IPC backbone for systemd services exposing structured methods without D-Bus, with tight security/accounting and event-loop control.
- **Risks:** Very large stateful API; incorrect method flag handling (`more`, `upgrade`, `oneway`) or fd passing policy can create protocol or security bugs. Upgrade helpers can block during flush in adversarial conditions (explicitly documented).
- **Study notes:** Separate client connection object vs server object semantics carefully; many helpers return borrowed data whose lifetime is tied to connection state.

