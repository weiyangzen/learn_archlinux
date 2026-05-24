## `sources/base-system/curl/tests/unit/unit1660.c`
- **Purpose:** Exercises HSTS cache lifecycle: load from file, parse `Strict-Transport-Security` variants, domain matching, expiry simulation, deletion (`max-age=0`), and save.
- **Important symbols/config:** `headers[]` scripted cases; `Curl_hsts_parse`, `hsts_check`, `Curl_hsts_loadfile`, `Curl_hsts_save`; global `deltatime++` simulates passing seconds.
- **Dependencies:** Built only when HTTP and HSTS are enabled; uses `urldata.h`, `hsts.h`, curl easy/global init.
- **Integration role:** Regression coverage for HSTS parser and in-memory policy table behavior including subdomain logic.
- **Risks:** Heavy reliance on printed output (`showsts`) for inspection; time simulation via global test clock coupling can hide real-time issues.
- **Study notes:** Good reference for expected parse accept/reject cases and HSTS domain-match semantics.

## `sources/base-system/curl/tests/unit/unit1661.c`
- **Purpose:** Verifies `bufref` ownership semantics: init/set/read/memdup/free and destructor invocation correctness.
- **Important symbols/config:** `freecount`, `test_free`, `Curl_bufref_init/set/ptr/len/memdup0/free`.
- **Dependencies:** `bufref.h`, `unitcheck.h`.
- **Integration role:** Protects low-level buffer-reference contract used across subsystems.
- **Risks:** Single-threaded only; destructor behavior under concurrent use is out of scope.
- **Study notes:** `Curl_bufref_memdup0` is expected to free prior owned memory and NUL-terminate duplicated data.

## `sources/base-system/curl/tests/unit/unit1663.c`
- **Purpose:** Tests interface binding string parsing (`dev`, `if!`, `host!`, `ifhost!` forms).
- **Important symbols/config:** `t1663_parse`, `Curl_parse_interface`, expected `dev/iface/host` outputs and error codes.
- **Dependencies:** `cf-socket.h`, network headers, global init.
- **Integration role:** Guards parsing used before socket/connect setup for interface/host binding options.
- **Risks:** Parser edge behavior for unusual delimiter combinations may still depend on upstream callers.
- **Study notes:** Invalid empty postfixes are explicitly rejected; extra `!` payload may be treated as literal tail in some modes.

## `sources/base-system/curl/tests/unit/unit1664.c`
- **Purpose:** Probe-tests curl string token/parsing helpers across many lexical edge cases.
- **Important symbols/config:** `curlx_str_word`, `curlx_str_until`, `curlx_str_quotedword`, `curlx_str_number/hex/octal`, `curlx_str_single`, `curlx_str_newline`.
- **Dependencies:** `unitcheck.h` plus string helper internals.
- **Integration role:** Smoke/diagnostic coverage for shared parser primitives used in protocol/state parsers.
- **Risks:** Mostly prints results without strict assertions, so regressions may be less detectable automatically.
- **Study notes:** Useful as a corpus of parser inputs for future fuzzing/property tests.

## `sources/base-system/curl/tests/unit/unit1666.c`
- **Purpose:** Validates ASN.1 OID binary-to-dotted conversion (`encodeOID`) including malformed and overflow cases.
- **Important symbols/config:** `test_specs[]` with `OID(...)`; `encodeOID`; dynbuf limit intentionally set to `100` to trigger `CURLE_TOO_LARGE`.
- **Dependencies:** Built only with selected TLS backends (`GNUTLS/SCHANNEL/MBEDTLS/RUSTLS`); uses `vtls/x509asn1.h`.
- **Integration role:** Core correctness for certificate OID rendering/parsing in TLS certificate info paths.
- **Risks:** Backend-gated; coverage absent on builds without supported TLS backends.
- **Study notes:** Includes strong malformed-VLQ and truncation coverage.

## `sources/base-system/curl/tests/unit/unit1667.c`
- **Purpose:** Broadly tests ASN.1 element-to-string conversion (`ASN1tostr`) for many ASN.1 tags and edge cases.
- **Important symbols/config:** `struct Curl_asn1Element` setup in `test1667`; tags for string/time/OID/NULL/octet/bit/int/enum/bool.
- **Dependencies:** Same TLS-backend gate as 1666; `vtls/x509asn1.h`.
- **Integration role:** Protects certinfo text extraction and diagnostics from malformed cert payloads.
- **Risks:** Buffer-length logic is subtle (explicit NUL handling), so length-vs-content assertions are critical.
- **Study notes:** Complements unit1666 by validating higher-level type rendering, not just OID conversion.

