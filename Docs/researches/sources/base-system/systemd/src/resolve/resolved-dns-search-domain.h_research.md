# Research: sources/base-system/systemd/src/resolve/resolved-dns-search-domain.h

Source group: `group-008790-a2c1a98cd0ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `resolved-dns-dnssec.c`
**Purpose**
- Implements most DNSSEC verification logic in `resolved`: RRset signature validation, DNSKEY↔DS chaining, NSEC/NSEC3 negative proof evaluation, wildcard proof checks, and string mappings for DNSSEC result/verdict enums.

**Important symbols / configuration**
- Limits and guards: `VERIFY_RRS_MAX=256`, `MAX_KEY_SIZE`, `SKEW_MAX` (1h10m), `NSEC3_ITERATIONS_MAX=100`.
- Crypto backends (under `#if HAVE_OPENSSL`): RSA (`dnssec_rsa_verify*`), ECDSA (`dnssec_ecdsa_verify*`), Ed25519 (`dnssec_eddsa_verify*`).
- Core entry points:
  - `dnssec_verify_rrset()`, `dnssec_verify_rrset_search()`
  - `dnssec_verify_dnskey_by_ds()`, `dnssec_verify_dnskey_by_ds_search()`
  - `dnssec_nsec3_hash()`, `dnssec_nsec_test()`
  - `dnssec_test_positive_wildcard()`
- Helper mappings: `algorithm_to_implementation_id()`, `digest_to_hash_md()`, `nsec3_hash_to_hash_md()`.
- Non-OpenSSL fallback returns `-EOPNOTSUPP` for all DNSSEC operations.

**Dependencies**
- Heavy use of resolver internals: `dns-answer`, `dns-domain`, `dns-rr`, `dns-type`.
- OpenSSL via `crypto-util.h` + `sym_*` wrappers and runtime `dlopen_libcrypto()`.
- Utility modules: sorting (`typesafe_qsort`), memstream serialization, endian/byte helpers, bitmap tests for RR type bitmaps.

**Integration role**
- This is the DNSSEC trust-validation engine used by transaction/query flow to decide secure/insecure/bogus outcomes.
- Mutates validated RR metadata (`ttl`, `expiry`, wildcard/source label-skip fields) after successful signature checks.
- Supplies NSEC/NSEC3 classification (`FOUND`, `NODATA`, `NXDOMAIN`, `OPTOUT`, etc.) used downstream for authenticated denial-of-existence.

**Risks / edge cases**
- Complex RFC-sensitive logic (wildcards, opt-out, parent-vs-child proofs) is correctness-critical and hard to reason about.
- Uses policy-based `-EOPNOTSUPP` both for unknown algorithm and host crypto policy-disabled algorithm; callers must interpret correctly.
- Time-skew window may admit/reject borderline signatures; depends on local clock correctness.
- Defensive limits reduce DoS risk but can reject unusual real-world data (e.g., high NSEC3 iteration zones).

**Study notes**
- Read in order: `dnssec_verify_rrset_search()` → `dnssec_verify_rrset()` → `dnssec_rrset_serialize_sig()` → algorithm-specific verify.
- For negative answers, follow `dnssec_nsec_test()` and `dnssec_test_nsec3()` carefully; these encode most subtle DNSSEC semantics.
- Compare behavior comments with referenced RFC sections in code comments (4035/4034/5155/9276).

---

## `resolved-dns-dnssec.h`
**Purpose**
- Public DNSSEC interface and enum contract for resolver modules.

**Important symbols / configuration**
- `DnssecResult` and `DnssecVerdict` enums define validation outcomes.
- Limits: `DNSSEC_INVALID_MAX=5`, `DNSSEC_VALIDATION_MAX=64`, `DNSSEC_HASH_SIZE_MAX`.
- Declares APIs for RRset validation, DNSKEY↔DS validation, NSEC/NSEC3 checks, wildcard proof checks.
- Declares string table lookups for result/verdict conversion.

**Dependencies**
- Depends on forward declarations in `resolved-forward.h` and shared DNS RR/answer types.

