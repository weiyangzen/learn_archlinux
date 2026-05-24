# Research: sources/base-system/systemd/src/resolve/resolved-socket-graveyard.c

Source group: `group-008794-e32d76415d18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/resolve/resolved-manager.c`
- Purpose: Core orchestrator for `systemd-resolved` runtime state, event wiring, transport I/O, hostname handling, cache/feature resets, and DNS configuration notifications.
- Important symbols/configuration: `manager_new/start/free`, `manager_process_link/address/route`, `on_network_event`, `manager_dispatch_reload_signal`, `manager_recv/send/write`, `manager_dump_dns_configuration_json`, `manager_send_dns_configuration_changed`, `SEND_TIMEOUT_USEC`.
- Dependencies: Heavy use of `sd-event`, `sd-netlink`, `sd-network`, varlink, and almost all resolver subsystems (`link`, `scope`, `server`, `query`, `transaction`, `dnssec`, `dnssd`, `stub`, etc.).
- Integration role: Acts as the cross-module coordination hub; most subsystem updates (netlink, hostname, clock change, reload, varlink monitoring) converge here.
- Risks: Very high coupling and side-effect density; reload/event ordering bugs can produce stale scopes/servers; JSON diff-based notification path can be expensive under frequent updates; interface inference fallback logic can mis-associate packets in edge cases.
- Study notes: Trace `manager_new()` startup sequence, then follow `on_network_event()` and `manager_send_dns_configuration_changed()` to understand dynamic reconfiguration propagation.

## `sources/base-system/systemd/src/resolve/resolved-manager.h`
- Purpose: Defines `Manager` state model and exported manager APIs.
- Important symbols/configuration: `Manager` struct fields for links/scopes/servers/transactions/stubs/varlink/statistics/cache settings; constants `MANAGER_SEARCH_DOMAINS_MAX`, `MANAGER_DNS_SERVERS_MAX`, `EXTRA_CMSG_SPACE`.
- Dependencies: Forward-declared resolver types plus systemd event/netlink/varlink types.
- Integration role: Contract surface between manager core and all other resolve components.
- Risks: Struct is large and mutable; implicit invariants across fields are easy to violate during future refactors.
- Study notes: Read alongside `manager_new/free` to map ownership and lifetime for each field.

## `sources/base-system/systemd/src/resolve/resolved-mdns.c`
- Purpose: mDNS runtime handling: socket setup, packet receive path, query answering, cache updates, conflict/tiebreak, goodbye processing.
- Important symbols/configuration: `manager_mdns_start/stop/maybe_stop`, `on_mdns_packet`, `mdns_scope_process_query`, `mdns_do_tiebreak`, `mdns_should_reply_using_unicast`, `MDNS_PORT` usage.
- Dependencies: DNS packet/question/answer/scope/transaction modules, link state, event loop, socket helpers.
- Integration role: Implements multicast DNS behavior for per-link scopes and feeds both cache and active transactions.
- Risks: RFC edge-case complexity (legacy unicast, probe tie-break, goodbye TTL rewrite); permissive caching of unsolicited data requires careful validation.
- Study notes: Follow packet branch split (`validate_reply` vs `validate_query`) and how it affects cache, transaction completion, and browse notifications.

## `sources/base-system/systemd/src/resolve/resolved-mdns.h`
- Purpose: Public mDNS manager API and constants.
- Important symbols/configuration: `MDNS_PORT`, `MDNS_ANNOUNCE_DELAY`, start/stop/socket accessor prototypes.
- Dependencies: `resolved-forward.h`.
- Integration role: Minimal interface for manager and scope code to control mDNS sockets.
- Risks: Small surface; main risk is API drift versus implementation semantics.
- Study notes: Use as quick index before reading `resolved-mdns.c`.

## `sources/base-system/systemd/src/resolve/resolved-resolv-conf.c`
- Purpose: Ingest system `/etc/resolv.conf` and generate managed resolv.conf variants (`uplink`, `stub`), plus mode detection.
- Important symbols/configuration: `manager_read_resolv_conf`, `manager_write_resolv_conf`, `manager_check_resolv_conf`, `resolv_conf_mode`, `PRIVATE_*_RESOLV_CONF`, `MAXNS` behavior.
- Dependencies: DNS server/domain list management, file/stat helpers, atomic temp-file/rename utilities.
- Integration role: Bridge between resolved internal DNS state and traditional libc resolver configuration files.
- Risks: Own-file detection mistakes could cause feedback loops; non-53 servers are dropped from generated file; parse failures clear current imported system servers/domains.
- Study notes: Track mark/unmark flow (`dns_server_mark_all` + `unlink_marked`) to understand incremental updates.

