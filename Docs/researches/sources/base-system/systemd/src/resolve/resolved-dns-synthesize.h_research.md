# Research: sources/base-system/systemd/src/resolve/resolved-dns-synthesize.h

Source group: `group-008791-1540600371b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `resolved-dns-server.c`
- **Purpose:** Owns `DnsServer` lifecycle and server-selection behavior for system, fallback, link, and delegate DNS servers; tracks server capability health and dynamically downgrades/recovers feature levels (UDP/EDNS0/DO/TLS).
- **Important symbols/config:** `dns_server_new/unlink/reset_features`, `dns_server_possible_feature_level`, `dns_server_adjust_opt`, `manager_get_dns_server/next/set`; grace/backoff constants `DNS_SERVER_FEATURE_GRACE_PERIOD_*`, retry threshold `DNS_SERVER_FEATURE_RETRY_ATTEMPTS`; config source handling (`RESOLVE_CONFIG_SOURCE_FILE` vs D-Bus-persisted).
- **Dependencies:** `resolved-manager`, `resolved-link`, `resolved-dns-delegate`, `resolved-dns-cache`, `resolved-dns-scope`, `dns-packet`, `socket-util`, `sd-event`, `sd-json`, optional `resolved-dnstls` under `ENABLE_DNS_OVER_TLS`.
- **Integration role:** Central “health policy” layer between transactions and transport: packet outcomes feed into server feature state; selected server controls cache flushing, scope behavior, and emitted config/state JSON.
- **Risks:** Heuristic downgrades may mask intermittent network faults as capability issues; accessibility probing caches a tri-state and can become stale until reset; many state flags/counters create subtle interactions (e.g., strict DNSSEC/DoT modes limiting downgrade paths).
- **Study notes:** Trace call graph around `dns_server_packet_*` + `dns_server_possible_feature_level()` first; then study manager server rotation and reload GC (`mark/unlink`) to understand live reconfiguration behavior.

### `resolved-dns-server.h`
- **Purpose:** Declares `DnsServer` model, feature-level taxonomy, and manager/server APIs used across resolved.
- **Important symbols/config:** `DnsServerType`, `DnsServerFeatureLevel`, feature predicates (`_IS_EDNS0/_IS_TLS/_IS_DNSSEC/_IS_UDP`), `DnsServer` fields (counters, packet anomaly flags, grace timers, `accessible` tri-state), public APIs for parsing, selection, feature reset, JSON dump.
- **Dependencies:** Forward types from `resolved-forward.h`; DoT structures from `resolved-dnstls.h`; list primitives and conf enums.
- **Integration role:** Contract surface for server health/selection logic shared by manager, transactions, stub, and status/introspection paths.
- **Risks:** Bitfield-heavy state and mutable counters make correctness dependent on disciplined call ordering from other modules.
- **Study notes:** Keep this header open while reading `resolved-dns-server.c`; it encodes the state machine vocabulary.

### `resolved-dns-stream.c`
- **Purpose:** Implements event-driven DNS stream transport (TCP and optional TLS), including read/write framing, timeout handling, fast-open fallback, and stream teardown.
- **Important symbols/config:** `DNS_STREAMS_MAX`, `DNS_QUERIES_PER_STREAM`, `dns_stream_new`, `dns_stream_write_packet`, `on_stream_io`, `dns_stream_identify`, `dns_stream_complete`, `dns_stream_disconnect_all`.
- **Dependencies:** `sd-event`, `dns-packet`, `ordered-set`/`set`, `resolved-manager`, `resolved-dns-server`, optional `resolved-dnstls`.
- **Integration role:** Shared transport substrate for normal DNS TCP lookups, LLMNR TCP, and stub TCP sessions; feeds parsed packets to protocol-specific callbacks.
- **Risks:** Complex partial-read/write state (`n_read/n_written`, queued packets) can regress under edge I/O conditions; completion callbacks may trigger cascading list mutations (handled via refs/restart loops).
- **Study notes:** Focus on `on_stream_io()` state transitions and when `dns_stream_update_io()` is required after packet consumption.

### `resolved-dns-stream.h`
- **Purpose:** Declares stream types, timeouts, and `DnsStream` structure/API.
- **Important symbols/config:** timeout macros (`DNS_STREAM_*_TIMEOUT_USEC`), `DnsStreamType` (`LOOKUP`, `LLMNR_SEND/RECV`, `STUB`), `DNS_STREAM_WRITE_TLS_DATA`, stream fields for socket metadata, TLS event override, queues, callbacks, query association.
- **Dependencies:** `dns-packet`, socket helpers, sparse-endian, DoT definitions.
- **Integration role:** Cross-module interface used by transaction engine and stub listener to share one stream abstraction.
- **Risks:** Multiple subsystem ownership modes (transaction vs stub) in one struct increases accidental misuse risk.
- **Study notes:** Map each `DnsStreamType` to its callback pair in implementation before modifying behavior.

### `resolved-dns-stub.c`
- **Purpose:** Implements local DNS stub/proxy listeners (UDP/TCP), query intake/validation, forwarding strategy (normal vs bypass), and reply synthesis/patching back to clients.
- **Important symbols/config:** listener setup (`manager_dns_stub_start/stop`, `manager_dns_stub_fd*`), query pipeline (`dns_stub_process_query`, `dns_stub_query_complete`), reply builders (`dns_stub_make_reply_packet`, `dns_stub_add_reply_packet_body`, `dns_stub_finish_reply_packet`), duplicate suppression map keyed by packet header.
- **Dependencies:** DNS core types (`dns-question/answer/rr/packet`), query/transaction modules, stream module, capability and socket utilities, `sd-event`, `sd-id128` for NSID.
- **Integration role:** Front-door of `systemd-resolved` for local clients; mediates policy like RD required, no AXFR, optional DNSSEC bypass on proxy/DO requests; bridges client semantics with internal query engine.
- **Risks:** Security-sensitive socket policy split (main stub locked to loopback, proxy more permissive) must remain correct; bypass reply patching must avoid propagating untrusted AD/CD semantics; duplicate detection hashes only header + sender tuple.
- **Study notes:** Read in order: socket creation policy, `dns_stub_process_query`, then completion/reply path; that gives full request lifecycle.

### `resolved-dns-stub.h`
- **Purpose:** Declares stub listener modes and extra-listener model/API.
- **Important symbols/config:** `DnsStubListenerMode` bitmask (`NO/UDP/TCP/YES`), `DnsStubListenerExtra` fields (`family/address/port`, event sources, per-listener duplicate map), `dns_stub_listener_extra_port()` defaulting to 53.
- **Dependencies:** manager forward declarations and address utilities.
- **Integration role:** Configuration/state interface for main and additional stub endpoints.
- **Risks:** Extra listeners can bind non-local addresses (`freebind` in `.c`), so configuration mistakes widen exposure.
- **Study notes:** Pair with `manager_dns_stub_fd_extra()` implementation to understand capability and bind constraints.

### `resolved-dns-synthesize.c`
- **Purpose:** Generates local synthetic DNS answers (localhost, own hostnames, `_gateway`, `_outbound`, `_localdnsstub`, reverse PTRs) without upstream resolution.
- **Important symbols/config:** `dns_synthesize_answer`, `dns_synthesize_family`, `dns_synthesize_protocol`, env gate `shall_synthesize_own_hostname_rrs()` via `SYSTEMD_RESOLVED_SYNTHESIZE_HOSTNAME`.
- **Dependencies:** DNS answer/question/RR helpers, hostname/domain helpers, local network discovery (`local_addresses`, `local_gateways`, `local_outbounds`), manager hostnames and rtnl context.
- **Integration role:** Fast-path authoritative local responses and special-name policy enforcement (including NXDOMAIN for blocked/reserved patterns), reducing upstream traffic and shaping local semantics.
- **Risks:** Behavior depends on runtime interface/address discovery; environment-gated hostname synthesis can change expectations; mixed NXDOMAIN vs NODATA semantics require careful interpretation.
- **Study notes:** Track return conventions carefully (`1` found, `0` no synthesis, `-ENXIO` NXDOMAIN intent) because callers map these into final DNS rcodes.

### `resolved-dns-synthesize.h`
- **Purpose:** Public declarations for synthesis family/protocol selection and answer generation.
- **Important symbols/config:** `dns_synthesize_family`, `dns_synthesize_protocol`, `dns_synthesize_answer`, `shall_synthesize_own_hostname_rrs`.
- **Dependencies:** only forward declarations (`resolved-forward.h`).
- **Integration role:** Thin API used by query/response path to invoke local synthesis consistently.
- **Risks:** Minimal in header itself; semantic risks live in caller interpretation of return codes.
- **Study notes:** Use as quick index for locating synthesis decision points in the resolver pipeline.

