# Research: sources/base-system/systemd/src/resolve/resolved-gperf.gperf

Source group: `group-008793-e1d49c33b7f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `resolved-dnstls.c`
- **Purpose:** Implements DNS-over-TLS stream lifecycle in `resolved` (TLS connect, handshake progression, encrypted read/write, shutdown, and OpenSSL context init/free).
- **Important symbols/config:** `dnstls_stream_connect_tls`, `dnstls_stream_on_io`, `dnstls_stream_shutdown`, `dnstls_stream_writev`, `dnstls_stream_read`, `dnstls_manager_init`; compile-gated by `ENABLE_DNS_OVER_TLS && HAVE_OPENSSL`; enforces TLS >= 1.2 and disables TLS compression.
- **Dependencies:** OpenSSL (`SSL`, `SSL_CTX`, `BIO`, `X509_VERIFY_PARAM`) via `sym_*` wrappers, `DnsStream`, `DnsServer`, `Manager`, epoll event flags, `dns_stream_writev`.
- **Integration role:** Bridges nonblocking `DnsStream` I/O with OpenSSL memory BIO buffering; reuses TLS sessions via `server->dnstls_data.session`; feeds desired epoll direction through `stream->dnstls_events`.
- **Risks/edge cases:** Complex WANT_READ/WANT_WRITE transitions; must flush BIO write buffer consistently; shutdown path ref/unref balance is delicate; certificate verification only enforced in strict `DNS_OVER_TLS_YES` mode.
- **Study notes:** Track `handshake`, `shutdown`, `write_buffer`, and `buffer_offset` state transitions to understand retry behavior.

### `resolved-dnstls.h`
- **Purpose:** Declares DNS-over-TLS data attachments and API surface for manager/server/stream objects.
- **Important symbols/config:** `DnsTlsManagerData`, `DnsTlsServerData`, `DnsTlsStreamData`, `DNSTLS_STREAM_CLOSED`; guarded by `ENABLE_DNS_OVER_TLS` and `HAVE_OPENSSL`.
- **Dependencies:** `resolved-forward.h` for opaque type refs; OpenSSL types embedded in structs.
- **Integration role:** Shared contract between TLS implementation and other resolver modules.
- **Risks/edge cases:** Build-time hard failure if OpenSSL absent but DNS-over-TLS header used.
- **Study notes:** `DnsTlsStreamData` fields map directly to the state machine in `resolved-dnstls.c`.

### `resolved-etc-hosts.c`
- **Purpose:** Parses `/etc/hosts`, caches entries, and answers matching DNS queries authoritatively from that cache.
- **Important symbols/config:** `ETC_HOSTS_RECHECK_USEC` (2s throttling), `etc_hosts_parse`, `manager_etc_hosts_read`, `manager_etc_hosts_lookup`, `strip_localhost`; dual maps `by_address`/`by_name` plus `no_address`.
- **Dependencies:** DNS core types (`DnsQuestion`, `DnsAnswer`, RR helpers), hashmaps/sets, file/stat/time/event utilities.
- **Integration role:** Fast local override path before network resolution; supports A/AAAA and PTR behavior with canonical-name handling.
- **Risks/edge cases:** Only first query name is considered (`dns_question_first_name`); invalid hostnames/addresses are skipped with warnings; localhost stripping is conditional and intentionally conservative.
- **Study notes:** Canonical name is the first hostname seen for an address; `0.0.0.0`/`::` are treated as explicit “name has no address” mappings.

### `resolved-etc-hosts.h`
- **Purpose:** Declares `/etc/hosts` cache structures and lookup/parse API.
- **Important symbols/config:** `EtcHosts`, `EtcHostsItemByAddress`, `EtcHostsItemByName`, `manager_etc_hosts_lookup`.
- **Dependencies:** `in-addr-util.h`, `resolved-forward.h`.
- **Integration role:** Interface used by manager code to maintain and query hosts-file-derived records.
- **Risks/edge cases:** Caller must ensure lifecycle (`etc_hosts_clear`) and refresh policy are respected.
- **Study notes:** Structure layout explains the bidirectional lookup strategy used in `.c`.

### `resolved-forward.h`
- **Purpose:** Central forward declarations for resolver subsystem types/enums.
- **Important symbols/config:** Opaque declarations for `Manager`, `DnsStream`, `DnsServer`, `DnsQuestion`, `HookQuery`, etc.
- **Dependencies:** `conf-parser-forward.h`, `shared-forward.h`.
- **Integration role:** Reduces include coupling and compile cost across resolve module.
- **Risks/edge cases:** Mismatch between forward declarations and concrete definitions can cause subtle compile issues.
- **Study notes:** Useful map of major resolver object model.

### `resolved-gperf.gperf`
- **Purpose:** Generates keyword lookup table for `[Resolve]` config keys and parser handlers.
- **Important symbols/config:** Maps keys like `Resolve.DNS`, `Resolve.DNSOverTLS`, `Resolve.ReadEtcHosts`, `Resolve.DNSSEC` to `config_parse_*` functions and `Manager` offsets/default args.
- **Dependencies:** `conf-parser.h`, `resolved-manager.h`, parser helpers.
- **Integration role:** Entry point for parsing `resolved.conf` into `Manager` runtime settings.
- **Risks/edge cases:** Wrong offset/parser pairing would silently misconfigure runtime behavior.
- **Study notes:** `Resolve.DNSOverTLS` and `Resolve.ReadEtcHosts` here connect directly to logic in other files in this group.

### `resolved-hook.c`
- **Purpose:** Implements external resolution hooks over Varlink (`/run/systemd/resolve.hook`) with dynamic discovery, filtering, querying, and winner selection.
- **Important symbols/config:** `Hook`, `HookQuery`, `HookQueryCandidate`; `HOOK_IDLE_CONNECTIONS_MAX`; `manager_hook_discover`, `hook_acquire_filter`, `hook_test_filter`, `manager_hook_query`; env toggle `SYSTEMD_RESOLVED_HOOK`.
- **Dependencies:** `sd-varlink`, `sd-json`, event loop, DNS question/answer serialization, sets/hashmaps/ratelimit.
- **Integration role:** Optional pre/side resolution extension point where external services can provide/override answers (`rcode` + RR set).
- **Risks/edge cases:** Stale sockets and reconnect churn (mitigated by ratelimit); hook ordering tie-break uses socket-path lexical order; malformed hook JSON gets dropped and candidate removed.
- **Study notes:** Filter semantics are subtle: `filter_domains == NULL` means “no filter”, empty set means “match nothing”.

### `resolved-hook.h`
- **Purpose:** Public API for hook query orchestration and query object cleanup.
- **Important symbols/config:** `HookCompleteCallback`, `manager_hook_query`, `hook_query_free`.
- **Dependencies:** `resolved-forward.h`.
- **Integration role:** Used by manager/query path to launch asynchronous hook fan-out.
- **Risks/edge cases:** Callback contract depends on async completion and object lifetime discipline.
- **Study notes:** `HookQuery` stays opaque intentionally; behavior is defined in `.c`.

### `resolved-link-bus.c`
- **Purpose:** Implements D-Bus object/methods/properties for per-link DNS configuration (`org.freedesktop.resolve1.Link`).
- **Important symbols/config:** Property getters for DNS, domains, DNSSEC, DoT, scope mask; setters `SetDNS`, `SetDNSEx`, `SetDomains`, `SetLLMNR`, `SetMulticastDNS`, `SetDNSOverTLS`, `SetDNSSEC`, `SetDNSSECNegativeTrustAnchors`, `Revert`; async polkit checks.
- **Dependencies:** `sd-bus`, polkit helpers, link/server/domain modules, manager notification/resolv.conf update helpers.
- **Integration role:** Main runtime control plane for external clients to inspect/mutate unmanaged link state and trigger scope/config recalculation.
- **Risks/edge cases:** Mutations rejected for loopback/managed links; some apply paths clear/rebuild lists and can drop prior state on partial parse/apply failure; input limits enforced for domains/NTAs.
- **Study notes:** `DNSEx` variants carry richer server tuple data (including port/name info) than legacy `DNS`.

### `resolved-link-bus.h`
- **Purpose:** Declares link D-Bus object implementation and method handlers.
- **Important symbols/config:** `link_object`, `link_bus_path`, all `bus_link_method_set_*` and `revert`.
- **Dependencies:** `resolved-forward.h`.
- **Integration role:** Header bridge between bus registration and link-management logic.
- **Risks/edge cases:** Signature drift between vtable and function declarations would break DBus API.
- **Study notes:** Good index of supported per-link DBus operations.

### `resolved-link.c`
- **Purpose:** Core per-interface state machine: ingest networkd data, manage scopes, maintain DNS/search-domain/server settings, persist unmanaged overrides, and synthesize LLMNR/mDNS RRs for interface addresses.
- **Important symbols/config:** `Link` lifecycle (`link_new/free/update`), `link_allocate_scopes`, `link_add_rrs`, `link_relevant`, `link_set_dnssec_mode`, `link_set_dns_over_tls_mode`, `link_save_user/load_user`; limits in header apply.
- **Dependencies:** networkd (`sd-network`), netlink, DNS scope/server/domain modules, file/env parsing, logging.
- **Integration role:** Central glue between kernel/interface state and resolver behavior (unicast DNS routing, LLMNR/mDNS enablement, DNSSEC/DoT policy inheritance).
- **Risks/edge cases:** Managed/unmanaged transitions flush state; compile-time no-DoT/no-OpenSSL paths force-disable related settings; many conditional RR add/remove branches can be easy to regress.
- **Study notes:** `link_read_settings` merges networkd-derived config with stored user config only for unmanaged links; scope allocation can reset learned server features and flush global unicast cache when relevance flips.

### `resolved-link.h`
- **Purpose:** Declares `Link`/`LinkAddress` data model, limits, and per-link API.
- **Important symbols/config:** `LINK_SEARCH_DOMAINS_MAX`, `LINK_DNS_SERVERS_MAX`, `LINK_NEGATIVE_TRUST_ANCHORS_MAX`; fields for DNS servers/domains/scopes/support modes and persisted state metadata.
- **Dependencies:** address/network/resolve forward types.
- **Integration role:** Primary contract consumed by bus, manager, scope, and LLMNR/mDNS code.
- **Risks/edge cases:** Many cross-module invariants live in this struct (scope pointers, current server refs, managed flags).
- **Study notes:** Header layout helps trace which fields are “configured” vs “effective/inherited”.

### `resolved-llmnr.c`
- **Purpose:** Starts/stops LLMNR listeners and dispatches incoming UDP/TCP packets into resolver transaction/scope logic.
- **Important symbols/config:** `manager_llmnr_start/stop/maybe_stop`, socket constructors for IPv4/IPv6 UDP/TCP, `on_llmnr_packet`, `on_llmnr_stream`; port `5355`; TTL/hop-limit handling.
- **Dependencies:** sockets + `sd-event`, DNS packet/scope/transaction code, link support checks.
- **Integration role:** Provides LLMNR transport endpoints and runtime conflict handling; auto-disables globally when bind conflicts persist.
- **Risks/edge cases:** Another responder can force fallback behavior (`EADDRINUSE` path disables LLMNR support); shared-port behavior via `SO_REUSEADDR` may allow ambiguous multi-responder environments.
- **Study notes:** UDP handles both replies (transaction matching) and queries (scope query processing); TCP accepts into `DnsStream` receive mode.

### `resolved-llmnr.h`
- **Purpose:** Exposes LLMNR port constant and manager socket/control entry points.
- **Important symbols/config:** `LLMNR_PORT 5355`, `manager_llmnr_*_fd`, `manager_llmnr_start/stop/maybe_stop`.
- **Dependencies:** `resolved-forward.h`.
- **Integration role:** Small public surface for manager/link code to control LLMNR transport.
- **Risks/edge cases:** None beyond caller ordering/lifecycle.
- **Study notes:** Minimal API mirrors the four transport sockets plus lifecycle controls.