## `sources/base-system/systemd/src/resolve/resolved-resolv-conf.h`
- Purpose: Header for resolv.conf read/write/check APIs and mode enum.
- Important symbols/configuration: `ResolvConfMode` (`UPLINK/STUB/STATIC/FOREIGN/MISSING`), string-table lookup declarations.
- Dependencies: Forward declarations only.
- Integration role: Shared mode/type contract used by manager JSON dump and startup checks.
- Risks: Enum interpretation must stay aligned with `resolv_conf_mode()` implementation.
- Study notes: Useful for mapping mode strings in external API outputs.

## `sources/base-system/systemd/src/resolve/resolved-socket-graveyard.c`
- Purpose: Keeps recently retired UDP sockets alive briefly to absorb late replies and avoid ICMP port-unreachable side effects.
- Important symbols/configuration: `manager_add_socket_to_graveyard`, `manager_socket_graveyard_process/clear`, `SOCKET_GRAVEYARD_USEC`, `SOCKET_GRAVEYARD_MAX`.
- Dependencies: Event loop I/O sources, manager-owned linked list accounting.
- Integration role: Defensive transport behavior used by transaction layer when rotating/closing sockets.
- Risks: Lazy cleanup (no dedicated timer) means cleanup depends on subsequent activity; FD pressure if churn is high, mitigated by max cap.
- Study notes: Review list bookkeeping (`socket_graveyard_oldest`, count invariants) for correctness.

## `sources/base-system/systemd/src/resolve/resolved-socket-graveyard.h`
- Purpose: Declares `SocketGraveyard` struct and graveyard management APIs.
- Important symbols/configuration: struct fields (`deadline`, `io_event_source`, list links) and add/process/clear functions.
- Dependencies: list macros and forward declarations.
- Integration role: Data model for the graveyard feature.
- Risks: Low; mostly structural.
- Study notes: Pair with `manager_free()` to confirm teardown path.

## `sources/base-system/systemd/src/resolve/resolved-static-records.c`
- Purpose: Loads local static RR JSON drop-ins from `systemd/resolve/static.d/` and serves them during lookup.
- Important symbols/configuration: `manager_static_records_lookup/flush`, internal `manager_static_records_read`, `STATIC_RECORDS_RECHECK_USEC`, inode-based reload suppression.
- Dependencies: `sd-json`, conf file discovery, DNS RR/answer types, hashmap/set utilities.
- Integration role: Extends local authoritative-like answers (similar intent to `/etc/hosts`, but RR-rich).
- Risks: Invalid/malformed files are skipped with warnings; semantics are additive per owner name, not full DNS zone delegation behavior.
- Study notes: Understand file masking/order via `conf_files_list_nulstr_full()` and how per-name answer aggregation is built.

## `sources/base-system/systemd/src/resolve/resolved-static-records.h`
- Purpose: Public API for static record lookup/flush.
- Important symbols/configuration: `manager_static_records_lookup`, `manager_static_records_flush`.
- Dependencies: forward declarations.
- Integration role: Lets query path consult static records without exposing parser internals.
- Risks: Minimal.
- Study notes: Check callers to see precedence relative to cache and upstream lookup.

## `sources/base-system/systemd/src/resolve/resolved-timeouts.h`
- Purpose: Central timeout/retry/jitter constants for DNS/LLMNR/mDNS transactions.
- Important symbols/configuration: `DNS_TRANSACTION_ATTEMPTS_MAX`, `LLMNR_TRANSACTION_ATTEMPTS_MAX`, `MDNS_TRANSACTION_ATTEMPTS_MAX`, `dns_transaction_attempts_max()`, `TRANSACTION_UDP_TIMEOUT_USEC`, `TRANSACTION_TCP_TIMEOUT_USEC`.
- Dependencies: protocol enums and query flag definitions.
- Integration role: Shapes resolver latency/retry strategy across protocols.
- Risks: Constant tuning impacts both responsiveness and load; protocol-specific semantics (e.g., continuous mDNS query cap) can surprise maintainers.
- Study notes: Cross-check where `dns_transaction_attempts_max()` is consumed in transaction scheduling.