**Integration role**
- Used by transaction/query layers to consume DNSSEC results and expose them in status/reporting.

**Risks / edge cases**
- Multiple result stages are layered (raw RRset vs search-level vs transaction-level); callers must not conflate them.

**Study notes**
- Keep enum comments in sync mentally with where values are produced (`dnssec_verify_rrset`, `dnssec_verify_rrset_search`, transaction logic).

---

## `resolved-dns-query.c`
**Purpose**
- Orchestrates end-to-end query lifecycle: candidate scope selection, transaction fan-out, timeouts, answer merge/acceptance, CNAME redirection, and synthetic/static/hosts/hook integration.

**Important symbols / configuration**
- Limits: `QUERIES_MAX=2048`, `AUXILIARY_QUERIES_MAX=64`, `CNAME_REDIRECTS_MAX=16`.
- Main flow:
  - `dns_query_new()` validates/mangles question.
  - `dns_query_go()` tries static records, `/etc/hosts`, hooks, then network scopes.
  - `dns_query_ready()` decides when to accept a winning candidate.
  - `dns_query_accept()` merges transaction results and computes final flags.
- Candidate mechanics:
  - `dns_query_candidate_*` manage per-scope transactions and search-domain iteration.
  - Expedited partial-success timeout via `on_candidate_timeout`.
- CNAME chain handling:
  - `dns_query_process_cname_one()/many()`, `dns_query_cname_redirect()`.

**Dependencies**
- Core collaborators: `DnsScope`, `DnsTransaction`, `Manager`, hooks, search domains, synthesis modules.
- Uses event loop (`sd-event`) and collection types (`Set`, list macros).

**Integration role**
- Central resolver control plane between client-facing requests and scope/transaction execution.
- Bridges DNSSEC/auth/confidential flags from transactions into query-level reply flags.

**Risks / edge cases**
- State-machine complexity (`block_ready`, generations, candidate unlink/abandon) can cause subtle ordering bugs.
- Partial answer merge may mix authenticated and unauthenticated sources; code intentionally downgrades flags when mixed.
- CNAME restart behavior is nuanced and loop-limited; incorrect handling could produce false NODATA or loop errors.

**Study notes**
- Trace one request through: `dns_query_go_scopes()` → candidate setup/go → transaction callbacks → `dns_query_ready()` → `dns_query_accept()`.
- Pay attention to how query flags are masked/derived (`validate_and_mangle_query_flags`, `dns_query_reply_flags_make`).

---

## `resolved-dns-query.h`
**Purpose**
- Defines `DnsQuery` and `DnsQueryCandidate` data models plus query API surface.

**Important symbols / configuration**
- `DnsQueryCandidate`: per-scope execution unit (`transactions`, timeout source, current search domain, generation).
- `DnsQuery`: full request context (questions, flags, answers, protocol/family, redirect history, client metadata, hook state).
- Declares lifecycle and processing functions (`dns_query_new/go/ready/free`, CNAME handlers, reply-flag helpers).

**Dependencies**
- Ties together many forward-declared resolver entities (`Manager`, `DnsScope`, `DnsTransaction`, `DnsPacket`, streams, service browser structs).

**Integration role**
- Struct fields are the shared contract across query, transaction, scope, and manager codepaths.

**Risks / edge cases**
- Many bit/flag fields encode security semantics across redirects (`previous_redirect_*`); misuse can misreport authentication/confidentiality.

**Study notes**
- Map each field to where it is written/read in `resolved-dns-query.c` to understand invariants.

---

## `resolved-dns-scope.c`
**Purpose**
- Implements DNS scope abstraction (global/link/delegate + protocol/family): routing suitability, packet emission/socket setup, transaction reuse, multicast memberships, conflict handling, and mDNS announcements.

**Important symbols / configuration**
- Multicast timing/rate limits:
  - `MULTICAST_RATELIMIT_INTERVAL_USEC`, `MULTICAST_RATELIMIT_BURST`
  - resend time bounds for LLMNR.
