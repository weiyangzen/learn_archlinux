# Research: sources/base-system/systemd/src/resolve/resolved-dns-delegate-gperf.gperf

Source group: `group-008789-07cfd6c800bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `resolved-bus.c`
**Purpose**
- Implements `org.freedesktop.resolve1.Manager` D-Bus API surface for `systemd-resolved`: query methods, mutable link config methods, DNS-SD registration, delegate lookup, and runtime/statistics operations.
- Bridges async DNS engine (`DnsQuery`) to bus request/reply lifecycle.

**Important symbols / configuration**
- Query lifecycle helpers: `dns_query_new_for_bus`, `dns_query_bus_track`, `dns_query_steal_request`, `reply_query_state`.
- Method handlers: `bus_method_resolve_hostname/address/record/service` and corresponding `*_complete` callbacks.
- Service-resolution fanout: `resolve_service_hostname`, `resolve_service_all_complete`, auxiliary queries.
- Object model: `resolve_vtable[]`, `manager_object`, `manager_connect_bus()`.
- Permissions: `bus_verify_polkit_async()` for `ResetStatistics`, `FlushCaches`, `ResetServerFeatures`, `RegisterService`.

**Dependencies**
- Heavy coupling to `resolved-dns-query`, `resolved-manager`, `resolved-link-bus`, `resolved-dnssd`, `resolved-dns-delegate-bus`, and sd-bus helpers.
- Uses shared error namespace (`BUS_ERROR_*`) and DNSSEC/rcode formatting helpers.

**Integration role**
- Primary external control plane for resolved via D-Bus.
- Emits property changes and tracks client disconnect to abort in-flight queries.
- Exposes subordinate bus objects (`link_object`, `dnssd_object`, `dns_delegate_object`).

**Risks**
- Complex async ownership (`TAKE_PTR`, auxiliary queries, stolen bus request) can cause subtle double-reply or leak bugs if modified incorrectly.
- Error mapping is broad; new `DnsTransactionState` values must be mapped in `reply_query_state`.
- Large nested message construction (service/TXT/address tuples) is schema-sensitive.

**Study notes**
- Start from `resolve_vtable` signatures, then map each method to `*_complete`.
- Track invariants: only one reply per request, bus-track abort semantics, CNAME restart path (`DNS_QUERY_CNAME`).

---

## `resolved-bus.h`
**Purpose**
- Public interface for bus integration of resolved manager and DNS-server tuple marshalling helpers.

**Important symbols**
- `manager_object` declaration.
- `manager_connect_bus()`, `manager_send_changed_strv()`, `manager_send_changed(...)`.
- `bus_dns_server_append()` shared by manager/delegate bus properties.
- `bus_property_get_resolve_support()` getter contract.

**Dependencies / integration**
- Included by other bus-facing units (notably delegate bus module) to reuse common marshalling/logging.

**Risks / study notes**
- Header is thin; main risk is ABI drift if tuple formats change without synchronized callers/vtable signatures.

---

## `resolved-conf.c`
**Purpose**
- Parses resolved configuration from file, credentials, and kernel cmdline; applies precedence and fallback behavior.

**Important symbols / configuration**
- Parsers: `config_parse_dns_servers`, `config_parse_search_domains`, `config_parse_dns_stub_listener_extra`, `config_parse_dns_cache_max`, `config_parse_record_types`.
- Precedence flow: `manager_parse_config_file()` → file/drop-ins → credentials (only if no explicit config) → kernel cmdline override.
- Fallback toggles: `read_resolv_conf`, `need_builtin_fallbacks`.
- Build-time feature clamps: disables DNSSEC/DNS-over-TLS options when compiled without support.

**Dependencies**
- `conf-parser`, `proc-cmdline`, server/domain parsers in `resolved-manager`, `resolved-dns-*` types.

**Integration role**
- Establishes runtime resolver policy before query path starts (servers, domains, cache limits, refused types, stub listeners).

**Risks**
- Multiple sources mutate same lists; ordering bugs can silently alter effective DNS behavior.
- Parser functions intentionally log-and-ignore many bad values; misconfiguration may be non-fatal but hard to notice.

**Study notes**
- Focus on `read_resolv_conf` state transitions to understand why `/etc/resolv.conf` or credentials are ignored.

---

## `resolved-conf.h`
**Purpose**
- Declares config parsing API and parser prototypes for resolved.

**Important symbols**
- `ResolveConfigSource` enum (`FILE`, `NETWORKD`, `DBUS`).
- `manager_parse_config_file()`.
- `resolved_gperf_lookup()` hook.
- `CONFIG_PARSER_PROTOTYPE(...)` declarations for all custom parse handlers.

**Integration role**
- Interface contract between parser table (gperf) and implementation in `resolved-conf.c`.

**Risks / study notes**
- Keep enum values and parser prototypes synchronized with parser tables and manager fields.

---

## `resolved-dns-browse-services.c`
**Purpose**
- Implements mDNS service browsing/subscription over varlink, including continuous querying and TTL-based maintenance.

**Important symbols / behavior**
- Query cadence: `mdns_calculate_next_query_delay()` (RFC 6762 exponential backoff to hourly steady state).
- TTL refresh states: `DnsRecordTTLState` and `mdns_maintenance_next_time()/jitter()`.
- Browser lifecycle: `dns_subscribe_browse_service()`, `dns_browse_services_restart()`, `dns_browse_services_purge()`.
- Cache-driven updates and notifications: `mdns_browser_revisit_cache()`, `mdns_manage_services_answer()`, `sd_varlink_notify()` payloads (`added`/`removed`).

**Dependencies**
- DNS query/cache/scope manager modules, `sd-event`, `sd-varlink`, JSON builder (`sd-json`).

**Integration role**
- Maintains per-client `DnsServiceBrowser` state keyed by varlink link; translates cache/answer deltas into structured update events.

**Risks**
- Time/event scheduling complexity (reset/add/set_time) can cause duplicate or missed refreshes.
- Service removal loop mutates list while iterating; correctness depends on list macros/usage pattern.
- Multi-family behavior relies on extra cache revisit after cache-originated answers.

**Study notes**
- Trace one subscription end-to-end: subscribe → scheduled query → cache revisit → JSON notification → maintenance queries.

---

## `resolved-dns-browse-services.h`
**Purpose**
- Declares mDNS browse-service data structures and APIs shared with manager/query code.

**Important symbols**
- `DnsRecordTTLState` enum (80/85/90/95/100% TTL checkpoints).
- `DnssdDiscoveredService` and `DnsServiceBrowser` structs (event source, rr/question pointers, flags, ifindex, lists).
- API set: subscribe, revisit cache, unsolicited update handlers, purge/restart, add/update/match helpers.

**Integration role**
- Type contract for browse-service subsystem and its interaction with manager/cache/query.

**Risks / study notes**
- Struct fields (`link` userdata, `schedule_event`, `dns_services` list) are ownership-sensitive; free paths must stay aligned with `.c`.

---

## `resolved-dns-cache.c`
**Purpose**
- Core DNS cache implementation: positive/negative caching, TTL/stale handling, lookup semantics (including CNAME/DNAME/NSEC/NXDOMAIN logic), and export/debug.

**Important symbols / configuration**
- Cache bounds: `CACHE_TTL_MAX_USEC` (2h), stale answer clamp `CACHE_STALE_TTL_MAX_USEC` (30s), weird rcode TTL (SERVFAIL 10s).
- Item model: `DnsCacheItem` with `until` vs `until_valid`, auth/confidential flags, dnssec result, owner metadata.
- Mutation path: `dns_cache_put()` with `dns_cache_put_positive/negative`, `dns_cache_remove_previous`.
- Lookup path: `dns_cache_lookup()` with `dns_cache_get_by_key_follow_cname_dname_nsec()`.
- mDNS-specific helpers: conflict detection and shared-record packet export.

**Dependencies**
- `dns-answer`, `dns-rr`, `dns-packet`, `prioq`, `hashmap`, DNSSEC helpers, time utilities.

**Integration role**
- Shared cache engine for unicast DNS and mDNS scopes; feeds resolver fast-path and browse-service cache revisits.

**Risks**
- Negative caching correctness depends on SOA/NSEC handling and auth checks; regressions can poison cache behavior.
- Mixed primary/non-primary entry policy is subtle; wrong changes can degrade DNSSEC/wildcard/nonexistence proofs.
- `until` (stale retention window) vs `until_valid` (true TTL expiry) must remain semantically distinct.

**Study notes**
- Read `dns_cache_put()` and `dns_cache_lookup()` together; most policy is encoded in their interplay and query flags (`NO_STALE`, `CLAMP_TTL`, `REQUIRE_PRIMARY`).

---

## `resolved-dns-cache.h`
**Purpose**
- Public API and limits for DNS cache subsystem.

**Important symbols**
- `DnsCache` struct (`by_key`, `by_expiry`, hit/miss counters, `cache_max`).
- Limits: `DEFAULT_CACHE_MAX=4096`, `CACHE_MAX_UPPER_LIMIT`.
- APIs: flush/prune/put/lookup/conflict/export/dump/size/expiry checks.

**Integration role**
- Used by scopes/manager/query and browse-service modules.

**Risks / study notes**
- Header exposes mutable struct; callers can misuse counters/limits if not disciplined.

---

## `resolved-dns-delegate-bus.c`
**Purpose**
- Exposes `DnsDelegate` objects on D-Bus (`org.freedesktop.resolve1.DnsDelegate`) with fallback object lookup/enumeration.

**Important symbols**
- Property getters: `property_get_dns`, `property_get_current_dns_server`, `property_get_domains`.
- Object resolution: `dns_delegate_object_find()`, `dns_delegate_node_enumerator()`.
- Path helpers: `dns_delegate_bus_path()`.
- Vtable/object: `dns_delegate_vtable`, `dns_delegate_object`.

**Dependencies**
- Reuses `bus_dns_server_append()` from manager bus module.
- Reads delegates from manager hashmap.

**Integration role**
- Provides per-delegate observability on bus and allows manager methods (`GetDelegate`/`ListDelegates`) to reference stable object paths.

**Risks**
- Path encode/decode must stay consistent across manager and delegate modules.
- Enumeration iterates full delegate set; scaling depends on delegate count cap elsewhere.

**Study notes**
- Pair with `resolved-bus.c` methods `GetDelegate`/`ListDelegates` for full API picture.

---

## `resolved-dns-delegate-bus.h`
**Purpose**
- Declarations for delegate D-Bus object and bus-path helper.

**Important symbols**
- `dns_delegate_object`.
- `dns_delegate_bus_path(const DnsDelegate *d)`.

**Integration role**
- Shared interface between delegate bus implementation and manager bus methods.

**Risks / study notes**
- Minimal; correctness hinges on path prefix stability.

---

## `resolved-dns-delegate-gperf.gperf`
**Purpose**
- Gperf dispatch table for `[Delegate]` config keys in `.dns-delegate` files.

**Important symbols / mapping**
- `Delegate.DNS` → `config_parse_delegate_dns_servers`
- `Delegate.Domains` → `config_parse_delegate_domains`
- `Delegate.DefaultRoute` → `config_parse_tristate` to `offsetof(DnsDelegate, default_route)`
- `Delegate.FirewallMark` → `config_parse_unsigned` to `offsetof(DnsDelegate, fwmark)`

**Dependencies / integration**
- Consumed via `resolved_dns_delegate_gperf_lookup()` in delegate loader parse path.

**Risks / study notes**
- Any new Delegate keys must be added here and backed by parser/field support.

---

## `resolved-dns-delegate.c`
**Purpose**
- Implements delegate lifecycle, file loading, DNS server/domain parsing, and server rotation for delegate-specific DNS scopes.

**Important symbols / configuration**
- Limits: `DNS_DELEGATES_MAX`, search dirs `CONF_PATHS_STRV("systemd/dns-delegate.d")`.
- Lifecycle: `dns_delegate_new/free`, `manager_load_delegates`, `dns_delegate_load`.
- Runtime server selection: `dns_delegate_set_dns_server`, `dns_delegate_get_dns_server`, `dns_delegate_next_dns_server`.
- Config parsers: `config_parse_delegate_dns_servers`, `config_parse_delegate_domains`.

**Dependencies**
- `dns_scope_new` (delegate scope), DNS server/search-domain modules, conf parser infrastructure, filesystem config enumeration.

**Integration role**
- Adds independent unicast DNS routing domains/scopes beyond global/link scopes; entries are surfaced on D-Bus via delegate-bus module.

**Risks**
- Parser duplicate handling and “unmark” behavior depend on external mark/flush workflow assumptions.
- Server switch flushes cache unless stale retention enabled; behavior changes performance and freshness tradeoffs.
- Filename-derived delegate ID is security/validity gate; path parsing errors prevent loading.

**Study notes**
- Follow load path: enumerate `.dns-delegate` files → validate ID from filename → parse Delegate section/drop-ins → insert into manager hashmap/scope.