## `sources/base-system/curl/tests/unit/unit1668.c`
- **Purpose:** Tests FTP `213` timestamp parsing (`ftp_213_date`) acceptance/rejection behavior.
- **Important symbols/config:** `test_specs[]` includes valid forms, ignored fractions, malformed chars, length issues, and time overflows.
- **Dependencies:** Built when FTP is enabled.
- **Integration role:** Ensures robust handling of FTP MDTM-like server date responses.
- **Risks:** Accepts some invalid calendar values by design (e.g., month/day zero), which may surprise consumers.
- **Study notes:** Distinguishes strict syntactic failures from intentionally lenient semantic date checks.

## `sources/base-system/curl/tests/unit/unit1669.c`
- **Purpose:** Minimal altsvc file load test verifying entry-limit handling.
- **Important symbols/config:** `Curl_altsvc_init/load`, `Curl_llist_count(&asi->list) == MAX_ALTSVC_ENTRIES`.
- **Dependencies:** Requires HTTP and ALTSVC; uses `altsvc.h`, `urldata.h`.
- **Integration role:** Sanity check that altsvc loader enforces configured maximum entries.
- **Risks:** Does not validate per-entry content correctness or save roundtrip.
- **Study notes:** Good starting point for extending altsvc parser tests beyond count checks.

## `sources/base-system/curl/tests/unit/unit1674.c`
- **Purpose:** Stress-tests HSTS file loading with more than max entries.
- **Important symbols/config:** `render_unit1674()` writes `MAX_HSTS_ENTRIES + 5`; test expects final list count capped at `MAX_HSTS_ENTRIES`.
- **Dependencies:** Requires HTTP+HSTS; uses `Curl_hsts_loadfile/save`.
- **Integration role:** Guards memory/size bound enforcement on HSTS persistence input.
- **Risks:** Verifies only count cap, not eviction order or exact retained subset.
- **Study notes:** Pairs naturally with unit1660 functional parser tests.

## `sources/base-system/curl/tests/unit/unit1675.c`
- **Purpose:** Multi-area URL internals test: IPv4 normalization, URL encoding, IPv6 host/zone parsing, file URL parsing, and same-origin checks.
- **Important symbols/config:** `ipv4_normalize`, `urlencode_str`, `ipv6_parse`, `parse_file`, `Curl_url_same_origin`; large table-driven cases.
- **Dependencies:** `urlapi-int.h`, dynbuf; some HTTP/SSL-conditional same-origin cases.
- **Integration role:** High-value regression suite for URL canonicalization and security-relevant origin logic.
- **Risks:** Complex mixed assertions; failures can be hard to localize without splitting per function.
- **Study notes:** Strong corpus for canonicalization behavior (octal/hex IPv4 forms, query space/plus behavior).

## `sources/base-system/curl/tests/unit/unit1676.c`
- **Purpose:** Regression test for X.509 DH public key extraction path (`dhpublicnumber`) in certinfo.
- **Important symbols/config:** Hand-crafted DER cert; checks `dh(p)`, `dh(g)`, `dh(pub_key)` extracted as distinct expected values.
- **Dependencies:** TLS backend support required; uses `Curl_extract_certinfo`.
- **Integration role:** Prevents subtle ASN.1 traversal bug where `g` could re-read `p`.
- **Risks:** Extremely specific fixture; broad parser correctness still depends on other tests/fuzzing.
- **Study notes:** Good template for building minimal cert fixtures that target a single parser branch.

## `sources/base-system/curl/tests/unit/unit1979.c`
- **Purpose:** Validates AWS SigV4 canonical path generation (`canon_path`) with normalize on/off.
- **Important symbols/config:** Cases for `=`, `%`-encoded segments, spaces/plus, repeated slashes, relative segments.
- **Dependencies:** Requires HTTP + AWS support; `http_aws_sigv4.h`.
- **Integration role:** Protects request-signing correctness for AWS-compatible services.
- **Risks:** Focused on path only; full canonical request correctness also depends on headers/query/body hash logic.
- **Study notes:** Demonstrates double-encoding expectations in some service paths (e.g., already-encoded ARN components).

