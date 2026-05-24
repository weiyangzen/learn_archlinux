# Research: sources/gaming/wine/dlls/dnsapi/tests/Makefile.in

Source group: `group-018771-3618cd72ecce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/dnsapi/tests/Makefile.in`
- **Purpose:** Declares the `dnsapi` test module build inputs for Wine’s test harness.
- **Important symbols/config:** `TESTDLL = dnsapi.dll`; `IMPORTS = dnsapi ws2_32 iphlpapi`; `SOURCES = cache.c name.c query.c record.c`.
- **Dependencies:** Links test code against DNS API plus Winsock (`ws2_32`) and adapter/network config APIs (`iphlpapi`).
- **Integration role:** Aggregates four focused test files into one dll test target run by Wine’s conformance framework.
- **Risks:** Missing/incorrect import list would cause link/runtime failures for tests that call socket or adapter APIs.
- **Study notes:** This file is the quick map of test coverage areas (cache, name, query, record).

### `sources/gaming/wine/dlls/dnsapi/tests/cache.c`
- **Purpose:** Minimal conformance check for DNS cache table retrieval API behavior.
- **Important symbols/config:** `test_DnsGetCacheDataTable()`; calls `DnsGetCacheDataTable(NULL)` and `DnsGetCacheDataTable(&entry)`; uses `todo_wine` for currently non-matching Wine behavior.
- **Dependencies:** `windns.h` (`DnsGetCacheDataTable`, `PDNS_CACHE_ENTRY`) and `wine/test.h` assertions.
- **Integration role:** Encodes expected Windows behavior for cache enumeration and flags a known Wine gap without hard-failing (`todo_wine`).
- **Risks:** Very shallow coverage; does not validate returned entry chain contents or cleanup expectations.
- **Study notes:** `todo_wine` markers indicate intentional expected failures during Wine implementation catch-up.

### `sources/gaming/wine/dlls/dnsapi/tests/name.c`
- **Purpose:** Validates DNS name parsing/comparison and cache-entry flush behavior across many edge cases.
- **Important symbols/config:** Large `test_data[]` matrix for `DnsValidateName_A` across `DNS_NAME_FORMAT` variants; compatibility path with `status_broken`; tests `DnsNameCompare_A` canonicalization and case-insensitivity; tests `DnsFlushResolverCacheEntry_A` error/return behavior.
- **Dependencies:** `windns.h` APIs; `wine/test.h`; explicit forward declaration of `DnsFlushResolverCacheEntry_A`.
- **Integration role:** Acts as API contract coverage for name semantics, including RFC/non-RFC handling, wildcard/SRV format rules, numeric-name differences, and null-input behavior.
- **Risks:** Behavior can differ by Windows version (`broken(...)`), so strict expectations may need periodic adjustment; mainly ANSI path coverage (not wide-char equivalents).
- **Study notes:** The table is effectively a behavioral spec; reuse it when changing Wine name-validation logic to avoid regressions.

### `sources/gaming/wine/dlls/dnsapi/tests/query.c`
- **Purpose:** Exercises live query behavior (`DnsQuery_W`) and resolver configuration retrieval (`DnsQueryConfig`) with IPv4/IPv6 and adapter-scoped checks.
- **Important symbols/config:** `NS_MAXDNAME`; `dump_dns_records()` debug helper; `test_DnsQuery()` validates literal IP query handling, CNAME+A response ordering, SRV lookup flow, and address string conversion; `get_adapters()` wraps `GetAdaptersAddresses`; `test_DnsQueryConfig()` cross-checks `DnsConfigDnsServersIpv4/Ipv6/Unspec` vs `DnsConfigDnsServerList`; `WSAStartup` in `START_TEST(query)`.
- **Dependencies:** `dnsapi` + Winsock headers (`winsock2.h`, `ws2tcpip.h`, `ws2ipdef.h`) + `iphlpapi.h`; runtime network/DNS environment.
- **Integration role:** End-to-end conformance test bridging dnsapi with system resolver, socket address formatting, and NIC configuration APIs.
- **Risks:** Environment-dependent and potentially flaky (timeouts, missing domain membership, DNS record drift, no IPv6 DNS servers); includes `skip()` paths to reduce false failures.
- **Study notes:** This file mixes deterministic parser checks (IP-literal query expectations) with external-network checks; when triaging failures, separate infra/network issues from dnsapi logic issues first.

### `sources/gaming/wine/dlls/dnsapi/tests/record.c`
- **Purpose:** Validates DNS record object comparison/set APIs and DNS wire-message parsing into record lists (UTF-8 and wide-char outputs).
- **Important symbols/config:** Static `DNS_RECORDW` fixtures (`r1/r2/r3`); tests `DnsRecordCompare`, `DnsRecordSetCompare`, `DnsRecordSetDetach`; many handcrafted DNS packets (`msg_*`) for malformed/valid cases; core parser tests via `DnsExtractRecordsFromMessage_UTF8` and `_W`.
- **Dependencies:** `windns.h` structures/macros (`DNS_RRSET_*`, record unions, type constants), `wine/test.h`.
- **Integration role:** Provides low-level protocol and record-structure conformance coverage, including name compression loops, invalid labels, root name handling, and multi-type RDATA decoding (CNAME/MX/AAAA/KEY/TXT/SRV).
- **Risks:** Byte-level packets are brittle to parser behavior differences; some checks reflect exact struct layout/data-length semantics and can break with implementation changes.
- **Study notes:** This is the most specification-dense file in the group; the `msg_*` corpus is valuable for regression and fuzz-seed-style parser hardening.

