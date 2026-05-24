# Research: sources/base-system/systemd/src/resolve/test-dns-packet-append.c

Source group: `group-008795-3187b581d643`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/resolve/test-dns-cache.c`

- **Purpose:** Behavioral test suite for `resolved-dns-cache` covering insert, lookup, eviction, pruning, conflict detection, export, and dump/JSON serialization paths.
- **Important symbols/configuration:** `DnsCache`, `PutArgs`, `mk_put_args()`, `cache_put()`, `answer_add_a()/answer_add_cname()/answer_add_opt()`, `DEFAULT_CACHE_MAX`, `DNS_CACHE_MODE_YES`, `SD_RESOLVED_*` query flags, `DNS_ANSWER_CACHEABLE`, `DNS_ANSWER_SHARED_OWNER`.
- **Key tested policy points:**  
  - Caching allowed/denied by class/type/rcode (`SUCCESS`, `NXDOMAIN`, `SERVFAIL`, `REFUSED`).  
  - TTL behavior (zero TTL non-cache/removal, pruning over time, expiry prediction).  
  - mDNS-specific merging semantics for shared-owner records and update/removal behavior.  
  - Cache size enforcement (`cache_max`) and eviction timing.  
  - Lookup semantics (`ANY` misses, newest response wins, multiple RRs retained, returned flags/rcode).  
  - Serialization correctness via `dns_cache_dump()`, `dns_cache_dump_to_json()`, and raw packet export of shared mDNS data.
- **Dependencies:** Core resolver internals (`dns-answer`, `dns-packet`, `dns-rr`, `resolved-dns-cache`, `resolved-dns-dnssec`), JSON (`sd-json`), file/temp utilities, time utilities, and the systemd test framework macros (`ASSERT_*`, `TEST`, `DEFINE_TEST_MAIN`).
- **Integration role:** Guards cache correctness for `systemd-resolved` query processing and mDNS announcement reuse; helps prevent regressions in negative caching, TTL handling, and protocol-specific behavior.
- **Risks/fragility:**  
  - Time-based tests (`sleep(2)`) can be flaky under slow/loaded CI.  
  - Byte/ordering assumptions are mostly strict; one test explicitly handles nondeterministic key order, others may still be brittle to internal representation changes.  
  - Tests assert nuanced policy (e.g., cache admission for non-matching answer key/type) that can surprise maintainers if undocumented elsewhere.
- **Study notes:** Read this alongside `resolved-dns-cache.c` to map each `TEST(...)` block to cache admission/lookup branches; the `PutArgs` helper effectively documents the canonical cache insertion call contract.

---

## `sources/base-system/systemd/src/resolve/test-dns-packet-append.c`

- **Purpose:** Wire-format conformance tests for DNS packet construction/mutation routines, with exact byte-for-byte assertions.
- **Important symbols/configuration:** `dns_packet_set_flags`, `dns_packet_new_query`, `dns_packet_append_key`, `dns_packet_append_question`, `dns_packet_append_opt`, `dns_packet_truncate_opt`, `dns_packet_patch_max_udp_size`, `dns_packet_dup`, `dns_packet_append_answer`; protocol constants (`DNS_PROTOCOL_DNS/LLMNR/MDNS`), header flag bit helpers (`BIT_QR`, `BIT_RD`, etc.).
- **Key tested coverage:**  
  - Protocol-dependent flag behavior (RD/CD/TC differences across DNS, mDNS, LLMNR).  
  - Question/key encoding and name compression pointers.  
  - OPT record generation (UDP size, DO bit, extended rcode, NSID) and later mutation/truncation.  
  - Duplication preserving exact packet bytes.  
  - RR encoding for many types (`A`, `NS`, `CNAME`, `HINFO`, `PTR`, `MX`, `TXT`, `LOC`, `SRV`, `NAPTR`, `RRSIG`, `SVCB`).  
  - Boundary/error path: overly long label causing `-EINVAL` without partial packet corruption.
- **Dependencies:** Resolver packet/record/question/answer libraries (`dns-packet`, `dns-rr`, `dns-question`, `dns-answer`, `dns-type`), intrusive list helpers (`list.h`) for TXT/SVCB parameter chains, logging, and test framework.
- **Integration role:** Acts as a low-level interoperability guardrail for outgoing resolver packets and generated DNS answers; ensures resolver output remains RFC-compatible at the byte level.
- **Risks/fragility:**  
  - Extremely strict byte fixtures can break on legitimate internal encoding/refactoring changes (especially compression choices).  
  - Manual construction of variable-length RDATA (TXT/SVCB/NAPTR/RRSIG) is error-prone and hard to maintain.  
  - Debug helper `dump_packet_data()` indicates expected troubleshooting complexity for encoding regressions.
- **Study notes:** Best used as an executable catalog of expected wire layouts per RR type; when modifying encoders, update tests only after validating RFC intent, not just matching new bytes.