## `sources/base-system/curl/tests/unit/unit1980.c`
- **Purpose:** Validates AWS SigV4 canonical query generation (`canon_query`): sorting, encoding, blank values, plus/space handling.
- **Important symbols/config:** Cases with missing value keys, malformed percent-like input, Unicode-encoded keys ordering.
- **Dependencies:** HTTP + AWS support.
- **Integration role:** Companion to unit1979; query canonicalization is critical for signature match.
- **Risks:** Does not directly validate duplicate-key stable ordering semantics beyond provided cases.
- **Study notes:** Confirms `+` normalization to `%20` semantics expected by SigV4 canonicalization.

## `sources/base-system/curl/tests/unit/unit2600.c`
- **Purpose:** Simulates Happy Eyeballs connection scheduling using a custom connection filter that fails after controlled delays.
- **Important symbols/config:** `test_case` matrix; `cf_test_create/connect/destroy`; checks family attempt counts, ordering delays, duration bounds, max concurrency.
- **Dependencies:** Deep internals (`connect.h`, `cfilters.h`, `cf-ip-happy.h`, `multiif.h`); optional IPv6 sections.
- **Integration role:** High-confidence behavioral test for address-family race strategy and connection attempt throttling.
- **Risks:** Timing-sensitive; CI jitter explicitly tolerated (`CURLE_OPERATION_TIMEDOUT` accepted), so flaky boundaries remain possible.
- **Study notes:** Strong example of dependency injection via transport provider hook for network scheduler tests.

## `sources/base-system/curl/tests/unit/unit2601.c`
- **Purpose:** Exercises `bufq` chunked queue operations under varied chunk sizes, read/write sizes, spare-chunk policies, and soft-limit mode.
- **Important symbols/config:** `check_bufq`; `BUFQ_OPT_NONE/NO_SPARES/SOFT_LIMIT`; integrity debug helpers (`tail_err`, `dump_bufq`).
- **Dependencies:** `bufq.h`, optional `bufc_pool`.
- **Integration role:** Guards buffering correctness for internal producer/consumer paths.
- **Risks:** Heavy stateful loops; subtle off-by-one errors may still hide outside tested parameter sets.
- **Study notes:** Good reference for expected full/empty semantics and read/write return contracts (`CURLE_AGAIN` handling).

## `sources/base-system/curl/tests/unit/unit2602.c`
- **Purpose:** Tests dynamic header store (`dynhds`) capacity, length limits, case-insensitive lookup/removal, H1 line parsing/formatting.
- **Important symbols/config:** `Curl_dynhds_add/set/get/cget/cadd/h1_cadd_line/h1_dprint`, `dynhds_remove/count_name`.
- **Dependencies:** `dynhds.h`, `dynbuf`.
- **Integration role:** Validates core header container used by HTTP request/response handling.
- **Risks:** Late-section flow is non-obvious (conditional block guarded by expected failure, then print on freed/reset state); maintenance readability risk.
- **Study notes:** Useful for understanding entry-count vs total-bytes limits and case-folded name APIs.

## `sources/base-system/curl/tests/unit/unit2603.c`
- **Purpose:** Validates incremental HTTP/1 request parser assembly across segmented input and method/request-target variants.
- **Important symbols/config:** `h1_req_parser`, `Curl_h1_req_parse_read`, `parse_success`, `tcase` expectations (method/scheme/authority/path/header count/remainder).
- **Dependencies:** HTTP enabled; `http1.h`, `urldata.h`.
- **Integration role:** Protects parser behavior used when curl ingests raw HTTP/1 request-like data (proxy/tunnel/internal flows).
- **Risks:** Success-path focused; explicit negative/error-case coverage is limited here.
- **Study notes:** Includes custom-method-with-space scenario (`IN SANE`) and default-scheme propagation.

## `sources/base-system/curl/tests/unit/unit2604.c`
- **Purpose:** Tests SSH pathname token parsing/quoting/home expansion (`Curl_get_pathname`).
- **Important symbols/config:** Cases cover escaped quotes/backslashes, unterminated quotes, whitespace-only input, `"/~/"` expansion, oversized input (`CURLE_TOO_LARGE`).
- **Dependencies:** `USE_SSH`; `vssh/vssh.h`.
- **Integration role:** Ensures robust parsing of SCP/SFTP quote/path arguments.
- **Risks:** Mixed parser and shell-like behavior can be platform/user-surprising; edge quoting semantics are subtle.
- **Study notes:** Good catalog of accepted vs rejected quote escapes and pointer advancement expectations.

