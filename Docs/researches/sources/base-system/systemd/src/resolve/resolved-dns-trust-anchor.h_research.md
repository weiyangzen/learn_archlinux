# Research: sources/base-system/systemd/src/resolve/resolved-dns-trust-anchor.h

Source group: `group-008792-ae201422175d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/resolve/resolved-dns-transaction.c`
- **Purpose:** Core resolver transaction engine for DNS/LLMNR/mDNS: lifecycle, transport, retries, caching, and DNSSEC validation orchestration.
- **Important symbols/config:** `TRANSACTIONS_MAX`, `dns_transaction_new/go/free/gc/complete`, `dns_transaction_process_reply`, `dns_transaction_emit_udp/tcp`, `dns_transaction_request_dnssec_keys`, `dns_transaction_validate_dnssec`.
- **Dependencies:** Heavy coupling to `DnsScope`, `Manager`, `DnsServer`, `DnsPacket`, `DnsAnswer`, cache/zone/trust-anchor modules, event loop (`sd-event`), TCP stream + TLS support.
- **Integration role:** Sits between query/candidate logic and network I/O; short-circuits via trust-anchor/zone/cache before network; reports server feature feedback and DNSSEC verdicts back to manager/server state.
- **Risks:** Very high state-machine complexity (`PENDING/VALIDATING/...`), retry+downgrade branches can be subtle, GC safety relies on `block_gc` and notify-set hygiene, DNSSEC downgrade/private-TLD exceptions are security-sensitive.
- **Study notes:** Trace one path end-to-end (`dns_transaction_go` → emit → `process_reply` → DNSSEC aux txns → `complete`) and separately map error/retry paths (`SERVFAIL`, truncation, stream errors, timeouts).

## `sources/base-system/systemd/src/resolve/resolved-dns-transaction.h`
- **Purpose:** Public contract and state model for DNS transactions.
- **Important symbols/config:** `DnsTransactionState`, `DNS_TRANSACTION_IS_LIVE`, `DnsTransactionSource`, `struct DnsTransaction` fields for answer metadata, transport state, retry counters, DNSSEC aux links, and notification sets.
- **Dependencies:** Uses forward declarations across resolver subsystems (`DnsScope`, `DnsServer`, `DnsStream`, `DnsAnswer`, `DnsPacket`).
- **Integration role:** Shared schema used by resolver components (queries, scopes, DNSSEC, zone probing) to coordinate transaction behavior.
- **Risks:** Bitfields/flags semantics (`answer_query_flags`, `wait_for_answer`) are easy to misuse; callers must respect ownership and GC expectations.
- **Study notes:** Treat this as the authoritative glossary for fields referenced throughout `resolved-dns-transaction.c`.

## `sources/base-system/systemd/src/resolve/resolved-dns-trust-anchor.c`
- **Purpose:** Loads/manages DNSSEC trust anchors (positive DS/DNSKEY, negative trust anchors, revoked-anchor tracking).
- **Important symbols/config:** `trust_anchor_dirs` (`dnssec-trust-anchors.d`), built-in root DS digests (`root_digest2`, `root_digest3`), loaders for `.positive` / `.negative`, revocation handlers (`dns_trust_anchor_check_revoked`).
- **Dependencies:** Config file discovery/parsing, DNS RR/answer utilities, DNSSEC verification helpers.
- **Integration role:** Supplies authoritative bootstrap material for DNSSEC validation and downgrade decisions in transactions.
- **Risks:** Static built-in anchors can age; malformed local anchor files are tolerated (warn/ignore), which may hide admin mistakes; revocation handling is delicate and security-critical.
- **Study notes:** Focus on precedence rules: local files first, built-ins only when absent, and NTA parent-walk logic (`lookup_negative`).

## `sources/base-system/systemd/src/resolve/resolved-dns-trust-anchor.h`
- **Purpose:** Interface for trust-anchor store and queries.
- **Important symbols/config:** `DnsTrustAnchor { positive_by_key, negative_by_name, revoked_by_rr }`, lookup/check APIs.
- **Dependencies:** Resolver forward types (`DnsResourceKey`, `DnsResourceRecord`, `DnsAnswer`).
- **Integration role:** Minimal API boundary consumed by transaction DNSSEC code.
- **Risks:** Callers must interpret tri-state return patterns correctly (`0/1/<0`), especially for security decisions.
- **Study notes:** Pair with `.c` to understand exact meaning of “negative trust anchor” versus “no anchor found.”

