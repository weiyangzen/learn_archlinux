# Research: sources/base-system/glibc/resolv/tst-resolv-af-unspec-noerror-nodata.c

Source group: `group-002559-3049758d3f70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/resolv/tst-ns_name_pton.c`
- **Purpose:** Validates `ns_name_pton` parsing and round-trip via `ns_name_ntop` across valid/invalid textual DNS names.
- **Important symbols/config:** `tests[]` table (`dn`, expected `back`, `fully_qualified`); boundary macros (`STRING63`, octet/decimal escaped variants); `NS_MAXCDNAME/NS_MAXDNAME`.
- **Dependencies:** `<arpa/nameser.h>`, glibc test support (`support_record_failure`, `test-driver`).
- **Integration role:** Guards resolver name codec correctness (escaping, label/max-name limits, trailing-dot semantics).
- **Risks:** Subtle expectations on escape normalization (`\0641` -> `\@1`), binary-label handling; duplicate test entries suggest maintenance drift risk.
- **Study notes:** Return value semantics (`-1` fail, `0/1` fqdn flag) are central; this test is a compact spec for accepted textual DNS syntax.

### `sources/base-system/glibc/resolv/tst-ns_rr_cursor.c`
- **Purpose:** Tests low-level DNS RR cursor parsing (`__ns_rr_cursor_*`) including truncation safety.
- **Important symbols/config:** `valid_packet`, `offset_of_first_record/second_record`, `test_truncated_*` helpers using `support_next_to_fault`.
- **Dependencies:** `<arpa/nameser.h>`, `support/check.h`, `support/next_to_fault.h`.
- **Integration role:** Verifies safe incremental parsing of question + answer records and strict init rejection rules (compressed QNAME, QDCOUNT!=1).
- **Risks:** Packet layout offsets are brittle; any parser/header interpretation change can break expected constants.
- **Study notes:** Great reference for expected cursor contract: init can succeed on partially truncated packets, but `next` must fail safely.

### `sources/base-system/glibc/resolv/tst-ns_samebinaryname.c`
- **Purpose:** Confirms `__ns_samebinaryname` case-insensitive comparison over wire-format DNS names.
- **Important symbols/config:** `cases[]` grouped by leading marker byte (expected equivalence class).
- **Dependencies:** `arpa/nameser.h`, `ns_name_ntop` for debug output.
- **Integration role:** Protects binary-name equality logic used by resolver internals.
- **Risks:** Only checks canonical positive/negative groups; limited malformed-input coverage.
- **Study notes:** Uses full cross-product comparison, so easy to extend with new equivalence classes.

### `sources/base-system/glibc/resolv/tst-p_secstodate.c`
- **Purpose:** Verifies legacy compat symbol `__p_secstodate@GLIBC_2.0` behavior, especially overflow handling.
- **Important symbols/config:** `compat_symbol_reference`, `tests[]` with `<overflow>` expectation beyond 32-bit time range.
- **Dependencies:** `<shlib-compat.h>`, `resolv.h`, libc compat symbol machinery.
- **Integration role:** ABI regression guard for old libresolv API behavior.
- **Risks:** Time-related behavior is intentionally legacy; expectations may diverge from modern time64 assumptions.
- **Study notes:** Explicitly checks 2038 boundary and architecture-dependent `ULONG_MAX` cases.

