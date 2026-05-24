# Research: sources/security/openssl/test/asn1_string_table_test.c

Source group: `group-027083-0b5f5f898d82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/asn1_internal_test.c`
- **Purpose:** Broad internal ASN.1 regression suite: table ordering, ASN1 method invariants, Unicode/UTF-8 validity, object creation, time conversions (including `int64` POSIX boundaries), and specific bug repro (`OPENSSL_uni2utf8`, CVE-2025-69419 comment).
- **Important symbols/config:** `test_tbl_standard`, `test_standard_methods`, `test_empty_nonoptional_content`, `test_asn1_time_tm_conversions`, `posix_time_test`; macros `MIN_POSIX_TIME`/`MAX_POSIX_TIME`; internal `ossl_asn1_time_from_tm`.
- **Dependencies:** ASN.1, OBJ, EVP, RSA/BN (deprecated low-level), POSIX time helpers (`OPENSSL_posix_to_tm`, `OPENSSL_tm_to_posix`), internal headers (`tbl_standard.h`, `standard_methods.h`), test framework macros.
- **Integration role:** Guards internal ASN.1 tables and conversion logic that many X.509/PKCS paths rely on; catches platform `time_t` variability.
- **Risks:** Strong coupling to internal headers/semantics; platform-dependent branches can hide failures on uncommon ABIs; deprecated RSA APIs retained for internal testing.
- **Study notes:** Compare with `asn1_time_test.c` for overlapping time coverage; track “XXX” comments as known behavior gaps.

### `sources/security/openssl/test/asn1_stable_parse_test.c`
- **Purpose:** Verifies invalid ASN.1 stable string-table config values are rejected via libctx config loading.
- **Important symbols/config:** `-config` CLI option; `test_asn1_stable_parse`; expects `ASN1_R_INVALID_STRING_TABLE_VALUE`.
- **Dependencies:** `OSSL_LIB_CTX_new`, `OSSL_LIB_CTX_load_config`, OpenSSL error queue macros.
- **Integration role:** Ensures config-driven ASN.1 table hardening behaves safely in provider/libctx workflows.
- **Risks:** Only validates one negative path; assumes error queue top entry is the relevant ASN.1 error.
- **Study notes:** Pair with config parser tests to ensure multi-error ordering doesn’t mask this assertion.

### `sources/security/openssl/test/asn1_string_table_test.c`
- **Purpose:** Validates dynamic `ASN1_STRING_TABLE_*` lifecycle (add/get/cleanup).
- **Important symbols/config:** `ASN1_STRING_TABLE_add/get/cleanup`; uses synthetic NIDs.
- **Dependencies:** ASN.1 API plus testutil.
- **Integration role:** Protects mutable string table behavior used by object/string constraints.
- **Risks:** Uses non-reserved arbitrary NIDs; collision assumptions depend on runtime state.
- **Study notes:** Check for concurrent/global-state interactions in broader test runs.

### `sources/security/openssl/test/asn1_string_test.c`
- **Purpose:** Focused tests for `ASN1_BIT_STRING_get_length` and `ASN1_BIT_STRING_set1` validity/DER behavior.
- **Important symbols/config:** Table-driven vectors `abs_get_length_tests` and `abs_set1_tests`; `ADD_ALL_TESTS`.
- **Dependencies:** DER decode/encode (`d2i_ASN1_BIT_STRING`, `i2d_ASN1_BIT_STRING`), ASN.1 bitstring helpers.
- **Integration role:** Enforces bitstring canonicalization/validation relevant to RFC3779-style prefix/address encodings.
- **Risks:** Contains documented “XXX” accepted-but-incorrect decode cases; these are intentionally pinned current behavior.
- **Study notes:** Useful source for future tightening work: separate “known-bad accepted” from “must-pass” vectors.

### `sources/security/openssl/test/asn1_time_test.c`
- **Purpose:** Large ASN.1 time correctness suite: syntax validation, normalize/compare/diff, conversion to/from `time_t`, `tm`, UTC/Generalized forms, and range/edge testing.
- **Important symbols/config:** `tbl_testdata_*`, `asn1_to_utc`, `test_gmtime_diff_limits`, `test_gmtime_range`; signed/unsigned `time_t` gating in `setup_tests`.
- **Dependencies:** `ASN1_TIME_*`, internal `crypto/asn1.h` helpers, `OPENSSL_gmtime[_adj|_diff]`, `test_asn1_string_to_time_t`.
- **Integration role:** Core safety net for cert validity checks and all time parsing/comparison consumers.
- **Risks:** Heavy platform branching; behavior can differ by `time_t` width/signedness; hard-coded epochs require maintenance if semantics evolve.
- **Study notes:** Cross-check with `asn1_internal_test.c` to avoid duplicated blind spots.

