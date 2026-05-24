# Research: sources/base-system/systemd/src/systemd/sd-dhcp-server-lease.h

Source group: `group-008844-5363ff71cc01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/systemd/_sd-common.h`
- **Purpose:** Private foundational header for all public `sd-*` headers; centralizes compiler attributes, C/C++ linkage wrappers, enum ABI helpers, and cleanup/ref/unref declaration macros.
- **Important symbols/config:** `_sd_printf_`, `_sd_sentinel_`, `_sd_pure_`, `_sd_deprecated_`, `_SD_BEGIN_DECLARATIONS`/`_SD_END_DECLARATIONS`, `_SD_DEFINE_POINTER_CLEANUP_FUNC`, `_SD_DECLARE_TRIVIAL_REF_UNREF_FUNC`, `_SD_ENUM_FORCE_S64`, `_SD_ENUM_TYPE_S64`.
- **Dependencies:** C std headers (`errno.h`, `stdint.h`, etc.), compiler feature macros (`__GNUC__`, `__STDC_VERSION__`, `__COUNTER__`).
- **Integration role:** Sets ABI and source-compatibility conventions used everywhere else in this directory.
- **Risks:** Direct inclusion forbidden; enum-width strategy depends on compiler behavior/version gates; misuse of cleanup macros can create lifetime bugs.
- **Study notes:** Understand enum ABI preservation (`_SD_ENUM_FORCE_S64`) and how cleanup/ref helpers shape ownership patterns.

## FILE: `sources/base-system/systemd/src/systemd/meson.build`
- **Purpose:** Declares systemd public/non-installed headers and defines header self-compilation tests across many C/C++ standards.
- **Important symbols/config:** `_systemd_headers`, `_not_installed_headers`, `install_headers(..., '_sd-common.h', subdir: 'systemd')`, `want_tests` gate, per-standard `opts`, `-Werror -pedantic` compile tests.
- **Dependencies:** Meson toolchain objects `cc`, `cxx`, `env`, filesystem helper `fs.name`.
- **Integration role:** Enforces that each header is standalone-include clean and warning-free under strict dialects.
- **Risks:** Public/private boundary confusion (`_not_installed_headers` still compiled in tests); CI/toolchain drift with newer standards.
- **Study notes:** This file is the contract for header API hygiene and install surface.

## FILE: `sources/base-system/systemd/src/systemd/sd-bus-protocol.h`
- **Purpose:** Defines D-Bus protocol-facing constants, opaque types, flags, and callback typedefs for `sd-bus`.
- **Important symbols/config:** Message/primitive type enums (`SD_BUS_TYPE_*`), error name macros (`SD_BUS_ERROR_*`), limits (`SD_BUS_MAXIMUM_SIGNATURE_LENGTH`), creds bitmask flags, name/request flags, callback typedefs.
- **Dependencies:** `_sd-common.h` for attributes and declarations.
- **Integration role:** Shared protocol vocabulary used by `sd-bus.h` and vtable definitions.
- **Risks:** Bitmask misuse (`uint64_t` flags), reserved sentinel/default pseudo-pointers (`SD_BUS_DEFAULT*`), string error names must match D-Bus spec.
- **Study notes:** Treat this as protocol schema, not behavior implementation.

## FILE: `sources/base-system/systemd/src/systemd/sd-bus-vtable.h`
- **Purpose:** Macro-driven API for declaring D-Bus object vtables (methods/signals/properties) in static C data.
- **Important symbols/config:** `struct sd_bus_vtable`, `SD_BUS_VTABLE_START/END`, `SD_BUS_METHOD*`, `SD_BUS_SIGNAL*`, property macros, flag set (`SD_BUS_VTABLE_*`), arg-name vararg machinery.
- **Dependencies:** `_sd-common.h`, `sd-bus-protocol.h`.
- **Integration role:** Declarative bridge from C handlers to D-Bus introspectable object interfaces.
- **Risks:** Union initialization pitfalls (explicitly documented), complex vararg macros (pair ordering errors), offset-based userdata access hazards.
- **Study notes:** Learn macro pairs (`type,name`) semantics for `SD_BUS_METHOD_WITH_ARGS` style APIs.