### `sources/base-system/glibc/resolv/tst-res_hconf_reorder.c`
- **Purpose:** Concurrency/regression test for `_res_hconf_reorder_addrs` lock behavior (BZ #17977).
- **Important symbols/config:** `realloc` interposition with `dlsym(RTLD_NEXT)` + `nanosleep`; 3 resolver threads.
- **Dependencies:** `pthread`, `dlfcn`, `gethostbyaddr_r`.
- **Integration role:** Stresses resolver address-reorder critical section under contention.
- **Risks:** Timing-sensitive; depends on symbol interposition and allocator call patterns.
- **Study notes:** Classic deterministic slow-path forcing by wrapping `realloc`.

### `sources/base-system/glibc/resolv/tst-res_hnok.c`
- **Purpose:** Validates `res_hnok`, `res_dnok`, `res_mailok`, `res_ownok` acceptance rules.
- **Important symbols/config:** Flag enum (`hnok/dnok/mailok/ownok`), `tests[]` matrix, `one_char` exhaustive byte sweeps.
- **Dependencies:** `resolv.h`, test support.
- **Integration role:** Defines policy for host/domain/mail/owner name syntax filtering.
- **Risks:** Behavior is policy-heavy and historically nuanced; easy to regress wildcard/escape/whitespace edge cases.
- **Study notes:** `one_char` loops are key for charset boundary understanding.

### `sources/base-system/glibc/resolv/tst-resolv-af-unspec-noerror-nodata.c`
- **Purpose:** Regression for AF_UNSPEC dual-query handling when one family is NOERROR/NODATA with `RA=0` (BZ #14308).
- **Important symbols/config:** `scenario` enum, `add_fake` clears RA, callback returns one real A/AAAA answer.
- **Dependencies:** `support/resolv_test.h`, `check_addrinfo`.
- **Integration role:** Ensures mixed-family resolution succeeds if at least one query yields usable data.
- **Risks:** Depends on resolver interpretation of RA bit and parallel A/AAAA merging behavior.
- **Study notes:** Minimal two-scenario design; good for understanding fail-open vs fail-closed logic in AF_UNSPEC.

### `sources/base-system/glibc/resolv/tst-resolv-ai_idn-common.c`
- **Purpose:** Shared test scaffold for AI_IDN/NI_IDN behavior across UTF-8/Latin-1/no-libidn2 variants.
- **Important symbols/config:** `TEST_USE_UTF8`, IDN/Unicode macros, `response`/`response_ptr`, `gai_tests_with_libidn2`, `gni_tests_with_libidn2`.
- **Dependencies:** `getaddrinfo/getnameinfo`, resolver test server harness, `check_nss`.
- **Integration role:** Encodes expected IDNA mappings, CNAME handling, canonical-name behavior, and invalid-IDN handling.
- **Risks:** Encoding expectations depend on locale + libidn2 behavior (TR46/non-transitional assumptions).
- **Study notes:** This file is the semantic core; wrapper files mostly set locale/libidn2 availability.

### `sources/base-system/glibc/resolv/tst-resolv-ai_idn-latin1.c`
- **Purpose:** Runs common AI_IDN/NI_IDN tests in Latin-1 locale with working libidn2.
- **Important symbols/config:** `TEST_USE_UTF8 0`, runtime libidn2 load/version check (`idn2_check_version >= 2.0.5`), `setlocale("en_US.ISO-8859-1")`.
- **Dependencies:** `dlopen/xdlsym`, shared common file.
- **Integration role:** Validates locale-dependent decoding/encoding fallback rules.
- **Risks:** Locale availability and libidn2 version make it environment-sensitive.
- **Study notes:** Explicitly skips when prerequisites missing (`FAIL_UNSUPPORTED`).

### `sources/base-system/glibc/resolv/tst-resolv-ai_idn-nolibidn2.c`
- **Purpose:** Tests resolver behavior when AI_IDN/NI_IDN requested but usable libidn2 is absent.
- **Important symbols/config:** Preload-like `tst-no-libidn2.so`, checks `RTLD_NOLOAD`, custom `gai_tests`/`gni_tests`.
- **Dependencies:** shared common scaffolding, locale UTF-8.
- **Integration role:** Confirms graceful degradation: plain ASCII works, Unicode IDN input errors, punycode remains unchanged.
- **Risks:** Relies on dynamic loader behavior and test shim correctness.
- **Study notes:** Good contrast against `*_ai_idn.c` expected success paths.

### `sources/base-system/glibc/resolv/tst-resolv-ai_idn.c`
- **Purpose:** UTF-8 + libidn2 enabled execution of shared AI_IDN/NI_IDN suite.
- **Important symbols/config:** `TEST_USE_UTF8 1`, libidn2 version gate, `setlocale("en_US.UTF-8")`.
- **Dependencies:** common AI/NI code + `xdlfcn`.
- **Integration role:** Primary positive-path IDN integration coverage.
- **Risks:** Locale/libidn2 availability affects test portability.
- **Study notes:** Wrapper-only file; semantics live in common module.

### `sources/base-system/glibc/resolv/tst-resolv-aliases.c`
- **Purpose:** Stress-tests alias/CNAME chain handling in `gethostbyname/gethostbyname2`.
- **Important symbols/config:** Encoded QNAME format `aADDRESSES-cCNAMES...`, optional `insert_sig` mode, search-domain toggles, alias cap note (47).
- **Dependencies:** resolver harness, `check_hostent`, helper header `tst-resolv-maybe_insert_sig.h`.
- **Integration role:** Verifies canonical name/aliases population, error translation (NO_RECOVERY vs HOST_NOT_FOUND), search-path interactions.
- **Risks:** Heavy combinatorial loops can hide flaky edge failures; assumptions on alias limit are implementation-specific.
- **Study notes:** Strong model for synthetic DNS workload generation via query-encoded parameters.

### `sources/base-system/glibc/resolv/tst-resolv-basic.c`
- **Purpose:** Broad NSS DNS baseline test plus harness self-check.
- **Important symbols/config:** response modes (`www`, `alias`, `nxdomain`, `long_name`, `nodata`), TCP fallback trigger prefix `t.`, `test_bug_21295`, `test_nodata_nxdomain`.
- **Dependencies:** `check_hostent`, `check_addrinfo`, formatting helpers.
- **Integration role:** Validates legacy + modern APIs (`gethostby*`, `getaddrinfo`, re-entrant variants), truncation/TCP fallback, canonical names, error mapping.
- **Risks:** Very broad scope; failures can be hard to localize without narrowing subtests.
- **Study notes:** Includes explicit unordered-result handling for AF_INET6 + V4MAPPED merge bug regression.

### `sources/base-system/glibc/resolv/tst-resolv-binary.c`
- **Purpose:** Ensures `res_send` can handle binary label bytes in QNAME and returns consistent wire-format responses.
- **Important symbols/config:** Loop over `b=0..255` embedding byte in label; validates response header, compression pointer, TTL, TXT payload.
- **Dependencies:** `res_send`, `ns_name_ntop`, resolver harness.
- **Integration role:** Protects non-ASCII/binary-safe query path in low-level resolver API.
- **Risks:** Depends on exact packet layout and compression offset (`0x0c`) assumptions.
- **Study notes:** Useful as a packet-structure tutorial for DNS question/answer verification.

### `sources/base-system/glibc/resolv/tst-resolv-byaddr.c`
- **Purpose:** Reverse lookup coverage (`gethostbyaddr`, `getnameinfo`) with PTR/CNAME/NXDOMAIN/no-data scenarios and buffer-safety checks.
- **Important symbols/config:** QNAME encoding of `{cnames,addresses}`, `support_next_to_fault` for `gethostbyaddr_r` buffer growth tests, optional SIG insertion.
- **Dependencies:** resolver harness, NSS check helpers, fault-adjacent buffer allocator.
- **Integration role:** Validates reverse path for IPv4/IPv6, h_errno semantics, first-PTR selection behavior.
- **Risks:** Complex expected mappings encoded in addresses; maintenance burden if reverse parser rules change.
- **Study notes:** Explicitly documents distinction between RCODE=0 no PTR (`NO_RECOVERY`) and NXDOMAIN (`HOST_NOT_FOUND`).

### `sources/base-system/glibc/resolv/tst-resolv-canonname.c`
- **Purpose:** Directly tests internal `_nss_dns_getcanonname_r` corner/error cases.
- **Important symbols/config:** dynamic lookup of `_nss_dns_getcanonname_r` from `libnss_dns`; `codeNNN.example` drives crafted malformed packets.
- **Dependencies:** `dlopen/dlsym`, resolver harness.
- **Integration role:** Covers path not usually exercised in normal DNS flow; validates robustness to malformed/truncated/oversized answer data.
- **Risks:** Tests internal symbol contract; brittle against refactors and parser changes.
- **Study notes:** Includes known limitation (`code6` comment): fake RRSIG can stop parsing earlier than ideal.

### `sources/base-system/glibc/resolv/tst-resolv-dns-section.c`
- **Purpose:** Regression for section-boundary parsing bug (34014): prevent treating non-answer section PTR as answer.
- **Important symbols/config:** `test_items` chooses second section (`ns_s_ar` or `ns_s_ns`), answer contains intentionally skipped/wrong-name PTR.
- **Dependencies:** resolver harness, `gethostbyaddr`.
- **Integration role:** Enforces strict DNS section transition handling in reverse lookups.
- **Risks:** Assumes parser skip logic for first mismatching PTR; may need updates if matching strategy changes.
- **Study notes:** Expected failure is `NO_RECOVERY`, not accidental success from later section data.

### `sources/base-system/glibc/resolv/tst-resolv-edns.c`
- **Purpose:** End-to-end EDNS/DNSSEC option behavior across NSS + libresolv query APIs.
- **Important symbols/config:** `response_data` capture array indexed via encoded A/AAAA addresses; toggles `RES_USE_EDNS0`, `RES_USE_DNSSEC`, TCP fallback and FORMERR probing.
- **Dependencies:** resolver harness, pthread mutex, many resolver entry points (`gethostby*`, `getaddrinfo`, `res_*` and `res_n*`).
- **Integration role:** Confirms EDNS activation, payload-size negotiation (512 vs caller buffer vs 1200 cap), DO flag propagation.
- **Risks:** Global shared state + many modes increase complexity; subtle failures possible in index encoding/decoding.
- **Study notes:** `do_res_search` is especially useful for understanding how answer buffer size affects advertised EDNS payload.

### `sources/base-system/glibc/resolv/tst-resolv-getaddrinfo-fqdn.c`
- **Purpose:** Regression for canonical-name FQDN behavior under search domains (BZ #15218).
- **Important symbols/config:** callback serves A/AAAA for selected names; tests two `search` configs (`site.example`, `example`) and host inputs.
- **Dependencies:** resolver harness, `getaddrinfo`, `AI_CANONNAME`.
- **Integration role:** Ensures `ai_canonname` reflects fully-qualified resolved name when search suffix expansion was used.
- **Risks:** Assumes exactly one `ai_canonname` occurrence in returned chain.
- **Study notes:** Verifies behavior for AF_INET/AF_INET6/AF_UNSPEC uniformly.

### `sources/base-system/glibc/resolv/tst-resolv-invalid-cname.c`
- **Purpose:** Tests handling of CNAME chains containing non-host-style labels (bug 12154) for forward and reverse lookups.
- **Important symbols/config:** query-encoded `bits` + `count` generate CNAME prefixes (`*.`, `-x.`, `star.*.`), `test_mode` selects API path.
- **Dependencies:** resolver harness, `xmemstream`, NSS check helpers.
- **Integration role:** Defines how invalid/valid CNAME labels affect selected canonical name and aliases without losing final address.
- **Risks:** Bit-encoding logic is dense; off-by-one in `bits` iteration can silently skew coverage.
- **Study notes:** Nice differential comparison across `gethostbyname*` vs `getaddrinfo` canonicalization.

### `sources/base-system/glibc/resolv/tst-resolv-invalid-ptr.c`
- **Purpose:** Regression for invalid PTR target names (bug 34015), including special chars and UTF-8 labels.
- **Important symbols/config:** `test_items[]` table drives expected `h_errno` and success/fail; reverse query index encoded in address LSB.
- **Dependencies:** resolver harness, `gethostbyaddr`.
- **Integration role:** Enforces strict PTR hostname validation and accepted character set rules (`[A-Za-z0-9_-]` + positional `-` constraints).
- **Risks:** Charset policy may evolve; this suite will flag intentional spec/policy changes.
- **Study notes:** Includes both IPv4 and IPv6 reverse paths for each case.

### `sources/base-system/glibc/resolv/tst-resolv-maybe_insert_sig.h`
- **Purpose:** Shared helper to inject ignorable SIG records into synthetic DNS answers for robustness passes.
- **Important symbols/config:** global `volatile bool insert_sig`; `maybe_insert_sig` emits `T_SIG` record with dummy payload.
- **Dependencies:** resolver response builder API.
- **Integration role:** Lets other tests verify parser resilience when legacy/irrelevant signature records appear.
- **Risks:** In snippet shown, `insert_sig` is declared but not checked; users rely on external call sites to gate invocation.
- **Study notes:** Small but important for cross-test perturbation patterns.

### `sources/base-system/glibc/resolv/tst-resolv-network.c`
- **Purpose:** Exercises `getnetbyname`/`getnetbyaddr` behavior via PTR-formatted network aliases.
- **Important symbols/config:** `handle_code` switch defines many success/failure packet patterns, including RRSIG skip, CNAME, truncation/TCP, malformed long responses.
- **Dependencies:** resolver harness, `check_netent`, `xmemstream`.
- **Integration role:** Protects less-used network database resolver paths and historical CVE/bug regressions.
- **Risks:** Legacy API area with unusual parsing conventions; easy to overlook in modern changes.
- **Study notes:** `check_long_name` regression target for CVE-2016-3075 (very large name input).

### `sources/base-system/glibc/resolv/tst-resolv-no-search.c`
- **Purpose:** Tests `search .` semantics and duplicate-query avoidance (bug 33804).
- **Important symbols/config:** atomic `query_count`; `no_override_resolv_conf_search = true`; subprocess `res_init` validation of `_res.dnsrch`.
- **Dependencies:** resolver harness, namespace/subprocess helpers.
- **Integration role:** Ensures absolute-name behavior with root search domain and no unnecessary retry suffix queries.
- **Risks:** Query-count assertions are strict and can break if resolver strategy changes.
- **Study notes:** Distinguishes AF_UNSPEC expected query count (2) vs single-family (1).

### `sources/base-system/glibc/resolv/tst-resolv-noaaaa-vc.c`
- **Purpose:** Tests `RES_NOAAAA` with large TCP-only responses and buffer-growth handshake.
- **Important symbols/config:** forced TCP via TC bit; optional huge TXT preface (`stuff_txt`); 200 A records; `queries<=4` expectation.
- **Dependencies:** resolver harness, `getaddrinfo`, `xmemstream`.
- **Integration role:** Verifies AAAA suppression still works under large/complex answer sections.
- **Risks:** Depends on current ERANGE retry behavior and query count; may be sensitive to NSS buffer policy changes.
- **Study notes:** Good stress case for parser skipping unrelated RR types before A records.

### `sources/base-system/glibc/resolv/tst-resolv-noaaaa.c`
- **Purpose:** Comprehensive `RES_NOAAAA` behavior across high-level and low-level resolver APIs.
- **Important symbols/config:** query-encoded `an/ns/ar`, `queries` counter (one query per case), `libresolv_query` mode matrix (res_query/search/send and `_n*` variants).
- **Dependencies:** resolver harness, `check_hostent`, `check_addrinfo`, `check_dns_packet`.
- **Integration role:** Confirms AAAA query rewriting/suppression and correct NODATA/NXDOMAIN error translations for each API style.
- **Risks:** Large matrix; brittle if low-level functions change return/error conventions.
- **Study notes:** Distinguishes “resolver convenience APIs” vs `res_send`-like raw packet APIs (`first_send_mode` split).

### `sources/base-system/glibc/resolv/tst-resolv-nondecimal.c`
- **Purpose:** Validates handling of non-decimal IPv4 textual forms without DNS queries.
- **Important symbols/config:** callback intentionally fails on any DNS query; `run_query`/`run_query_addrinfo` compare legacy and `getaddrinfo` parsing.
- **Dependencies:** NSS check helpers, resolver harness.
- **Integration role:** Guards local numeric-parse path behavior (octal accepted in some calls; hex accepted by `getaddrinfo` only).
- **Risks:** API inconsistency is intentional; refactors may accidentally unify behavior and break compatibility.
- **Study notes:** Clear example of legacy `gethostbyname` vs modern `getaddrinfo` differences.

### `sources/base-system/glibc/resolv/tst-resolv-qtypes.c`
- **Purpose:** Fuzz-like sweep of all QTYPE values (1..65535) across low-level query APIs.
- **Important symbols/config:** wrappers for `res_*`/`res_n*` and send variants; `force_tcp` mode; verifies fixed return length and echoed type bytes.
- **Dependencies:** resolver harness, test-driver with long timeout.
- **Integration role:** Ensures QTYPE transparency and packet correctness for all resolver entry points.
- **Risks:** Very exhaustive loop can be time-sensitive; relies on exact packet size assumptions (`ret==47`).
- **Study notes:** Out-of-range type behavior (`-1`, `65536`) explicitly tested for mkquery failure.

### `sources/base-system/glibc/resolv/tst-resolv-res_init-multi.c`
- **Purpose:** Multi-threaded stress of resolver initialization entry paths.
- **Important symbols/config:** thread mix over `res_init`, `gethostbyname`, `getaddrinfo`; repeated calls per thread.
- **Dependencies:** thread helpers (`xpthread_*`), resolver APIs.
- **Integration role:** Detects races/deadlocks in lazy/global resolver initialization.
- **Risks:** External DNS availability can vary, but test only relies on call safety, not lookup success.
- **Study notes:** Minimal concurrency harness; useful for race triage baselines.

### `sources/base-system/glibc/resolv/tst-resolv-res_init-skeleton.c`
- **Purpose:** Large framework for validating `/etc/resolv.conf` parsing and reload semantics across init entry points.
- **Important symbols/config:** `test_case` matrix (conf/env/hostname/expected), `print_resp` state serializer, `special_tests` for reload/no-reload behavior, chroot+namespace setup, optional threaded execution (`TEST_THREAD`).
- **Dependencies:** extensive support infra (`support_chroot`, subprocess capture/diff, network namespace, dummy DNS server, nss config).
- **Integration role:** Canonical parser/behavior spec for resolver config options (`ndots`, `timeout`, `attempts`, `edns0`, `no-aaaa`, `strict-error`, nameserver/search/sortlist, env overrides).
- **Risks:** High complexity and environment requirements (root, namespaces, chroot, port binding) can make failures hard to isolate.
- **Study notes:** Central reference for `res_init` semantics, including cumulative flag behavior and reload corner cases.

### `sources/base-system/glibc/resolv/tst-resolv-res_init-thread.c`
- **Purpose:** Thread-enabled instantiation of the shared resolv.conf parser suite.
- **Important symbols/config:** `#define TEST_THREAD 1` then includes skeleton.
- **Dependencies:** skeleton file and its thread branches.
- **Integration role:** Verifies all skeleton test cases when initialization happens on non-main threads.
- **Risks:** Inherits skeleton complexity plus thread scheduling nondeterminism.
- **Study notes:** Pure wrapper; no independent test logic.

### `sources/base-system/glibc/resolv/tst-resolv-res_init.c`
- **Purpose:** Non-threaded variant of the shared resolv.conf parser suite.
- **Important symbols/config:** `#define TEST_THREAD 0` include of skeleton.
- **Dependencies:** skeleton file.
- **Integration role:** Baseline single-thread parser behavior reference.
- **Risks:** Same as skeleton, minus thread-specific code paths.
- **Study notes:** Useful control counterpart for the threaded version.

### `sources/base-system/glibc/resolv/tst-resolv-res_ninit.c`
- **Purpose:** Stress-test mass creation/teardown of many `res_state` instances and extension indices.
- **Important symbols/config:** allocates 100k `res_state`; checks shared `resolv_conf` pointer reuse; sorts by `__glibc_extension_index` uniqueness; `mtrace` leak tracing.
- **Dependencies:** `res_ninit/res_nclose`, internal `resolv_context` access.
- **Integration role:** Validates scalability and identity/isolation properties of per-state resolver contexts.
- **Risks:** Heavy memory/time load; depends on internal extension index layout.
- **Study notes:** Confirms config object sharing while maintaining unique per-state extension identifiers.

