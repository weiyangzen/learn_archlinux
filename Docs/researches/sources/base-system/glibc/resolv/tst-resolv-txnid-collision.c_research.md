# Research: sources/base-system/glibc/resolv/tst-resolv-txnid-collision.c

Source group: `group-002560-f7df4061e536`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/resolv/tst-resolv-rotate.c`
- **Purpose:** Regression test for bug 13028; verifies `RES_ROTATE` still distributes queries correctly when resolver has only 1–3 nameservers, including disabled/dropped servers and TCP fallback paths.
- **Important symbols/config:** `drop_server`, `query_counts[]`, `response()`, `check_forward_*()`, `_res.options |= RES_ROTATE`; forced TCP via `TC` bit for names starting with `"2."`.
- **Dependencies:** glibc resolver APIs (`gethostby*`, `getaddrinfo`, `getnameinfo`), resolver test harness (`support/resolv_test.h`), NSS check helpers (`check_hostent`, `check_addrinfo`).
- **Integration role:** Exercises end-to-end DNS client behavior across legacy and modern lookup APIs under rotating nameserver selection.
- **Risks:** Uses global mutable state and `_res.options` mutation; correctness depends on harness isolation/reset between test instances.
- **Study notes:** Good reference for validating server-rotation coverage with mixed failure modes and UDP→TCP retry behavior.

### `sources/base-system/glibc/resolv/tst-resolv-search.c`
- **Purpose:** Validates resolver search-domain/default-domain behavior, including SERVFAIL/REFUSED handling, ndots-style cases, and large-answer TCP fallback.
- **Important symbols/config:** `items[]` scenario table, `find_name()`, `rcode_override_*`, `response()`, `.search = {"usersys.example.com","corp.example.com","example.com"}` in config; truncation retry logic in `do_get` (`res_search` with larger buffer).
- **Dependencies:** resolver APIs (`gethostby*`, `getaddrinfo`, `res_search`), `xmemstream`/`xasprintf` helpers, packet checking via `check_dns_packet`.
- **Integration role:** Broad behavior test for search-path resolution consistency across `gethostby*`, `getaddrinfo`, and raw resolver query paths.
- **Risks:** Scenario-driven; easy to miss behavior outside listed names/rcode combinations.
- **Study notes:** Useful map of expected search-order semantics when first search suffix returns transient errors vs NXDOMAIN/no-data.

### `sources/base-system/glibc/resolv/tst-resolv-semi-failure.c`
- **Purpose:** Regression test for bug 30081; checks mixed success/failure outcomes in parallel A/AAAA lookups, especially with `RES_STRICTERR` and `RES_SNGLKUP`.
- **Important symbols/config:** `rcode`, `fail_aaaa`, `check_one()`, `_res.options |= RES_STRICTERR/RES_SNGLKUP`; repeated loop to catch timeout regressions.
- **Dependencies:** `getaddrinfo`, `check_addrinfo`, resolver redirection harness.
- **Integration role:** Ensures resolver does not stall or mis-handle partial failure when dual-stack queries are in flight.
- **Risks:** Failure injection currently only triggers for AAAA on server 0 (`if (fail_aaaa && qtype == T_AAAA)`), so “fail A” path described in comment is not exercised by code.
- **Study notes:** Good for understanding strict-error vs tolerant behavior tradeoff in dual-query resolution.

### `sources/base-system/glibc/resolv/tst-resolv-short-response.c`
- **Purpose:** Regression test for bug 31890; ensures short 12-byte error replies from one server do not cause spurious long timeouts before fallback succeeds.
- **Important symbols/config:** `rcode`; server 0 returns header-only error, server 1 returns valid A/AAAA; `_res.options |= RES_SNGLKUP`.
- **Dependencies:** `gethostbyname`, `gethostbyname2`, `getaddrinfo`, NSS check helpers, resolver test harness.
- **Integration role:** Covers resolver retry/fallback timing path for minimally sized DNS error responses.
- **Risks:** Focused on single-lookup mode and specific rcodes (SERVFAIL/NOTIMP/REFUSED); does not cover full option matrix.
- **Study notes:** Complements semi-failure testing by isolating “short response” timeout pathology.

### `sources/base-system/glibc/resolv/tst-resolv-threads.c`
- **Purpose:** Multithreaded functional test for `nss_dns` lookups under namespace/chroot-driven resolver config, without direct `_res` rewriting.
- **Important symbols/config:** `queries_per_thread=500`, thread-local numbering (`get_thread_number`), barrier start sync, six thread routines (`gethostbyname_r`, `gethostbyname2_r`, `getaddrinfo` variants), `check_have_conf()` using internal `__resolv_context_get`.
- **Dependencies:** pthreads, network namespace/chroot helpers, `dlopen(LIBNSS_DNS_SO)`, resolver internals (`resolv_context`, `resolv-internal.h`), resolver harness with `.disable_redirect = true`.
- **Integration role:** Validates concurrent resolver correctness and per-thread config context under realistic libc/nss loading conditions.
- **Risks:** Uses internal glibc APIs and environment-heavy setup (root, namespaces, chroot), making portability/debuggability harder.
- **Study notes:** Contains a dense template for stressing thread safety across legacy and modern name-resolution APIs.

### `sources/base-system/glibc/resolv/tst-resolv-trailing.c`
- **Purpose:** Ensures host lookup APIs reject numeric-looking names with trailing whitespace/garbage and do not emit DNS queries.
- **Important symbols/config:** `queries[]` malformed IPv4/IPv6-like inputs; response callback hard-fails on any DNS query; checks `h_errno == HOST_NOT_FOUND` and `getaddrinfo == EAI_NONAME` across multiple `ai_flags`.
- **Dependencies:** `gethostbyname*`, `getaddrinfo`, array helper macro, resolver harness/check macros.
- **Integration role:** Guards parser/input-sanitization behavior at NSS/resolver boundary to prevent accidental network lookups.
- **Risks:** Scope is trailing-character handling only; other malformed numeric formats are outside this test.
- **Study notes:** Strong negative-test pattern: make callback fatal so accidental external query becomes immediately visible.

### `sources/base-system/glibc/resolv/tst-resolv-trustad.c`
- **Purpose:** Tests `trust-ad`/`RES_TRUSTAD` semantics for DNS AD bit propagation in queries and responses.
- **Important symbols/config:** `response_number`, `response_ad_bit`, `query_ad_bit`; manual DNS query buffer (`hand_crafted_query`); `check_answer()` validates DNS header flags and payload; `res_mkquery` checks generated AD-bit behavior.
- **Dependencies:** resolver low-level APIs (`res_send`, `res_query`, `res_mkquery`), DNS `HEADER` parsing, packet checker.
- **Integration role:** Verifies policy boundary: default resolver clears AD, `RES_TRUSTAD` enables pass-through and sets AD on outgoing queries.
- **Risks:** Relies on direct `HEADER` struct copying/bitfields; sensitive to low-level header assumptions.
- **Study notes:** Clear side-by-side baseline vs `RES_TRUSTAD` behavior; useful when auditing DNSSEC-related trust signaling.

### `sources/base-system/glibc/resolv/tst-resolv-txnid-collision.c`
- **Purpose:** Regression test for parallel A/AAAA lookups with forced transaction-ID collisions and possible response reordering across nameservers.
- **Important symbols/config:** `parse_qname()`/`parsed_qname` encode test parameters in domain; `previous_query` buffering; manual send order via `resolv_response_send_udp`; forced TXID collision by copying first 2 bytes of `q1` into `q2`; low-level call `__res_context_send`.
- **Dependencies:** resolver internals (`resolv_context`, `resolv-internal.h`), nameser constants, packet validation helpers, test harness with `.single_thread_udp = true`.
- **Integration role:** Stresses resolver demultiplexing/correlation logic under collision + reordering + error-rcode combinations.
- **Risks:** Uses global callback state and assumes paired query flow; also assumes AAAA answer tends to be longer when mapping response slots.
- **Study notes:** High-value reference for race/order-sensitive resolver bugs (notably around bug 19691-style slot mismatches).