## `sources/base-system/curl/tests/unit/unit2605.c`
- **Purpose:** Verifies SSH range string parsing (`Curl_ssh_range`) against file size.
- **Important symbols/config:** Cases for bounded/open/suffix ranges, spacing rules, overflow, negatives, reversed bounds.
- **Dependencies:** `USE_SSH`, curl easy init.
- **Integration role:** Guards partial-download semantics for SSH-based protocols.
- **Risks:** Strict whitespace policy may be surprising (`" 2 - 3"` rejected while `"2 - 3"` accepted).
- **Study notes:** Clearly documents expected `start,size` outputs for each syntax.

## `sources/base-system/curl/tests/unit/unit3200.c`
- **Purpose:** Tests `Curl_get_line` behavior with newline/no-newline, oversized lines, extra trailing text, and control char `^Z`.
- **Important symbols/config:** Writes custom test files directly; line buffer cap at 4096; checks EOF handling and long-line truncation behavior.
- **Dependencies:** Enabled when any of cookies/altsvc/hsts/netrc features are enabled.
- **Integration role:** Protects shared config-file line reader used by several persistence/parsing subsystems.
- **Risks:** File I/O dependent; platform text/binary mode differences can be delicate.
- **Study notes:** Shows that missing newline gets normalized to line ending in returned data.

## `sources/base-system/curl/tests/unit/unit3205.c`
- **Purpose:** Validates TLS cipher-suite ID/name mapping and cipher-list token walking.
- **Important symbols/config:** Large `test_cs_list`; `Curl_cipher_suite_lookup_id/get_str/walk_str`; RFC vs OpenSSL naming preferences.
- **Dependencies:** Only mbedTLS/rustls builds (with much larger matrix on mbedTLS).
- **Integration role:** Ensures consistent parsing/formatting of cipher lists across backend-specific naming variants.
- **Risks:** Table maintenance burden is high; backend capability drift can age expectations.
- **Study notes:** Includes alias handling nuance (`EDH` vs `DHE`) and negative cases (`GIBBERISH`).

## `sources/base-system/curl/tests/unit/unit3211.c`
- **Purpose:** Tests fixed-capacity `uint32_bset` bitset operations and resizing.
- **Important symbols/config:** `Curl_uint32_bset_*` add/remove/contains/iterate/count/resize; capacity rounds to multiples of 64.
- **Dependencies:** `uint-bset.h`.
- **Integration role:** Validates foundational integer-set primitive likely used in schedulers/state tracking.
- **Risks:** Assumes insertion order aligns with iterator expectations from sorted input arrays.
- **Study notes:** Explicitly checks out-of-range add rejection and element retention after grow/shrink.

## `sources/base-system/curl/tests/unit/unit3212.c`
- **Purpose:** Tests `uint32_tbl` key-to-pointer table allocation/removal/iteration/resize behavior.
- **Important symbols/config:** `Curl_uint32_tbl_add/remove/get/contains/first/next/resize`; key reuse and wrap-around scenarios.
- **Dependencies:** `uint-table.h`.
- **Integration role:** Guards ID allocation table semantics used by internal registries.
- **Risks:** Uses one dummy pointer for all entries; value-distinguishing bugs would not be detected here.
- **Study notes:** Strong coverage of key recycling guarantees after clear/remove/full-table cycles.

## `sources/base-system/curl/tests/unit/unit3213.c`
- **Purpose:** Tests sparse paged bitset (`uint32_spbset`) operations on dense and highly sparse key distributions.
- **Important symbols/config:** `Curl_uint32_spbset_*` add/remove/contains/iterate/count.
- **Dependencies:** `uint-spbset.h`.
- **Integration role:** Complements fixed-capacity bitset tests with sparse-space behavior.
- **Risks:** No explicit resize API coverage (structure likely auto-manages sparse pages).
- **Study notes:** Includes very spread key set (`s3`) to validate sparse indexing paths.

## `sources/base-system/curl/tests/unit/unit3214.c`
- **Purpose:** Enforces size ceilings for key internal/public structs.
- **Important symbols/config:** `checksize`; macros like `MAX_CURL_EASY`, `MAX_CONNECTDATA`, etc.
- **Dependencies:** `urldata.h` and public headers providing struct definitions.
- **Integration role:** Acts as ABI/memory-footprint guardrail to catch silent struct growth.
- **Risks:** Thresholds are manual and architecture-sensitive; may need periodic recalibration.
- **Study notes:** Useful early warning for cache-footprint regressions and public-struct compatibility concerns.