### `sources/security/openssl/test/asynciotest.c`
- **Purpose:** TLS handshake/data-path robustness under forced retry-style async BIO behavior and optional one-byte record fragmentation.
- **Important symbols/config:** Custom BIO method `BIO_TYPE_ASYNC_FILTER`; `fragment` global; `test_asyncio` run twice (`ADD_ALL_TESTS(...,2)`).
- **Dependencies:** SSL test helpers (`ssltestlib.h`), `PACKET` parser utilities, TLS record constants.
- **Integration role:** Exercises retry handling and record-boundary assumptions in SSL state machine.
- **Risks:** Global mutable `fragment` and custom BIO state make ordering-sensitive behavior; packet-fragment logic is protocol-format fragile.
- **Study notes:** Good companion to transport-layer fuzzing; inspect failures around ServerHello/CCS fragmentation boundary.

### `sources/security/openssl/test/asynctest.c`
- **Purpose:** Unit tests for ASYNC jobs/wait contexts/memory hooks/default libctx behavior across pauses/resumes.
- **Important symbols/config:** `ASYNC_start_job`, `ASYNC_WAIT_CTX_*`, `test_ASYNC_set_mem_functions`, `change_deflt_libctx`.
- **Dependencies:** `openssl/async.h`, `OSSL_LIB_CTX`, platform async capability (`ASYNC_is_capable`).
- **Integration role:** Verifies async engine primitives used by async-capable integrations and job pools.
- **Risks:** Some paths are capability/platform dependent; custom allocator test may be unsupported and bypassed.
- **Study notes:** Useful map of expected state transitions: `ASYNC_PAUSE`, `ASYNC_FINISH`, `ASYNC_NO_JOBS`.

### `sources/security/openssl/test/bad_dtls_test.c`
- **Purpose:** Manual peer simulation for Cisco `DTLS1_BAD_VER` session resumption, including handshake/MAC specifics and replay-window stress.
- **Important symbols/config:** Hand-built packet templates (`ClientHello`, `HelloVerify`, `ServerHello`, CCS, Finished), `MAC_OFFSET`, replay `tests[]`.
- **Dependencies:** SSL/DTLS APIs, `EVP_PKEY_TLS1_PRF`, HMAC/CBC primitives, `PACKET` parser.
- **Integration role:** Protects legacy DTLS compatibility path and replay handling from regressions.
- **Risks:** Very brittle to protocol-structure or legacy-path refactors; partial manual crypto framing can fail subtly.
- **Study notes:** Track with DTLS record-layer changes; this file encodes protocol assumptions explicitly.

### `sources/security/openssl/test/base64_simdutf_test.c`
- **Purpose:** Differential test: current Base64 encode path vs “old” reference implementation across fuzzed inputs/context flags (including SRP alphabet).
- **Important symbols/config:** `evp_encodeupdate_old`, `evp_encodefinal_old`, `fuzz_fill_encode_ctx`, `test_encode_line_length_reinforced`.
- **Dependencies:** EVP encode context internals (`crypto/evp.h`, `evp_local.h`), libc RNG/time.
- **Integration role:** Regression net for SIMD/optimized encode changes to preserve legacy semantics/output.
- **Risks:** Uses `rand()/srand(time)` (non-deterministic test behavior); direct internal-struct access (`ctx->num`, `ctx->flags`) couples to internals.
- **Study notes:** For reproducibility, consider fixed seed path when debugging CI-only failures.

### `sources/security/openssl/test/bftest.c`
- **Purpose:** Blowfish low-level known-answer tests: raw block ops, ECB/CBC/CFB/OFB modes, variable key-length vectors.
- **Important symbols/config:** Massive static vectors (`ecb_data`, `plain_data`, `cipher_data`, `key_out`); `OPENSSL_NO_BF`/`CHARSET_EBCDIC` handling; optional `-print`.
- **Dependencies:** Deprecated low-level BF APIs (`BF_*`), test options parser.
- **Integration role:** Ensures legacy cipher implementation stability where Blowfish is enabled.
- **Risks:** Uses deprecated APIs intentionally; only present when BF compiled in; endian/legacy-platform quirks historically relevant.
- **Study notes:** Mostly vector conformance; little behavioral fuzzing.

### `sources/security/openssl/test/bio_addr_test.c`
- **Purpose:** Tests `BIO_ADDR` copy/dup correctness across supported families.
- **Important symbols/config:** `families[]` conditioned by `OPENSSL_USE_IPV6` and `OPENSSL_NO_UNIX_SOCK`; helper `bio_addr_is_eq`.
- **Dependencies:** socket structs, `BIO_ADDR_rawmake/rawaddress/rawport`.
- **Integration role:** Validates address object utilities used throughout BIO datagram/socket code.
- **Risks:** AF_UNIX path-size assumptions (NUL handling) are subtle; equality helper ignores ancillary metadata.
- **Study notes:** Extend with negative/malformed addresses if deepening coverage.