## FILE: `sources/base-system/systemd/src/systemd/sd-bus.h`
- **Purpose:** Primary `sd-bus` public API: connection lifecycle, message I/O, name ownership, object export, credentials, errors, helpers.
- **Important symbols/config:** Opaque types (`sd_bus`, `sd_bus_message`, etc.), ref/unref patterns, sync/async call families, match/object registration, message append/read APIs, `sd_bus_error` helpers, tracking APIs.
- **Dependencies:** `stdio.h`, `sys/uio.h`, plus `sd-bus-protocol.h`, `sd-bus-vtable.h`, `sd-event.h`, `sd-id128.h`, `sd-json.h`.
- **Integration role:** Core IPC client/server surface used by higher-level systemd components and external consumers.
- **Risks:** Very large surface with mixed ownership conventions (`free`, `unref`, borrowed pointers); deprecated calls still present; signature/type mismatches fail at runtime.
- **Study notes:** Start with lifecycle + message encode/decode + error propagation conventions.

## FILE: `sources/base-system/systemd/src/systemd/sd-daemon.h`
- **Purpose:** Service-manager integration API: socket activation, readiness/status notifications, watchdog, boot detection.
- **Important symbols/config:** Syslog level prefixes (`SD_ERR` etc.), `SD_LISTEN_FDS_START`, `sd_listen_fds*`, `sd_notify*`, `sd_pid_notify*_with_fds`, `sd_notify_barrier`, `sd_watchdog_enabled`.
- **Dependencies:** `sys/socket.h`, `_sd-common.h`.
- **Integration role:** Contract between daemon processes and systemd manager environment/protocol.
- **Risks:** Environment-unset options are race-prone in multithreaded apps; wrong notify payload keys silently reduce observability.
- **Study notes:** Distinguish activation FD discovery from notify/watchdog signaling paths.

## FILE: `sources/base-system/systemd/src/systemd/sd-device.h`
- **Purpose:** Device model API (udev-like): device objects, enumeration, and monitor/event handling.
- **Important symbols/config:** `sd_device_action_t` 64-bit-safe enum, `sd_device_*` getters/setters, enumerator filters, monitor attach/start/filter APIs.
- **Dependencies:** `sys/stat.h`, `sys/sysmacros.h`, `sd-event.h`, `sd-id128.h`.
- **Integration role:** Shared abstraction for hardware/device metadata and hotplug workflows.
- **Risks:** Iterator-style APIs require careful sequencing; mutable sysattr operations can have side effects on kernel-visible state.
- **Study notes:** Track ownership and iteration semantics (`*_first`/`*_next`) carefully.

## FILE: `sources/base-system/systemd/src/systemd/sd-dhcp-client-id.h`
- **Purpose:** Encapsulates DHCPv4 client identifier construction/parsing.
- **Important symbols/config:** `sd_dhcp_client_id_new/free`, `*_set`, `*_set_raw`, `*_set_iaid_duid`, `*_get`, string conversion helpers.
- **Dependencies:** `_sd-common.h`; references `sd_dhcp_duid`.
- **Integration role:** Reusable identity component used by DHCP client APIs.
- **Risks:** Type/raw representation confusion; malformed lengths can break protocol interoperability.
- **Study notes:** Understand distinction between RFC client-id typed payload and raw byte forms.

## FILE: `sources/base-system/systemd/src/systemd/sd-dhcp-client.h`
- **Purpose:** DHCPv4 client control API (configuration, events, lease acquisition, runtime control).
- **Important symbols/config:** event enum (`SD_DHCP_CLIENT_EVENT_*`), setters for MAC/ID/options/hostname/ports, start/stop/renew/decline, event-loop attachment.
- **Dependencies:** `_sd-common.h`, forward refs to `sd_event`, `sd_device`, `sd_dhcp_lease`, `sd_dhcp_client_id`.
- **Integration role:** Network configuration client engine interface.
- **Risks:** Many pre-start parameters; sequencing mistakes can yield undefined behavior; callback event handling must be robust to transient failures.
- **Study notes:** Map configuration knobs to DHCP options and state-machine transitions.