## `sources/base-system/curl/tests/unit/unit3216.c`
- **Purpose:** Verifies token-bucket rate limiter behavior (`ratelimit.h`) for unlimited, fixed rate, burst cap, blocking/unblocking.
- **Important symbols/config:** `Curl_rlimit_init/avail/drain/wait_ms/block`; explicit timestamp manipulation.
- **Dependencies:** `ratelimit.h`, `curltime`.
- **Integration role:** Protects throughput throttling logic used by transfer pacing.
- **Risks:** Manual `tv_usec` edits “cheat” second carry; portability of edge math assumptions should be watched.
- **Study notes:** Clear behavioral contract for negative token debt and computed wait times.

## `sources/base-system/curl/tests/unit/unit3219.c`
- **Purpose:** Checks protocol bitmask policy (`CURLPROTO_MASK`) includes public bits and excludes internal-only bits.
- **Important symbols/config:** Assertions for `HTTP`, `GOPHERS` included; `WS/WSS/MQTTS` excluded.
- **Dependencies:** `protocol.h`.
- **Integration role:** Prevents accidental exposure of non-public/internal protocol flags through mask.
- **Risks:** Needs updates when protocol bit assignments evolve.
- **Study notes:** Small but important compatibility/security guard.

## `sources/base-system/curl/tests/unit/unit3300.c`
- **Purpose:** Tests thread pool behavior under different min/max worker and signaling patterns.
- **Important symbols/config:** `Curl_thrdpool_create/signal/await_idle/destroy`; callbacks `take/process/return`; checks taken/returned counts.
- **Dependencies:** `USE_THREADS`; `thrdpool.h`.
- **Integration role:** Validates concurrency infrastructure used for asynchronous background work.
- **Risks:** Timing-sensitive destroy-without-join case can be sanitizer/noise-prone on slow systems.
- **Study notes:** Good operational map for how `min` workers and signal demand interact.

## `sources/base-system/curl/tests/unit/unit3301.c`
- **Purpose:** Tests threaded queue (`thrdqueue`) create/send/process/receive lifecycle and done signaling.
- **Important symbols/config:** `Curl_thrdq_create/send/recv/destroy`, `thrdq_await_done`; event callback sets `ctx.event`.
- **Dependencies:** `USE_THREADS`; `thrdqueue.h`, `curl_threads.h`.
- **Integration role:** Ensures producer/consumer queue correctness for threaded processing pipelines.
- **Risks:** Uses very short sleeps; race-sensitive behavior may vary under extreme load.
- **Study notes:** Confirms received items are post-processed (`processed` bit set) before handoff.

## `sources/base-system/curl/tests/unit/unit3302.c`
- **Purpose:** Verifies `CURLOPT_GSSAPI_DELEGATION` option bit handling and masking.
- **Important symbols/config:** checks storing `CURLGSSAPI_DELEGATION_FLAG`, `..._POLICY_FLAG`, combined flags, clear behavior, unknown-bit masking.
- **Dependencies:** GSSAPI or Windows SSPI builds; `urldata.h`.
- **Integration role:** Protects auth-option configuration correctness before negotiation layers consume it.
- **Risks:** Option-storage test only; does not validate runtime delegation behavior with real auth exchanges.
- **Study notes:** Confirms API contract: unknown bits ignored, known bits preserved.

## `sources/base-system/curl/tests/unit/unit3303.c`
- **Purpose:** Ensures SSL connection reuse match logic rejects mismatched mTLS fields (key, key type, cert type, key password).
- **Important symbols/config:** `Curl_ssl_easy_config_complete`, `Curl_ssl_conn_config_init`, `Curl_ssl_conn_config_match`.
- **Dependencies:** `USE_SSL`; `vtls/vtls.h`, `urldata.h`.
- **Integration role:** Critical for safe connection reuse boundaries in TLS sessions.
- **Risks:** Uses direct struct field swapping in test; backend-specific subtleties beyond primary config may still exist.
- **Study notes:** Provides explicit baseline/restoration pattern for match/non-match expectations.

## `sources/base-system/curl/tests/unit/unit3304.c`
- **Purpose:** Tests TLS session-cache peer key composition/discrimination for mTLS-identifying fields.
- **Important symbols/config:** `Curl_ssl_peer_key_build`; `ssl_primary_config` fields `key`, `key_type`, `cert_type`, `key_passwd`.
- **Dependencies:** `USE_SSL`; `peer.h`, `vtls/vtls_scache.h`.
- **Integration role:** Ensures session-cache keys separate connections that must not share TLS auth context.
- **Risks:** Intentional rule that `key_passwd` is excluded from key requires separate secure compare path correctness.
- **Study notes:** Confirms case-insensitive normalization for `cert_type` and `key_type` in key generation.
