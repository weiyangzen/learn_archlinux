# Research: sources/base-system/systemd/src/resolve/test-resolved-dummy-server.c

Source group: `group-008797-d90dbee944ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/resolve/test-dns-rr.c`
- **Purpose:** Comprehensive unit coverage for `DnsResourceKey`/`DnsResourceRecord` behavior: creation, matching, equality, string/JSON/wire serialization, redirect logic, TTL clamping, and DNSSEC-related helper semantics.
- **Important symbols/config:** `test_to_json_from_json()`, `add_svcb_param()`, `prepare_rrsig()`, `DNS_RESOURCE_RECORD_RDATA*` macros, many `dns_resource_key_match_*` and `dns_resource_record_equal()` subtype cases, `test_from_json()` negative parser matrix.
- **Dependencies:** `dns-packet.h`, `dns-rr.h`, `dns-type.h`, `sd-json.h`, `tests.h`.
- **Integration role:** Acts as the main contract test for resolver core data-model correctness; many higher layers rely on these equality/matching/serialization semantics.
- **Risks:** Very large, brittle test surface with many hardcoded literals; direct field mutation/refcount manipulation can become fragile if internals change; easy to miss behavior regressions in untested RR subfields.
- **Study notes:** Best read by functional blocks (key ops, record ops, per-RR-type equality, conversions, DNSSEC helpers) rather than linearly.

## `sources/base-system/systemd/src/resolve/test-dns-search-domain.c`
- **Purpose:** Tests lifecycle and list behavior of search domains at manager and link scope.
- **Important symbols/config:** `check_domains()`, `dns_search_domain_new/unlink/mark_all/move_back_and_unmark/unlink_marked/find`, limits `MANAGER_SEARCH_DOMAINS_MAX` and `LINK_SEARCH_DOMAINS_MAX`.
- **Dependencies:** `resolved-dns-search-domain.h`, `resolved-link.h`, `resolved-manager.h`, `strv.h`, `tests.h`.
- **Integration role:** Verifies ordering, marking, and limit enforcement used by resolved’s dynamic search-domain updates.
- **Risks:** Ownership patterns (`TAKE_PTR`) are subtle; list-order assertions may break if insertion policy changes.
- **Study notes:** Focus on mark/unmark + move semantics, since that drives incremental reconfiguration behavior.

## `sources/base-system/systemd/src/resolve/test-dns-synthesize.c`
- **Purpose:** Validates synthetic-answer generation (localhost/stub/hostname/reverse PTR cases) and synthesize flag decoding.
- **Important symbols/config:** `dns_synthesize_family()`, `dns_synthesize_protocol()`, `dns_synthesize_answer()`, `SD_RESOLVED_FLAGS_MAKE(...)`.
- **Dependencies:** `dns-answer.h`, `dns-question.h`, `dns-rr.h`, `resolved-dns-synthesize.h`, `resolved-manager.h`.
- **Integration role:** Guards special-name handling and local reverse mappings that bypass upstream DNS.
- **Risks:** Behavior depends on manager hostname fields and query type; edge cases outside tested names may still regress.
- **Study notes:** Compare “no answer”, “error”, and “contains synthetic RR” paths carefully.

## `sources/base-system/systemd/src/resolve/test-dns-zone.c`
- **Purpose:** Tests in-memory zone insert/remove/lookup semantics, including ANY queries and SOA side-channel answers.
- **Important symbols/config:** `dns_zone_put()`, `dns_zone_remove_rr*()`, `dns_zone_lookup()`, helper `add_zone_rrs()`, tentative flag checks.
- **Dependencies:** `resolved-dns-scope.h`, `resolved-dns-zone.h`, plus `dns-answer/packet/rr/type`.
- **Integration role:** Protects authoritative data handling inside resolver scopes.
- **Risks:** Direct RR field setup in tests can mask constructor invariants; lookup expectations assume current matching policy.
- **Study notes:** The “match nothing with SOA” case is key for negative-answer authority behavior.

## `sources/base-system/systemd/src/resolve/test-dnssec-complex.c`
- **Purpose:** Manual/live DNSSEC scenario test over system bus APIs (`ResolveRecord`, `ResolveHostname`) against real internet zones.
- **Important symbols/config:** `prefix_random()`, `test_rr_lookup()`, `test_hostname_lookup()`, `SD_RESOLVED_QUERY_TIMEOUT_USEC`, many expected bus errors (`BUS_ERROR_DNSSEC_FAILED`, `BUS_ERROR_DNS_NXDOMAIN`, etc.).
- **Dependencies:** `sd-bus`, bus helper headers, `dns-type.h`, `resolved-def.h`, random/string utils.
- **Integration role:** End-to-end validation of resolved’s DNSSEC verdict behavior in real-world zone patterns (wildcards, NSEC/NSEC3, bogus signatures).
- **Risks:** Highly environment/time dependent (network, resolver config, zone state drift); intentionally not deterministic CI-style.
- **Study notes:** Treat as operational smoke/investigation script, not strict unit test.

## `sources/base-system/systemd/src/resolve/test-dnssec.c`
- **Purpose:** Deterministic DNSSEC cryptographic verification tests using known vectors (DS/DNSKEY/RRSIG/NSEC/NSEC3).
- **Important symbols/config:** `dnssec_verify_dnskey_by_ds()`, `dnssec_key_match_rrsig()`, `dnssec_rrsig_match_dnskey()`, `dnssec_verify_rrset()`, `dnssec_nsec3_hash()`, `DnssecResult`.
- **Dependencies:** `resolved-dns-dnssec.h`, `dns-answer.h`, `dns-rr.h`, `bitmap.h`, `time-util.h`.
- **Integration role:** Core correctness guard for DNSSEC validation engine and canonicalization rules.
- **Risks:** Large embedded blobs are hard to review/maintain; time-based checks rely on fixed historical timestamps.
- **Study notes:** The RFC8080/RFC6605 sections are high-value anchors for algorithm-specific behavior.