## FILE: `sources/base-system/systemd/src/systemd/sd-dhcp-duid.h`
- **Purpose:** DHCP DUID helper API (v4/v6 shared identity basis).
- **Important symbols/config:** DUID type constants (`LLT`, `EN`, `LL`, `UUID`), `*_set_*` constructors, `*_get[_raw]`, `*_to_string`.
- **Dependencies:** `_sd-common.h`.
- **Integration role:** Feeds DHCP client identity routines (`iaid+duid` composition).
- **Risks:** Wrong `duid_type`/payload pairing causes server incompatibility.
- **Study notes:** Compare typed constructors vs raw setter for safer usage.

## FILE: `sources/base-system/systemd/src/systemd/sd-dhcp-lease.h`
- **Purpose:** Read-only DHCPv4 lease inspection API (addresses, timers, options, routes, DNR, 6rd).
- **Important symbols/config:** `sd_dhcp_lease_server_type_t`, many `sd_dhcp_lease_get_*` calls, route accessors.
- **Dependencies:** `_sd-common.h`, forward refs (`in_addr`, `in6_addr`, `sd_dns_resolver`).
- **Integration role:** Downstream consumer view of negotiated DHCP parameters.
- **Risks:** Returned arrays/pointers likely internal/borrowed; time interpretation depends on provided `clockid_t`.
- **Study notes:** Separate absolute timestamps from lifetimes; verify memory ownership per getter.

## FILE: `sources/base-system/systemd/src/systemd/sd-dhcp-protocol.h`
- **Purpose:** DHCPv4 protocol constant registry (options + relay suboptions).
- **Important symbols/config:** exhaustive `SD_DHCP_OPTION_*` enum aligned with IANA/RFC references; relay suboption constants.
- **Dependencies:** `_sd-common.h`.
- **Integration role:** Shared numeric protocol map for DHCP encode/decode.
- **Risks:** External protocol churn vs hardcoded constants; private-use and deprecated options can be misused.
- **Study notes:** Use as canonical option-code dictionary in this codebase.

## FILE: `sources/base-system/systemd/src/systemd/sd-dhcp-relay.h`
- **Purpose:** DHCP relay API for upstream/downstream interface management and relay-agent options.
- **Important symbols/config:** `sd_dhcp_relay` and `sd_dhcp_relay_interface` lifecycles, server address/port config, downstream circuit-id/VSS settings, start/stop per interface.
- **Dependencies:** `_sd-common.h`, forward refs (`sd_event`, `in_addr`, `iovec`).
- **Integration role:** Exposes programmable DHCP relay behavior to higher-level network services.
- **Risks:** Interface role misconfiguration (upstream/downstream) can break forwarding/security.
- **Study notes:** Pay attention to per-interface vs global relay settings split.

## FILE: `sources/base-system/systemd/src/systemd/sd-dhcp-server-lease.h`
- **Purpose:** Minimal public handle type for DHCP server lease objects.
- **Important symbols/config:** `sd_dhcp_server_lease` opaque type with ref/unref + cleanup helper.
- **Dependencies:** `_sd-common.h`.
- **Integration role:** Provides ownership abstraction without exposing lease internals.
- **Risks:** Sparse API implies most operations are elsewhere; easy to assume missing capabilities.
- **Study notes:** Track where this type is consumed/returned in implementation headers.

## FILE: `sources/base-system/systemd/src/systemd/sd-dhcp-server.h`
- **Purpose:** DHCPv4 server configuration and control API.
- **Important symbols/config:** lifecycle (`new/start/stop`), pool config, lease times, static lease setup, service-type and option setters, event callback (`LEASE_CHANGED`).
- **Dependencies:** `netinet/in.h`, `_sd-common.h`, `sd-dhcp-lease.h`.
- **Integration role:** Enables embedded DHCP server behavior in system components.
- **Risks:** Misconfigured pools/router/options can break clients; persistent lease file path handling affects state durability.
- **Study notes:** Understand precedence between default/server-type-specific setter APIs.