- Scope lifecycle: `dns_scope_new/free()`.
- Routing decisions:
  - `dns_scope_good_domain()`, `dns_scope_good_key()`
  - helpers for link-local/subnet reverse lookups and special-use-domain refusal.
- Network I/O:
  - `dns_scope_emit_udp()`, `dns_scope_socket_udp/tcp()`.
- Conflict/announcement:
  - `dns_scope_check_conflicts()`, `dns_scope_notify_conflict()`
  - `dns_scope_announce()`, DNS-SD service record install/remove.

**Dependencies**
- Depends on manager/link/delegate/server, DNS cache/zone, transaction/query modules, socket helpers, JSON utilities.

**Integration role**
- Decides *where* queries run and *how* packets are sent per protocol.
- Provides local authoritative behavior for LLMNR/mDNS zone answers and conflict signaling.

**Risks / edge cases**
- Domain routing heuristics are policy-heavy (`.local`, single-label, default-route, route-only domains); behavior differences can be surprising.
- Socket binding and interface selection logic is subtle, especially for local/nonlocal destination handling.
- Conflict and announcement timing depends on event scheduling and rate limiting.

**Study notes**
- Start with `dns_scope_good_domain()` to understand protocol routing policy.
- Then inspect emission/socket code to see transport constraints (MTU, PMTUD, multicast handling).

---

## `resolved-dns-scope.h`
**Purpose**
- Declares `DnsScope` structure, match/origin enums, and scope APIs.

**Important symbols / configuration**
- `DnsScopeMatch` ordering (`NO`, `LAST_RESORT`, `MAYBE`, `YES_BASE+n`) is central to candidate selection.
- `DnsScope` includes cache, zone, transaction indexes, rate limit, timeouts, and event sources.
- Exposes APIs for routing checks, sockets/emission, conflict handling, DNS-SD announcements, JSON dump.

**Dependencies**
- Pulls in cache/zone and forward-resolver types.

**Integration role**
- Contract consumed by query orchestration and transaction execution.

**Risks / edge cases**
- Multiple transaction indexes (`transactions_by_key` + list) require consistent maintenance by transaction code.

**Study notes**
- Treat `DnsScope` as policy + transport + local-authority container.

---

## `resolved-dns-search-domain.c`
**Purpose**
- Manages search-domain objects/lists for system, link, and delegate contexts (create, unlink, mark/sweep updates, find, JSON dump).

**Important symbols / configuration**
- `dns_search_domain_new()` normalizes names and enforces per-owner max counts.
- List mutation helpers:
  - `dns_search_domain_unlink()`
  - `dns_search_domain_mark_all()`, `dns_search_domain_unlink_marked()`
  - `dns_search_domain_move_back_and_unmark()` (ordering adjustments).
- Lookup/export: `dns_search_domain_find()`, `dns_search_domain_dump_to_json()`.

**Dependencies**
- Uses DNS domain normalization utilities and owner structs (`Manager`, `Link`, `DnsDelegate`).

**Integration role**
- Supplies ordered domain suffix data used by scope routing and query candidate search-domain iteration.

**Risks / edge cases**
- Recursive helpers (`unlink_all`, `unlink_marked`, `mark_all`) are simple but rely on list integrity.
- Ordering semantics (`move_back_and_unmark`) affect search behavior and therefore resolution outcomes.

**Study notes**
- Understand `route_only` and list order; those feed directly into scope/query routing decisions.

---

## `resolved-dns-search-domain.h`
**Purpose**
- Declares `DnsSearchDomain` type, ownership model, and manipulation APIs.

**Important symbols / configuration**
- `DnsSearchDomainType`: system/link/delegate ownership.
- Flags: `marked`, `route_only`, `linked`.
- Inline helper `DNS_SEARCH_DOMAIN_NAME()` for nullable name access.

**Dependencies**
- Uses resolver forward types and list macros.

**Integration role**
- Shared object contract for manager/link/delegate/scope/query modules.

**Risks / edge cases**
- Lifecycle correctness depends on ref/unref + explicit unlink discipline.

**Study notes**
- Pair with `resolved-dns-search-domain.c` to track ownership transitions and list placement effects.