## `sources/base-system/systemd/src/resolve/resolved-dns-zone.c`
- **Purpose:** Manages local zone records (mostly LLMNR/mDNS), lookup, probing, and conflict handling.
- **Important symbols/config:** `ZONE_MAX` (commented intent), `dns_zone_put/lookup/remove`, `DnsZoneItem` probe lifecycle (`probe_start/stop`, `notify`, `conflict`, `verify`), default SOA TTL behavior.
- **Dependencies:** Hashmaps/lists/sets, transaction engine for probing (`DNS_TYPE_ANY` queries), manager hooks for hostname conflict handling.
- **Integration role:** Acts as local authoritative source for transaction pre-network resolution and for mDNS/LLMNR name ownership defense.
- **Risks:** Probe/conflict races are possible if notifications or states drift; withdrawal/verification logic depends on transaction callbacks being timely.
- **Study notes:** Track `DnsZoneItemState` transitions (`PROBING → ESTABLISHED → VERIFYING/WITHDRAWN`) and where conflicts trigger hostname renaming.

## `sources/base-system/systemd/src/resolve/resolved-dns-zone.h`
- **Purpose:** Zone data model and API.
- **Important symbols/config:** `DnsZone`, `DnsZoneItem`, `DnsZoneItemState`, TTL macros `LLMNR_DEFAULT_TTL` and `MDNS_DEFAULT_TTL`.
- **Dependencies:** Forward resolver types and list infrastructure.
- **Integration role:** Shared contract used by resolver scopes, transaction prep, and DNS-SD registration flows.
- **Risks:** API exposes mutable zone/record operations; external callers must maintain consistency with probing rules.
- **Study notes:** Good quick map for what zone operations exist before diving into `.c` behavior.

## `sources/base-system/systemd/src/resolve/resolved-dnssd-bus.c`
- **Purpose:** D-Bus surface for DNS-SD registered-service objects, mainly per-service `Unregister` and `Conflicted` signaling.
- **Important symbols/config:** `bus_dnssd_method_unregister`, `dnssd_object_find`, `dnssd_node_enumerator`, `dnssd_vtable`, `dnssd_object`.
- **Dependencies:** `sd-bus`, Polkit helper (`bus_verify_polkit_async_full`), link scopes, zone manipulation, DNS-SD service store.
- **Integration role:** Bridges external clients to runtime DNS-SD service lifecycle; unregister removes RRs from mDNS scopes and re-announces goodbye.
- **Risks:** Authorization path must stay correct; partial failures during per-link cleanup are logged but service is still freed.
- **Study notes:** Check how object-path encoding (`/org/freedesktop/resolve1/dnssd/<id>`) aligns with service IDs from config filenames.

## `sources/base-system/systemd/src/resolve/resolved-dnssd-bus.h`
- **Purpose:** Header for DNS-SD D-Bus object implementation and unregister method.
- **Important symbols/config:** `extern const BusObjectImplementation dnssd_object;`, `bus_dnssd_method_unregister(...)`.
- **Dependencies:** Resolver forward declarations.
- **Integration role:** Allows manager/bus setup code to register DNS-SD object tree.
- **Risks:** Minimal; correctness depends on `.c` implementation.
- **Study notes:** Use as entry point for locating bus registration wiring.

## `sources/base-system/systemd/src/resolve/resolved-dnssd-gperf.gperf`
- **Purpose:** Generates fast keyword lookup table for `[Service]` config keys in `.dnssd` files.
- **Important symbols/config:** Maps `Service.Name/Type/SubType/Port/Priority/Weight/TxtText/TxtData` to parser functions and offsets.
- **Dependencies:** `conf-parser`, `resolved-dnssd.h`, generated `resolved_dnssd_gperf_lookup`.
- **Integration role:** Central parser dispatch used by `config_parse_many` in DNS-SD file loading.
- **Risks:** Key spelling is strict; adding new keys requires regenerating table and keeping parser signatures aligned.
- **Study notes:** Useful for understanding exactly which config directives are accepted.

## `sources/base-system/systemd/src/resolve/resolved-dnssd.c`
- **Purpose:** DNS-SD service loading, parsing, record construction (PTR/SRV/TXT), and conflict signaling.
- **Important symbols/config:** `DNSSD_SERVICE_DIRS`, `dnssd_load`, `dnssd_registered_service_load/free`, `dnssd_update_rrs`, config parsers (`config_parse_dnssd_*`), TXT item builders.
- **Dependencies:** Config framework, DNS name/RR helpers, zone integration, manager state (`mdns_hostname`, registered-services hashmap), D-Bus for conflict signals.
- **Integration role:** Converts `.dnssd` config/runtime registrations into concrete mDNS RRs consumed by zone/scopes and announced on links.
- **Risks:** Validation of names/types/TXT parsing is robust but permissive warnings may hide bad config; RR rebuild must stay in sync with hostname/specifier changes.
- **Study notes:** Follow data flow: file parse → `DnssdRegisteredService` fields → `dnssd_update_rrs` generated records → zone insertion/announcement elsewhere.