## FILE: `sources/base-system/systemd/src/systemd/sd-dhcp6-client.h`
- **Purpose:** DHCPv6 client control API with IAID/DUID, option requests, PD/address request controls.
- **Important symbols/config:** event enum (`SD_DHCP6_CLIENT_EVENT_*`), DUID setters/getters, IAID/FQDN/request options, prefix delegation toggles, attach/start/stop/event integration.
- **Dependencies:** `_sd-common.h`, forward refs to `sd_event`, `sd_device`, DHCPv6 option/lease types.
- **Integration role:** IPv6 autoconfiguration client interface in network stack.
- **Risks:** Complex config matrix (information-request vs address/prefix delegation); protocol-state mismatch risk.
- **Study notes:** Model requested option set and lease outputs together for troubleshooting.

## FILE: `sources/base-system/systemd/src/systemd/sd-dhcp6-lease.h`
- **Purpose:** DHCPv6 lease inspection API (timers, addresses, PD prefixes, DNS/NTP/SIP/FQDN/captive portal/vendor options).
- **Important symbols/config:** iterator-based address/PD traversal, lifetime/timestamp getters, ancillary option extractors.
- **Dependencies:** `_sd-common.h`, forward refs (`in6_addr`, `sd_dns_resolver`, `sd_dhcp6_option`).
- **Integration role:** Consumer-facing readout of DHCPv6 negotiation results.
- **Risks:** Iterator misuse can skip data; timebase handling (`clockid_t`) needs consistency.
- **Study notes:** Prefer reset/next/get pattern exactly as defined for both address and PD iterators.

## FILE: `sources/base-system/systemd/src/systemd/sd-dhcp6-option.h`
- **Purpose:** Public constructor and ownership API for DHCPv6 option objects.
- **Important symbols/config:** `sd_dhcp6_option_new(option,data,len,enterprise_id,ret)`, ref/unref.
- **Dependencies:** `_sd-common.h`, re-exports `sd-dhcp6-protocol.h`.
- **Integration role:** Building custom options for DHCPv6 client requests.
- **Risks:** Enterprise-option semantics can be misapplied for non-vendor options.
- **Study notes:** Check caller-side option code and payload format against RFC type requirements.

## FILE: `sources/base-system/systemd/src/systemd/sd-dhcp6-protocol.h`
- **Purpose:** DHCPv6 option code registry mapped to RFCs/IANA.
- **Important symbols/config:** large `SD_DHCP6_OPTION_*` enum covering standard and modern extensions.
- **Dependencies:** `_sd-common.h`.
- **Integration role:** Numeric protocol constants used by DHCPv6 encode/decode and policy code.
- **Risks:** Very broad table; easy to pick wrong related code (similar names).
- **Study notes:** Treat as authoritative lookup; verify option applicability by message type elsewhere.

## FILE: `sources/base-system/systemd/src/systemd/sd-dlopen.h`
- **Purpose:** Macro API to embed ELF `.note.dlopen` metadata for optional runtime `dlopen()` dependencies.
- **Important symbols/config:** `SD_ELF_NOTE_DLOPEN(...)`, priority constants (`required/recommended/suggested`), JSON payload embedding macros.
- **Dependencies:** `stdint.h`; standalone C/C++ wrappers (does not depend on `_sd-common.h`).
- **Integration role:** Makes hidden runtime deps discoverable by packaging/tooling.
- **Risks:** Macro only supports up to 5 SONAME args; malformed string literals can generate invalid JSON note content.
- **Study notes:** This is metadata generation, not dynamic loading logic itself.

## FILE: `sources/base-system/systemd/src/systemd/sd-dns-resolver.h`
- **Purpose:** Accessor API for DNS resolver data objects (from DNR-style DHCP options).
- **Important symbols/config:** `sd_dns_alpn_flags` capability bits (`DO53`, `h2`, `h3`, `dot`, `doq`), address/priority/port/path getters.
- **Dependencies:** `_sd-common.h`, forward refs `in_addr`/`in6_addr`.
- **Integration role:** Structured resolver endpoint metadata passed from DHCP lease APIs.
- **Risks:** ALPN flag semantics are capability hints, not guaranteed runtime success.
- **Study notes:** Connect these objects to DHCP lease getters (`get_dnr`) for end-to-end flow.

