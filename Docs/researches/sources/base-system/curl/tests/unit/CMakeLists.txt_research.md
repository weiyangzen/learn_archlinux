# Research: sources/base-system/curl/tests/unit/CMakeLists.txt

Source group: `group-001400-01b930fce655`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/tests/unit/.gitignore`
- **Purpose:** Ignore generated unit-test bundle artifacts.
- **Important symbols/config:** `units`, `units.c`.
- **Dependencies:** Matches `BUNDLE = units` generation in build scripts.
- **Integration role:** Keeps generated test runner files out of version control.
- **Risks / study notes:** If bundle name changes in `Makefile.inc`, this ignore list must stay aligned.

### `sources/base-system/curl/tests/unit/CMakeLists.txt`
- **Purpose:** CMake build logic for curl unit-test bundle executable.
- **Important symbols/config:** `curl_transform_makefile_inc`, `BUNDLE`, `TESTS_C`, `_CURL_TESTS_CONCAT`, `mk-unity.pl`, `curlu-unitprotos`.
- **Dependencies:** Perl script `scripts/mk-unity.pl`; generated `unitprotos.h`; links against `curlu`.
- **Integration role:** Produces a single `units` executable from many `unitNNNN.c` files; wires optional clang-tidy target.
- **Risks / study notes:** Build behavior diverges on `_CURL_TESTS_CONCAT`; include path correctness is critical because generated bundle includes source files directly.

### `sources/base-system/curl/tests/unit/Makefile.am`
- **Purpose:** Autotools equivalent of unit-test build orchestration.
- **Important symbols/config:** `AM_CPPFLAGS`, `BUILD_UNITTESTS`, `$(BUNDLE).c` generation, `LDADD = libcurlu.la`, `checksrc`.
- **Dependencies:** `Makefile.inc`, `mk-unity.pl`, top-level generated `lib/unitprotos.h`.
- **Integration role:** Enables unit tests in Autotools builds and runs style checks (`checksrc`) in non-CI mode.
- **Risks / study notes:** Requires debug-enabled build; conditional branches can silently produce no unit binary if `BUILD_UNITTESTS` is off.

### `sources/base-system/curl/tests/unit/Makefile.inc`
- **Purpose:** Shared test manifest consumed by both CMake and Autotools.
- **Important symbols/config:** `BUNDLE = units`, `FIRST_C = ../libtest/first.c`, long `TESTS_C` list.
- **Dependencies:** Included by `CMakeLists.txt` and `Makefile.am`.
- **Integration role:** Single source of truth for which unit tests are compiled.
- **Risks / study notes:** Missing/extra file entries cause tests not to build or stale tests to linger.

### `sources/base-system/curl/tests/unit/README.md`
- **Purpose:** Developer guide for building, running, debugging, and writing curl unit tests.
- **Important symbols/config:** Debug build requirement; `UNITTEST` keyword convention; `unitprotos.h` generation model.
- **Dependencies:** `runtests.pl`, `tests/data/testNNNN`, `scripts/extract-unit-protos`.
- **Integration role:** Documents the architecture: internal static functions become testable via `UNITTEST`.
- **Risks / study notes:** Process-heavy flow (new C test + data test file + manifest updates) is easy to partially apply.

### `sources/base-system/curl/tests/unit/unit1300.c`
- **Purpose:** Validates linked-list primitives (`llist`) behavior across insert/remove/append scenarios.
- **Important symbols/config:** `Curl_llist_init`, `Curl_llist_insert_next`, `Curl_node_remove`, `Curl_llist_append`, `Curl_llist_destroy`.
- **Dependencies:** `llist.h`, `unitcheck.h`.
- **Integration role:** Regression protection for core container logic used widely in libcurl internals.
- **Risks / study notes:** Uses stack-allocated nodes and many pointer invariants; good for studying expected head/tail/prev/next semantics.

### `sources/base-system/curl/tests/unit/unit1302.c`
- **Purpose:** Tests base64/base64url encode-decode correctness and invalid-input rejection.
- **Important symbols/config:** `curlx_base64_encode`, `curlx_base64url_encode`, `curlx_base64_decode`, expected `CURLE_BAD_CONTENT_ENCODING`.
- **Dependencies:** `urldata.h`, `url.h` (`curlx_safefree`).
- **Integration role:** Guards auth/token encoding correctness and parser strictness.
- **Risks / study notes:** Includes binary and malformed edge cases; decode robustness is security-relevant.

### `sources/base-system/curl/tests/unit/unit1303.c`
- **Purpose:** Verifies timeout computation (`timeleft_now_ms`) under many timeout/connect-state combinations.
- **Important symbols/config:** `easy->set.timeout`, `easy->set.connecttimeout`, `easy->mstate`, `MSTATE_INIT/MSTATE_DO`.
- **Dependencies:** `connect.h`, `Curl_easy` progress timestamps.
- **Integration role:** Protects connection/operation timeout semantics.
- **Risks / study notes:** Highly state-dependent; assumptions on state enums and start times must match internals.

### `sources/base-system/curl/tests/unit/unit1304.c`
- **Purpose:** Tests `.netrc` credential lookup behavior (host/user match and non-leakage).
- **Important symbols/config:** `Curl_netrc_scan`, `NETRC_OK/NETRC_NO_MATCH`, `Curl_creds_*`.
- **Dependencies:** `netrc.h`, `creds.h`; skipped if `CURL_DISABLE_NETRC`.
- **Integration role:** Validates credential sourcing path for legacy auth flows.
- **Risks / study notes:** Ensures password is not exposed on non-matching user cases.

### `sources/base-system/curl/tests/unit/unit1305.c`
- **Purpose:** Exercises DNS cache lifecycle/memory management setup.
- **Important symbols/config:** `Curl_dnscache_init/destroy`, `Curl_hash_add`, `Curl_dns_entry`.
- **Dependencies:** `dnscache.h`, `hash.h`, `curl_addrinfo.h`.
- **Integration role:** Sanity-check for cache insertion/free behavior.
- **Risks / study notes:** Conditional path keyed by `testnum == 1306` is non-obvious and couples behavior across test numbering.

### `sources/base-system/curl/tests/unit/unit1307.c`
- **Purpose:** Massive fnmatch compatibility and edge-case test suite.
- **Important symbols/config:** `Curl_fnmatch`, expected result masks for Linux/macOS/custom behavior.
- **Dependencies:** `curl_fnmatch.h`; skipped if `CURL_DISABLE_FTP`.
- **Integration role:** Protects wildcard matching used by FTP/related filename filters.
- **Risks / study notes:** Platform-differing expectations are encoded explicitly; great corpus for parser stress.

### `sources/base-system/curl/tests/unit/unit1309.c`
- **Purpose:** Validates splay tree insert/remove/getbest behavior with duplicates and ordered removals.
- **Important symbols/config:** `Curl_splayinsert`, `Curl_splayremove`, `Curl_splaygetbest`, `Curl_splayset/get`.
- **Dependencies:** `splay.h`.
- **Integration role:** Regression checks for timer/event structures using splay trees.
- **Risks / study notes:** Test prints tree states; useful for studying balancing and same-key chains.

### `sources/base-system/curl/tests/unit/unit1323.c`
- **Purpose:** Tests millisecond time-difference helper.
- **Important symbols/config:** `curlx_timediff_ms`.
- **Dependencies:** `curltime`, `timediff_t`.
- **Integration role:** Guards timing math used broadly in progress/timeout code.
- **Risks / study notes:** Minimal cases; does not stress overflow boundaries.

### `sources/base-system/curl/tests/unit/unit1330.c`
- **Purpose:** Tiny allocation/free smoke test.
- **Important symbols/config:** `curlx_malloc`, `curlx_safefree`.
- **Dependencies:** allocator wrappers in curl core.
- **Integration role:** Basic sanity anchor for memory wrappers.
- **Risks / study notes:** Very low coverage by itself.

### `sources/base-system/curl/tests/unit/unit1395.c`
- **Purpose:** Extensive `dedotdotify` path-normalization test matrix.
- **Important symbols/config:** `dedotdotify(input, len, &out)`.
- **Dependencies:** path canonicalization logic from core URL handling.
- **Integration role:** Protects traversal/path cleanup semantics for URL/path processing.
- **Risks / study notes:** Security-sensitive area; includes encoded-dot and mixed absolute/relative variants.

### `sources/base-system/curl/tests/unit/unit1396.c`
- **Purpose:** Tests `curl_easy_escape` / `curl_easy_unescape` behavior and lengths.
- **Important symbols/config:** mixed valid/invalid percent encodings, explicit length handling (`inlen=0` or specific lengths).
- **Dependencies:** public easy API and global init/cleanup path.
- **Integration role:** API-level regression coverage for URL encoding helpers.
- **Risks / study notes:** Includes binary bytes and malformed escapes; useful for API contract clarification.

### `sources/base-system/curl/tests/unit/unit1397.c`
- **Purpose:** Validates certificate hostname wildcard matching rules.
- **Important symbols/config:** `Curl_cert_hostcheck(pattern, host)`.
- **Dependencies:** `vtls/hostcheck.h`; only in OpenSSL or Schannel builds.
- **Integration role:** TLS identity verification correctness guard.
- **Risks / study notes:** Hostname wildcard policy is security-critical; compile-time backend gating means uneven coverage.

### `sources/base-system/curl/tests/unit/unit1398.c`
- **Purpose:** Stress tests `curl_msnprintf` formatting edge cases and limits.
- **Important symbols/config:** negative precision/width, truncation, many format segments (128/129), positional format case.
- **Dependencies:** curl printf implementation.
- **Integration role:** Ensures predictable, bounded formatting for internal logging/strings.
- **Risks / study notes:** Hard-coded expectations can break with intentional formatter behavior changes.

### `sources/base-system/curl/tests/unit/unit1399.c`
- **Purpose:** Tests progress timer accumulation behavior across redirect-like scenario.
- **Important symbols/config:** `Curl_pgrsTime`, timer fields (`t_nslookup`, `t_starttransfer`, etc.), `t_redirect`.
- **Dependencies:** `progress.h`, `urldata.h`.
- **Integration role:** Protects user-visible transfer timing metrics.
- **Risks / study notes:** Uses manual struct setup; relies on exact timer update semantics.

### `sources/base-system/curl/tests/unit/unit1600.c`
- **Purpose:** Verifies NT hash generation for NTLM.
- **Important symbols/config:** `Curl_ntlm_core_mk_nt_hash`, fixed expected digest bytes.
- **Dependencies:** `curl_ntlm_core.h`; gated by NTLM/backend macros.
- **Integration role:** Auth correctness regression for NTLM paths.
- **Risks / study notes:** Backend-conditioned; may not execute in many builds.

### `sources/base-system/curl/tests/unit/unit1601.c`
- **Purpose:** MD5 digest known-answer tests.
- **Important symbols/config:** `Curl_md5it`, `MD5_DIGEST_LEN`.
- **Dependencies:** MD5 support via NTLM core or Digest auth paths.
- **Integration role:** Crypto primitive correctness where still needed.
- **Risks / study notes:** Conditional compilation narrows runtime coverage.

### `sources/base-system/curl/tests/unit/unit1602.c`
- **Purpose:** Basic hash-table add/clean/add lifecycle test with dynamic values.
- **Important symbols/config:** `Curl_hash_init/add/clean/destroy`, custom value destructor.
- **Dependencies:** `hash.h`.
- **Integration role:** Verifies cleanup and reinsertion behavior.
- **Risks / study notes:** Uses `sizeof(int)` as key length; this is a narrow usage pattern.

### `sources/base-system/curl/tests/unit/unit1603.c`
- **Purpose:** More complete hash-table behavioral tests (collisions, deletes, replacement, per-element dtor).
- **Important symbols/config:** `Curl_hash_add`, `Curl_hash_add2`, `Curl_hash_pick`, `Curl_hash_delete`, `elem_dtor_calls`.
- **Dependencies:** `hash.h`.
- **Integration role:** Core container correctness under collision-heavy conditions.
- **Risks / study notes:** Hash distribution assumptions are architecture-sensitive (test warns about reduced coverage).

### `sources/base-system/curl/tests/unit/unit1605.c`
- **Purpose:** Confirms negative-length inputs to escape/unescape are rejected.
- **Important symbols/config:** `curl_easy_escape(..., -1)`, `curl_easy_unescape(..., -1, ...)`.
- **Dependencies:** easy API.
- **Integration role:** Input-validation guard for public API misuse.
- **Risks / study notes:** Focused only on one invalid-length class.

### `sources/base-system/curl/tests/unit/unit1606.c`
- **Purpose:** Tests low-speed timeout logic (`pgrs_speedcheck`) over synthetic time/speed evolution.
- **Important symbols/config:** `CURLOPT_LOW_SPEED_LIMIT`, `CURLOPT_LOW_SPEED_TIME`, `runawhile`.
- **Dependencies:** `progress.h`, `urldata.h`.
- **Integration role:** Ensures timeout triggers match contract under slow transfers.
- **Risks / study notes:** Deterministic synthetic clock; not a real transfer integration test.

### `sources/base-system/curl/tests/unit/unit1607.c`
- **Purpose:** Validates `CURLOPT_RESOLVE` parsing and DNS cache entry creation (including IPv6 and permanence).
- **Important symbols/config:** `Curl_loadhostpairs`, `multi->dnscache`, address-order expectations.
- **Dependencies:** `connect.h`, `curl_addrinfo.h`, multi/easy handles.
- **Integration role:** Protects host override feature semantics used in testing and advanced routing.
- **Risks / study notes:** Platform-dependent IPv6 path (`USE_IPV6`); tests many malformed list forms.

### `sources/base-system/curl/tests/unit/unit1608.c`
- **Purpose:** Checks DNS address shuffling changes linked-list order when enabled.
- **Important symbols/config:** `CURLOPT_DNS_SHUFFLE_ADDRESSES`, `dns_shuffle_addr`.
- **Dependencies:** `urldata.h`, `curl_addrinfo.h`; disabled by `CURL_DISABLE_SHUFFLE_DNS`.
- **Integration role:** Regression guard for randomized address selection logic.
- **Risks / study notes:** Probabilistic behavior reduced via repeated attempts; still somewhat stochastic.

### `sources/base-system/curl/tests/unit/unit1609.c`
- **Purpose:** Regression test for `CURLOPT_RESOLVE` replacing existing DNS cache entry and making it permanent.
- **Important symbols/config:** repeated `test.com:80` overrides, `Curl_loadhostpairs`.
- **Dependencies:** same hostcache plumbing as 1607.
- **Integration role:** Ensures updates to existing cache entries work and avoid expiry race issues.
- **Risks / study notes:** Recreates handles each iteration; control flow has custom end/error paths that are easy to misread.

### `sources/base-system/curl/tests/unit/unit1610.c`
- **Purpose:** SHA-256 known-answer tests.
- **Important symbols/config:** `Curl_sha256it`, `CURL_SHA256_DIGEST_LENGTH`.
- **Dependencies:** enabled when AWS/Digest/libssh2-related crypto path is built.
- **Integration role:** Hash primitive correctness for signing/auth subsystems.
- **Risks / study notes:** Build-flag dependent execution.

### `sources/base-system/curl/tests/unit/unit1611.c`
- **Purpose:** MD4 known-answer tests (primarily NTLM-related).
- **Important symbols/config:** `Curl_md4it`, `MD4_DIGEST_LENGTH`.
- **Dependencies:** `USE_CURL_NTLM_CORE`.
- **Integration role:** Legacy auth compatibility guard.
- **Risks / study notes:** Only relevant in NTLM-enabled builds.

### `sources/base-system/curl/tests/unit/unit1612.c`
- **Purpose:** HMAC-MD5 known-answer tests.
- **Important symbols/config:** `Curl_hmacit`, `Curl_HMAC_MD5`, `HMAC_MD5_LENGTH`.
- **Dependencies:** same MD5-availability compile conditions as related auth features.
- **Integration role:** Protects Digest/NTLM-style keyed hashing correctness.
- **Risks / study notes:** Limited vectors but precise byte comparisons.

### `sources/base-system/curl/tests/unit/unit1614.c`
- **Purpose:** Tests CIDR and no-proxy matching logic over broad IPv4/IPv6/hostname cases.
- **Important symbols/config:** `cidr4_match`, `cidr6_match`, `Curl_check_noproxy`.
- **Dependencies:** `noproxy.h`; guarded by `DEBUGBUILD` and proxy-disabled flags.
- **Integration role:** Validates bypass rules that affect proxy routing behavior.
- **Risks / study notes:** Policy-sensitive logic; test is extensive but compile-gated.

### `sources/base-system/curl/tests/unit/unit1615.c`
- **Purpose:** SHA-512/256 known-answer tests across varied inputs.
- **Important symbols/config:** `Curl_sha512_256it`, `CURL_SHA512_256_DIGEST_LENGTH`.
- **Dependencies:** `CURL_HAVE_SHA512_256`.
- **Integration role:** Protects algorithms used in modern signing/token flows.
- **Risks / study notes:** Good vector variety (empty, long strings, binary sequence).

### `sources/base-system/curl/tests/unit/unit1616.c`
- **Purpose:** Tests uint32-key hash map set/get/clear behavior with destructor.
- **Important symbols/config:** `Curl_uint32_hash_init/set/get/destroy`, `uint_hash_clear`.
- **Dependencies:** `uint-hash.h`.
- **Integration role:** Coverage for specialized integer-key container used in internals.
- **Risks / study notes:** Simple functional coverage; not deep collision stress.

### `sources/base-system/curl/tests/unit/unit1620.c`
- **Purpose:** Mixed test of easy-handle lifecycle and login-details parser behavior.
- **Important symbols/config:** `Curl_open`, `Curl_connect`, `Curl_init_do`, `curl_easy_duphandle`, `Curl_parse_login_details`, `Curl_freeset`.
- **Dependencies:** `urldata.h`, `url.h`.
- **Integration role:** Guards handle duplication/state propagation and user/pass/options parsing edge cases.
- **Risks / study notes:** Combines unrelated concerns in one test, which can obscure failures’ root cause.

### `sources/base-system/curl/tests/unit/unit1625.c`
- **Purpose:** Tests token matching inside header values.
- **Important symbols/config:** `Curl_compareheader(in, hdr, hdrlen, extract, extractlen)`.
- **Dependencies:** HTTP code path (`!CURL_DISABLE_HTTP`).
- **Integration role:** Header parser correctness for feature negotiation/content handling.
- **Risks / study notes:** Case/spacing/comma-token handling is subtle and security-adjacent for protocol logic.

### `sources/base-system/curl/tests/unit/unit1626.c`
- **Purpose:** Tests extraction and trimming of header values.
- **Important symbols/config:** `Curl_copy_header_value`.
- **Dependencies:** HTTP code path.
- **Integration role:** Normalizes headers before downstream decision logic.
- **Risks / study notes:** Covers whitespace and colon edge cases; useful reference for expected canonicalization.

### `sources/base-system/curl/tests/unit/unit1627.c`
- **Purpose:** Verifies scheme lookup is case-insensitive for known schemes and rejects unknowns.
- **Important symbols/config:** `Curl_get_scheme`, `Curl_strntolower`.
- **Dependencies:** `url.h`, scheme table internals.
- **Integration role:** URL parser front-door correctness.
- **Risks / study notes:** Large negative corpus helps catch accidental over-acceptance.

### `sources/base-system/curl/tests/unit/unit1636.c`
- **Purpose:** Exercises progress-meter formatting helpers (`time2str`, `max6out`) across ranges.
- **Important symbols/config:** fixed-width output checks (7/6 chars).
- **Dependencies:** progress-meter code; disabled with `CURL_DISABLE_PROGRESS_METER`.
- **Integration role:** Ensures stable human-readable progress formatting.
- **Risks / study notes:** Mostly prints and length checks; no strict content assertions for all cases.

### `sources/base-system/curl/tests/unit/unit1650.c`
- **Purpose:** Deep DoH request/response encode-decode test suite with malformed packet coverage.
- **Important symbols/config:** `doh_req_encode`, `doh_resp_decode`, `DOHcode`, `dohentry` addr/cname extraction.
- **Dependencies:** `doh.h`; skipped when `CURL_DISABLE_DOH`.
- **Integration role:** Core parser safety/correctness for DoH DNS handling.
- **Risks / study notes:** High-value parser hardening coverage (short buffers, label loops, partial packets).

### `sources/base-system/curl/tests/unit/unit1651.c`
- **Purpose:** Tests certificate ASN.1 extraction (`Curl_extract_certinfo`) on a real captured cert and mutated bytes.
- **Important symbols/config:** large static DER blob; mutation loop acts as lightweight fuzzing.
- **Dependencies:** `vtls/x509asn1.h`; only selected TLS backends.
- **Integration role:** Defensive parser robustness for cert metadata extraction.
- **Risks / study notes:** Embedded cert is old and huge; test goal is parser resilience, not cert validity.

### `sources/base-system/curl/tests/unit/unit1652.c`
- **Purpose:** Verifies `Curl_infof` formatting/truncation behavior via debug callback capture.
- **Important symbols/config:** debug callback `debugf_cb`, internal tracebuffer-size assumptions (~2048).
- **Dependencies:** `curl_trc.h`, verbose/debug options.
- **Integration role:** Protects logging safety and truncation contracts.
- **Risks / study notes:** Explicitly coupled to internal buffer size; fragile if implementation buffer changes.

### `sources/base-system/curl/tests/unit/unit1653.c`
- **Purpose:** Tests URL port parsing around IPv6 literals, zone IDs, malformed ports, and scheme/no-scheme context.
- **Important symbols/config:** internal `parse_port` via wrapper `my_parse_port`, `curl_url_get(CURLUPART_PORT)`.
- **Dependencies:** `urlapi-int.h` internals plus public URL API.
- **Integration role:** Regression guard for URL parser edge handling.
- **Risks / study notes:** Exercises both tolerant and strict cases; useful for understanding boundary behavior.

### `sources/base-system/curl/tests/unit/unit1654.c`
- **Purpose:** Tests Alt-Svc file load/parse/save and list mutations under varied headers.
- **Important symbols/config:** `Curl_altsvc_init/load/parse/save`, `Curl_llist_count`.
- **Dependencies:** HTTP + ALTSVC features enabled; easy handle for parser context.
- **Integration role:** Protects alternative-service cache behavior.
- **Risks / study notes:** Entry-count assertions make parser side effects explicit; compile-gated by features.

### `sources/base-system/curl/tests/unit/unit1655.c`
- **Purpose:** DoH encoder boundary/overflow validation, including max-QNAME and short-buffer behavior.
- **Important symbols/config:** canary bytes after short buffer; `doh_req_encode` expected error codes.
- **Dependencies:** DoH encoder.
- **Integration role:** Memory-safety regression coverage for request building.
- **Risks / study notes:** Test intentionally probes overwrite scenarios; critical for preventing parser/encoder memory bugs.

### `sources/base-system/curl/tests/unit/unit1656.c`
- **Purpose:** Tests ASN.1 GeneralizedTime string conversion (`GTime2str`) success/error cases.
- **Important symbols/config:** `GTime2str`, `dynbuf`, timezone/frac-second parsing expectations.
- **Dependencies:** TLS backend x509 parser code (`vtls/x509asn1.h`).
- **Integration role:** Cert date formatting correctness and input validation.
- **Risks / study notes:** Includes many malformed inputs; compile-gated by backend features.

### `sources/base-system/curl/tests/unit/unit1657.c`
- **Purpose:** Tests ASN.1 element parser recursion limit for nested indefinite-length constructs.
- **Important symbols/config:** `getASN1Element`, generated nested open/close tags, threshold at depth 17.
- **Dependencies:** x509 ASN.1 parser internals.
- **Integration role:** Parser hardening against deep nesting/stack abuse patterns.
- **Risks / study notes:** Explicit limit behavior is security-relevant and should stay stable.

### `sources/base-system/curl/tests/unit/unit1658.c`
- **Purpose:** Tests HTTPS RR (SVCB/HTTPS) decoding from DoH payload fragments into structured fields.
- **Important symbols/config:** `doh_resp_decode_httpsrr`, `Curl_https_rrinfo`, ALPN/port/hints/ECH handling and ordering rules.
- **Dependencies:** Requires both DoH and HTTPS RR support (`!CURL_DISABLE_DOH && USE_HTTPSRR`).
- **Integration role:** Validates modern DNS-based endpoint metadata parsing used for connection optimization/security.
- **Risks / study notes:** Key-ordering and length validation are strict; broad corpus includes malformed and fully packed records.