### `sources/security/openssl/test/bio_base64_test.c`
- **Purpose:** Extensive matrix testing of Base64 BIO decode behavior across prefixes/suffixes, truncation, retries, whitespace density, line lengths, and `NO_NL`.
- **Important symbols/config:** `test_case`, generated permutations (`test_bio_base64_generated`), corner-case regression, `EOF_RETURN`.
- **Dependencies:** BIO memory/base64 filters, random input generation, internal helper encoder.
- **Integration role:** High-confidence guard for decoder state machine and error/EOF handling semantics.
- **Risks:** Very combinatorial; failures may be hard to localize without case logging; expectations differ under `NO_NL`.
- **Study notes:** The comments document intended acceptance/rejection policy clearly; use as behavior spec.

### `sources/security/openssl/test/bio_callback_test.c`
- **Purpose:** Verifies BIO callback API semantics for both modern `callback_ex` and deprecated callback API.
- **Important symbols/config:** Captured arrays (`my_param_*`), `my_bio_cb_ex`, `my_bio_callback`; checks operation sequencing and parameters.
- **Dependencies:** BIO memory BIO, deprecated API guards (`OPENSSL_NO_DEPRECATED_3_0`).
- **Integration role:** Prevents callback contract regressions affecting observability/instrumentation tooling.
- **Risks:** Fixed `MAXCOUNT` can truncate trace if behavior changes; tightly tied to exact callback call patterns.
- **Study notes:** Good reference for expected callback order around read EOF and ctrl operations.

### `sources/security/openssl/test/bio_comp_test.c`
- **Purpose:** Compression BIO round-trip tests for zlib/brotli/zstd over multiple data patterns/sizes.
- **Important symbols/config:** `do_bio_comp_test`, `sizes[]`, compile-time algorithm guards.
- **Dependencies:** `BIO_f_zlib`, `BIO_f_brotli`, `BIO_f_zstd`, RNG.
- **Integration role:** Ensures compression filter correctness for enabled backends.
- **Risks:** Global buffers and per-test allocation pattern are simple but not concurrency-oriented; compares only full-roundtrip equivalence.
- **Study notes:** Add corruption/error-injection tests if needing decoder robustness coverage.

### `sources/security/openssl/test/bio_core_test.c`
- **Purpose:** Tests `BIO_new_from_core_bio` bridge via dispatch-based libctx.
- **Important symbols/config:** local `OSSL_CORE_BIO` wrapper, `biocbs[]` dispatch table, `OSSL_LIB_CTX_new_from_dispatch`.
- **Dependencies:** Core dispatch API and BIO APIs.
- **Integration role:** Validates provider/core BIO interop abstraction.
- **Risks:** Minimal functional coverage; mostly smoke checks of read/write/gets/puts/ctrl/up_ref/free plumbing.
- **Study notes:** Important for provider-side I/O pathways and custom libctx constructions.

### `sources/security/openssl/test/bio_dgram_test.c`
- **Purpose:** Datagram BIO functional suite: peer/local address behavior, `sendmmsg/recvmmsg`, capability flags, truncation semantics, dgram pair/memory dgram behavior.
- **Important symbols/config:** `test_bio_dgram_impl`, `BIO_MSG` arrays, caps (`BIO_DGRAM_CAP_*`), local-address enable toggles, pair tests including ChaCha-generated random payloads.
- **Dependencies:** sockets, `BIO_new_dgram`, `BIO_s_dgram_mem`, address helpers, optional ChaCha cipher.
- **Integration role:** Critical coverage for QUIC/DTLS-style datagram transport primitives.
- **Risks:** Network-stack/platform variability (AF_INET/AF_INET6/local addr reporting); complex stateful tests can be flaky on unusual platforms.
- **Study notes:** Distinguish kernel-socket behavior vs memory-dgram emulation when triaging failures.

### `sources/security/openssl/test/bio_enc_test.c`
- **Purpose:** Cipher BIO read-path tests for multiple ciphers/modes with split/small-chunk reads and overstep checks; includes AEAD EOF/flush behavior test.
- **Important symbols/config:** `do_bio_cipher`, fixed `KEY`/`IV`, `test_bio_enc_eof_read_flush` (GCM + base64 chain).
- **Dependencies:** EVP cipher APIs via BIO_f_cipher, RNG for plaintext.
- **Integration role:** Guards BIO cipher filter correctness across buffering boundaries and finalization.
- **Risks:** Depends on exact BIO read/final behavior; AEAD test checks subtle post-EOF flush semantics.
- **Study notes:** Commented-out incorrect `BIO_flush` pattern is an instructive gotcha for future edits.