## FILE: `sources/base-system/systemd/src/systemd/sd-event.h`
- **Purpose:** Generic event loop API (I/O, timers, signals, child, inotify, pressure, defer/post/exit hooks).
- **Important symbols/config:** `SD_EVENT_DEFAULT`, source enable states, priorities, `sd_event_add_*` family, `sd_event_source_*` controls, watchdog and ratelimit controls.
- **Dependencies:** signal/epoll/inotify/signalfd/wait/time headers, `_sd-common.h`.
- **Integration role:** Core async runtime used by many other APIs (`sd-bus`, DHCP, LLDP, devices).
- **Risks:** Source ownership and floating semantics are subtle; callback ordering depends on priorities and state transitions.
- **Study notes:** Master `prepare/wait/dispatch` lifecycle and source configuration APIs first.

## FILE: `sources/base-system/systemd/src/systemd/sd-future.h`
- **Purpose:** Future/fiber async abstraction layered on `sd-event`, including cooperative I/O wrappers.
- **Important symbols/config:** `sd_future_ops`, `sd_future_state_t`, callback/priority/cancel APIs, fiber creation/yield/await/suspend/resume, timeout helper macros.
- **Dependencies:** socket/poll/time forward types, `_sd-common.h`, `sd_event` forward declaration.
- **Integration role:** Higher-level async composition mechanism for event-driven code.
- **Risks:** Fiber context assumptions; blocking calls outside fiber wrappers can deadlock responsiveness; priority/cancel semantics require discipline.
- **Study notes:** Inspect how `sd_fiber_*` I/O wrappers map to nonblocking event integration.

## FILE: `sources/base-system/systemd/src/systemd/sd-gpt.h`
- **Purpose:** Public GPT partition type GUID constants/flags, including architecture-specific root/usr/verity/signature mappings.
- **Important symbols/config:** many `SD_GPT_*` `sd_id128_t` constants, `SD_GPT_ROOT_NATIVE` compile-time selection blocks, partition attribute flags.
- **Dependencies:** `_sd-common.h`, `sd-id128.h`.
- **Integration role:** Canonical GUID/flag vocabulary for partition auto-discovery and tooling.
- **Risks:** Architecture preprocessor logic is dense; wrong arch/endianness assumptions can pick wrong “native” GUID.
- **Study notes:** Focus on mapping table structure and flag semantics (`READ_ONLY`, `NO_AUTO`, `GROWFS`).

## FILE: `sources/base-system/systemd/src/systemd/sd-hwdb.h`
- **Purpose:** Hardware database query API (modalias/key-value lookup and enumeration).
- **Important symbols/config:** `sd_hwdb_new*`, `sd_hwdb_get`, seek/enumerate iteration + `SD_HWDB_FOREACH_PROPERTY` macro.
- **Dependencies:** `_sd-common.h`.
- **Integration role:** Exposes udev hwdb data to consumers.
- **Risks:** Iteration macro hides control flow; stale assumptions about key naming can cause lookup misses.
- **Study notes:** Prefer explicit `seek` + enumerate when debugging complex iteration behavior.

## FILE: `sources/base-system/systemd/src/systemd/sd-id128.h`
- **Purpose:** 128-bit identifier type and utility API (machine/boot/invocation IDs, formatting/parsing, set helpers).
- **Important symbols/config:** `sd_id128_t` union, `SD_ID128_MAKE`, string/UUID conversions, app-specific ID derivation, constant-format macros, inline equality/null checks.
- **Dependencies:** `string.h`, `_sd-common.h`.
- **Integration role:** Shared identity primitive across many APIs (`sd-gpt`, journald, bus, JSON).
- **Risks:** Macro-heavy formatting helpers can evaluate arguments multiple times; endian expectations for UUID formatting noted explicitly.
- **Study notes:** Track safe use of macros vs functions, especially in side-effect expressions.