## `sources/base-system/systemd/src/resolve/test-resolve-tables.c`
- **Purpose:** Verifies enum/string/property table integrity for DNS protocol/type/class and DNSSEC result/verdict enums.
- **Important symbols/config:** `test_table(...)`, `test_table_sparse(...)`, loops over `_DNS_TYPE_MAX` and `_DNS_CLASS_MAX`, `_DNS_*_STRING_MAX` assertions.
- **Dependencies:** `dns-packet.h`, `dns-type.h`, `resolved-dns-dnssec.h`, `test-tables.h`.
- **Integration role:** Prevents drift between enum values, string conversions, and classifier helpers.
- **Risks:** Mostly structural checks; limited behavioral depth.
- **Study notes:** Useful quick reference for type/class property flags.

## `sources/base-system/systemd/src/resolve/test-resolved-dummy-server.c`
- **Purpose:** Minimal UDP DNS server for exercising client-side EDNS/EDE handling paths in resolved.
- **Important symbols/config:** `server_recv()`, `make_reply_packet()`, `reply_append_edns()`, name-based dispatch in `on_dns_packet()`, `ADVERTISE_DATAGRAM_SIZE_MAX`, EDE codes.
- **Dependencies:** `sd-event`, `sd-daemon`, low-level socket/cmsg helpers, `dns-packet/question/type`, `resolved-manager.h`.
- **Integration role:** Test fixture-style server for forwarded test domains (bogus DNSSEC, extra text, invalid EDE code, code 0).
- **Risks:** IPv4 reply path only; one error path in `reply_append_edns()` returns `0` instead of propagating failure, which can hide append errors.
- **Study notes:** Good source to understand wire-level OPT/EDE construction.

## `sources/base-system/systemd/src/resolve/test-resolved-etc-hosts.c`
- **Purpose:** Tests `/etc/hosts` parser correctness for valid/invalid names, comments, duplicate names/addresses, and no-address tracking.
- **Important symbols/config:** `etc_hosts_parse()`, helper macros `in_addr_4/in_addr_6`, `has_4/has_6`, maps `hosts.by_name/by_address`, set `hosts.no_address`.
- **Dependencies:** `resolved-etc-hosts.h`, `hashmap.h`, `set.h`, `tmpfile-util.h`, standard inet/socket headers.
- **Integration role:** Ensures static host mapping behavior is predictable and RFC label constraints are enforced.
- **Risks:** Environment-dependent `/etc/hosts` smoke test may vary by system contents; parser expectations tightly coupled to current normalization rules.
- **Study notes:** The synthetic temp-file case is the primary deterministic coverage.

## `sources/base-system/systemd/src/resolve/test-resolved-link.c`
- **Purpose:** Tests link object behavior relevant to resolved: lifecycle, netlink processing, relevance checks, address lookup, and scope allocation/reset logic.
- **Important symbols/config:** `link_relevant()`, `link_find_address()`, `link_allocate_scopes()`, `LinkAllocEnv` setup/teardown, support flags (`llmnr_support`, `mdns_support`), feature-level reset fields.
- **Dependencies:** `sd-event`, `sd-netlink`, `resolved-link.h`, `resolved-dns-scope.h`, `resolved-dns-server.h`, `resolved-manager.h`.
- **Integration role:** Validates when and how per-link DNS/LLMNR/mDNS scopes are created and reset.
- **Risks:** Tests mutate internals directly; changes in policy/state machine may require broad updates.
- **Study notes:** Scope-allocation tests are especially useful for understanding protocol enablement gates.

## `sources/base-system/systemd/src/resolve/test-resolved-packet.c`
- **Purpose:** Tests packet allocation growth and real-world NAPTR response parsing/serialization to text and JSON.
- **Important symbols/config:** `dns_packet_new` size loop; `naptr` test with base64-decoded Twilio packet; `dns_packet_extract()`, `dns_resource_record_to_json()`, `sd_json_variant_equal()`.
- **Dependencies:** `dns-packet.h`, `dns-answer.h`, `dns-rr.h`, `hexdecoct.h`, `sd-json.h`.
- **Integration role:** Regression coverage for packet decoding and RR presentation consistency.
- **Risks:** Hardcoded captured payload/expected JSON is verbose and brittle; minor formatting behavior changes can break test.
- **Study notes:** Strong example of end-to-end decode -> RR iteration -> JSON roundtrip validation.

## `sources/base-system/systemd/src/resolve/test-resolved-stream.c`
- **Purpose:** Integration test for DNS-over-TCP and DNS-over-TLS stream handling, including multi-response coalescing (PR #22132 regression target).
- **Important symbols/config:** Raw `QUESTION_*`/`ANSWER_*` fixtures, `dns_stream_new()`, `dns_stream_write_packet()`, `on_stream_packet()`, optional TLS via `openssl s_server`, network isolation via `CLONE_NEWUSER|CLONE_NEWNET`.
- **Dependencies:** `sd-event`, pthread/sockets/syscalls, `resolved-dns-stream.h`, `resolved-dnstls.h`, `resolved-dns-server.h`, `resolved-manager.h`.
- **Integration role:** Verifies nonblocking framed stream parsing and callback delivery for sequential and bundled DNS replies.
- **Risks:** Privilege/namespace and external `openssl` dependency can cause skips/flakiness; timing-sensitive event-loop assertions.
- **Study notes:** The “A + AAAA in one write” case is the critical behavioral regression check.