### `sources/security/openssl/test/bio_eof_test.c`
- **Purpose:** Defines expected EOF/error semantics across old-style `read`, new-style `read_ex`, and `BIO_CTRL_EOF`.
- **Important symbols/config:** custom methods via `BIO_meth_new`; three scenarios (`old_style_read_without_eof_ctrl`, `old_style_read_with_eof_ctrl`, `new_style_read_ex`); test flag `TEST_FLAG_EOF_BEHAVIOUR`.
- **Dependencies:** Custom BIO method API and control-path behavior.
- **Integration role:** Clarifies and locks EOF contract for custom BIO implementers.
- **Risks:** Behavior matrix is subtle; changes in core BIO adaptation logic can break expectations quickly.
- **Study notes:** Treat as specification-like test for callback implementers.

### `sources/security/openssl/test/bio_memleak_test.c`
- **Purpose:** Regression tests around memory BIO ownership/flags/reset behavior and a leak-sensitive MIME streaming error path.
- **Important symbols/config:** `BIO_set_mem_buf`, `BIO_FLAGS_MEM_RDONLY`, `BIO_FLAGS_NONCLEAR_RST`, callback-induced failure in `test_bio_i2d_ASN1_mime`.
- **Dependencies:** BIO memory APIs, `PKCS7`, `i2d_ASN1_bio_stream`.
- **Integration role:** Protects against resource leaks/double-free/ownership mistakes in common BIO memory patterns.
- **Risks:** Ownership transfer patterns are fragile; tests are behavior-specific and can regress with internal refactors.
- **Study notes:** Strong practical examples of safe `BUF_MEM` ownership transitions.

### `sources/security/openssl/test/bio_meth_test.c`
- **Purpose:** Tests `BIO_METHOD` index allocation/exhaustion and `BIO_find_type` traversal behavior in custom BIO chains.
- **Important symbols/config:** `BIO_get_new_index`, `BIO_TYPE_MASK` exhaustion loop, chain via `BIO_set_next`.
- **Dependencies:** BIO method APIs and type masks.
- **Integration role:** Ensures method ID space and type lookup logic remain consistent.
- **Risks:** Assumes deterministic starting index (`BIO_TYPE_START + 1`); could fail if framework initialization changes.
- **Study notes:** Useful for understanding legacy next-pointer chain semantics.

### `sources/security/openssl/test/bio_prefix_text.c`
- **Purpose:** Standalone CLI utility exercising stacked `BIO_f_prefix` filters with configurable per-filter indentation/prefix and stdin→stdout piping.
- **Important symbols/config:** options `-n`, `-i`, `-p`; chain indexing model (0 nearest sink/source).
- **Dependencies:** `opt` parser, BIO prefix filter, stdio BIOs.
- **Integration role:** Functional/demo test harness for prefix filter composition and formatting behavior.
- **Risks:** Runtime CLI tool (not simple unit test); user input/option parsing errors are primary failure mode.
- **Study notes:** Good manual repro tool for prefix filter bugs.

### `sources/security/openssl/test/bio_pw_callback_test.c`
- **Purpose:** Validates password callback edge behavior for PEM and PKCS8 key encrypt/decrypt flows.
- **Important symbols/config:** callback scenarios enum (`CB_TEST_*`), binary-password cases (`a0a_password`, `a0b_password`), CLI `-keyfile`.
- **Dependencies:** BIO/PEM/PKCS8 key APIs, callback plumbing.
- **Integration role:** Ensures callback contract handles negative/zero/embedded-NUL/oversized return values predictably.
- **Risks:** Relies on external encrypted key fixture and known original password; callback return-size handling is security-sensitive.
- **Study notes:** Strong coverage of tricky password material semantics (especially embedded NUL bytes).

### `sources/security/openssl/test/bio_readbuffer_test.c`
- **Purpose:** Ensures `BIO_f_readbuffer` + file BIO interaction is correct when mixing `BIO_gets` and `BIO_read_ex`, including seek/reset behavior.
- **Important symbols/config:** 3 subcases (`tstid` 0/1/2), CLI file argument.
- **Dependencies:** readbuffer filter, file BIO, `BIO_tell/seek`.
- **Integration role:** Protects buffered-read consistency and cursor correctness in layered BIO stacks.
- **Risks:** Depends on filesystem/stdio semantics and seekability of test input file.
- **Study notes:** Useful reference for mixed line-oriented and block-oriented BIO consumption patterns.