## FILE: `sources/base-system/systemd/src/systemd/sd-ipv4acd.h`
- **Purpose:** IPv4 Address Conflict Detection API.
- **Important symbols/config:** events (`BIND`, `CONFLICT`), callback types, MAC/ifindex/ifname/address/timeouts, start/stop/bound state.
- **Dependencies:** `_sd-common.h`, `stdbool.h`, forward refs to `sd_event`, `ether_addr`, `in_addr`.
- **Integration role:** Conflict-probing component for link-local/static address workflows.
- **Risks:** Incorrect MAC/interface setup invalidates ACD behavior; reset-conflicts option changes conflict memory semantics.
- **Study notes:** Compare with `sd-ipv4ll` to understand layering (ACD vs full link-local manager).

## FILE: `sources/base-system/systemd/src/systemd/sd-ipv4ll.h`
- **Purpose:** IPv4 link-local address manager API (with conflict handling).
- **Important symbols/config:** similar event/callback model as ACD, plus `set_address_seed`, `restart`, lifecycle controls.
- **Dependencies:** `_sd-common.h`, forward refs to `sd_event`, `ether_addr`, `in_addr`.
- **Integration role:** Provides RFC3927-style automatic LL addressing component.
- **Risks:** Restart/state transitions can race with external network config changes if not serialized.
- **Study notes:** Distinguish deterministic seeding (`set_address_seed`) from random selection behavior.

## FILE: `sources/base-system/systemd/src/systemd/sd-journal.h`
- **Purpose:** Journald client API for logging and journal browsing/querying.
- **Important symbols/config:** `sd_journal_print/send` families (with location macros), open flags, cursor/time seek, match/disjunction/conjunction, iteration macros, fd/event integration.
- **Dependencies:** `sys/uio.h`, `syslog.h`, `_sd-common.h`, `sd-id128.h`.
- **Integration role:** Both emit path (application logs) and read path (journal querying/monitoring).
- **Risks:** Macro overrides of logging functions can surprise wrappers; ownership of returned buffers varies; query combinator misuse can yield unexpected filters.
- **Study notes:** Learn two domains separately: write API and read/query API.

## FILE: `sources/base-system/systemd/src/systemd/sd-json.h`
- **Purpose:** Immutable JSON variant system with parsing, formatting, building, mutation helpers, and object dispatch-to-struct logic.
- **Important symbols/config:** `sd_json_variant` type family, parse/format flags, builder macros (`SD_JSON_BUILD_*`), dispatch tables/callbacks, normalization/sorting/filtering helpers.
- **Dependencies:** `fcntl.h`, `stdio.h`, `_sd-common.h`, `sd-id128.h`.
- **Integration role:** Internal/public structured data substrate used by other APIs (e.g., `sd-bus` dump JSON, LLDP describe).
- **Risks:** Extremely macro/vararg heavy; type coercion rules can be subtle; permissive/strict dispatch flags materially change validation behavior.
- **Study notes:** Start with variant lifecycle + parse/format, then builder macros, then dispatch framework.

## FILE: `sources/base-system/systemd/src/systemd/sd-lldp-rx.h`
- **Purpose:** LLDP receiver API and neighbor database inspection.
- **Important symbols/config:** `sd_lldp_rx_event_t`, receiver lifecycle and event-loop integration, neighbor retrieval, parsed high-level getters, low-level TLV iterator APIs.
- **Dependencies:** `_sd-common.h`, `sd-lldp.h` (exported), forward refs (`sd_event`, `ether_addr`).
- **Integration role:** Network topology discovery input for management components.
- **Risks:** Neighbor DB limits/filter settings can hide peers; TLV iteration misuse may miss multi-valued attributes.
- **Study notes:** Use high-level getters first, then TLV APIs for vendor/private extensions.

## FILE: `sources/base-system/systemd/src/systemd/sd-lldp-tx.h`
- **Purpose:** LLDP transmitter API for advertising local link-layer/system metadata.
- **Important symbols/config:** multicast mode enum, interface binding, identity/capability/VLAN/MUD URL setters, `sd_lldp_tx_describe` to JSON.
- **Dependencies:** `_sd-common.h`, `sd-json.h`, `sd-lldp.h`, forward refs (`sd_event`, `ether_addr`).
- **Integration role:** Outbound LLDP announcement companion to RX APIs.
- **Risks:** Incorrect capability/mode settings can misrepresent node role on network.
- **Study notes:** Pair with RX header to understand full LLDP ingest/emit pipeline.