## `sources/base-system/systemd/src/resolve/resolved-util.c`
- Purpose: Utility to derive/normalize publishable hostnames from system hostname.
- Important symbols/configuration: `resolve_system_hostname`, first-label extraction, IDNA decode path, localhost rejection.
- Dependencies: hostname helpers, DNS label/domain helpers, optional libidn2, UTF-8 validation.
- Integration role: Feeds manager hostname state (`full`, `llmnr`, `mdns`) and conflict-handling logic.
- Risks: Behavior changes when IDN library is unavailable; strict validation can reject unusual hostnames.
- Study notes: Follow caller fallback path in `manager_watch_hostname()` for robustness behavior.

## `sources/base-system/systemd/src/resolve/resolved-util.h`
- Purpose: Declaration for hostname resolution utility.
- Important symbols/configuration: `resolve_system_hostname`.
- Dependencies: none beyond include guard.
- Integration role: Tiny shared utility interface.
- Risks: None beyond API/behavior mismatch.
- Study notes: N/A.

## `sources/base-system/systemd/src/resolve/resolved-varlink.c`
- Purpose: Implements varlink RPC/streaming interfaces for resolution, monitoring, service browsing, statistics, and DNS configuration observation.
- Important symbols/configuration: method handlers (`ResolveHostname/Address/Service/Record`, `BrowseServices`, `SubscribeQueryResults`, `SubscribeDNSConfiguration`, dumps/resets), completion callbacks, `reply_query_state`, polkit verification, disconnect handlers.
- Dependencies: varlink server APIs, DNS query/transaction modules, JSON builders, polkit async helper, service-browse subsystem.
- Integration role: Primary programmatic interface for clients (`resolvectl`/other consumers) and monitoring clients.
- Risks: Complex async lifecycle (main + auxiliary queries + disconnect); subscription resource management and monitor start/stop transitions are sensitive.
- Study notes: Start with `manager_varlink_init()` then trace one method end-to-end (`vl_method_resolve_hostname` -> query -> completion reply).

## `sources/base-system/systemd/src/resolve/resolved-varlink.h`
- Purpose: Varlink init/teardown API.
- Important symbols/configuration: `manager_varlink_init`, `manager_varlink_done`.
- Dependencies: forward declarations.
- Integration role: Hook points used by manager startup/shutdown.
- Risks: Low.
- Study notes: Verify called from `manager_start()` and `manager_free()`.

## `sources/base-system/systemd/src/resolve/resolved.c`
- Purpose: `systemd-resolved` daemon entrypoint and process setup.
- Important symbols/configuration: `run()`, `service_parse_argv`, privilege drop (`CAP_NET_RAW`, `CAP_NET_BIND_SERVICE`), runtime dir setup, `manager_new/start`, event loop.
- Dependencies: service/main helpers, MAC init, capability/user utilities, manager and resolv.conf modules.
- Integration role: Bootstraps daemon lifecycle and hands off to event-driven manager.
- Risks: Startup ordering/capability assumptions; failures before/after privilege drop have different recovery characteristics.
- Study notes: Good top-level map for understanding initialization phases.

## `sources/base-system/systemd/src/resolve/resolved.conf.in`
- Purpose: Template/default configuration file for `resolved.conf`.
- Important symbols/configuration: `[Resolve]` keys (`DNS`, `FallbackDNS`, `Domains`, `DNSSEC`, `DNSOverTLS`, `MulticastDNS`, `LLMNR`, cache/stub/static-record settings, `RefuseRecordTypes`).
- Dependencies: Build-time substitutions (`{{...}}`) for defaults.
- Integration role: Documents and seeds runtime defaults/user-facing tuning surface.
- Risks: Operators may misread commented examples as active config; interaction between global and per-link DNS settings is non-obvious.
- Study notes: Map each key to corresponding `Manager` fields and parser behavior for impact analysis.

## `sources/base-system/systemd/src/resolve/test-dns-answer.c`
- Purpose: Unit tests for `dns-answer` operations and invariants.
- Important symbols/configuration: tests for add/match/find_soa/merge/extend/remove/copy/move/dname-check/dump/order_by_scope; `DEFINE_TEST_MAIN`.
- Dependencies: DNS answer/resource record/key modules and test utilities.
- Integration role: Regression safety net for core data-structure semantics used by resolver logic.
- Risks: Strong functional coverage of answer operations, but no concurrency/integration timing coverage here.
- Study notes: Use these tests as executable documentation for expected `DnsAnswer` matching/removal semantics and flag behavior.

