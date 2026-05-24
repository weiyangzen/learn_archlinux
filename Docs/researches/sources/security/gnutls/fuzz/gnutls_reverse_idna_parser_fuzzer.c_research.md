# Research: sources/security/gnutls/fuzz/gnutls_reverse_idna_parser_fuzzer.c

Source group: `group-026542-f957d11d4a24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/Makefile.am`
- **Purpose:** Automake build/test orchestration for all fuzz targets, corpora packaging, OSS-Fuzz build mode, and coverage tasks.
- **Important symbols/config:** `FUZZERS`, `check_PROGRAMS`, `TESTS`, shared `COMMON_SOURCES`, `LDADD`; optional `ENABLE_SRP`; `dist-hook`; `oss-fuzz`; `coverage-prepare`/`coverage`.
- **Dependencies/integration:** Links fuzzers against local `libgnutls.la`/`libgnu.la` plus platform libs; integrates with `make check`, OSS-Fuzz static linking, and lcov/genhtml.
- **Risks/study notes:** `gnutls_x509_crl_parser_fuzzer_SOURCES` points to `gnutls_x509_crq_parser_fuzzer.c` (likely typo/miswire). `oss-fuzz` hardcodes crypto libs and static/dynamic linker behavior; portability-sensitive.

### `sources/security/gnutls/fuzz/README-adding-traces.md`
- **Purpose:** Procedure to generate TLS trace seeds and add them into handshake fuzzer corpora.
- **Important symbols/config:** `--enable-fuzzer-target`; `gnutls-http-serv`/`gnutls-cli` priority strings for TLS1.3/X.509/PSK/DHE-PSK; SHA1-based corpus filenames.
- **Dependencies/integration:** Feeds `.in/` directories consumed by `main.c` test mode and fuzz runs.
- **Risks/study notes:** Assumes specific ports/binaries and fixed PSK values; requires keeping fuzzer key-type enablement aligned with generated traces.

### `sources/security/gnutls/fuzz/README.md`
- **Purpose:** Operator guide for corpus lifecycle, local fuzzing (libFuzzer/AFL), coverage, and regression repro handling.
- **Important symbols/config:** `FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`, sanitizer-heavy `CFLAGS`, `run-clang.sh`, `run-afl.sh`, `get_ossfuzz_corpora`, `get_all_corpora`.
- **Dependencies/integration:** Connects local workflows to OSS-Fuzz corpora and repo `.in`/`.repro` updates.
- **Risks/study notes:** Build flags/tooling requirements are strict; outdated env assumptions can silently reduce fuzz quality.

### `sources/security/gnutls/fuzz/certs.h`
- **Purpose:** Embedded test certificates/keys (DER/PEM) for handshake/rawpk fuzzers.
- **Important symbols/config:** `kRSA*`, `kECDSA*`, `kEd25519*`, `kEd448*`; `rawpk_public_key1`, `rawpk_private_key1`; `IGNORE_CERTS` macro.
- **Dependencies/integration:** Consumed by server/client/rawpk/SRP/PSK handshake fuzzers for credential setup.
- **Risks/study notes:** Large static blobs increase compile size and maintenance burden; `IGNORE_CERTS` is a dead-code suppression workaround.

### `sources/security/gnutls/fuzz/fuzzer.h`
- **Purpose:** Shared fuzz harness header with libFuzzer entry declaration and global GnuTLS lifecycle hooks.
- **Important symbols/config:** `VERS_STR`; `LLVMFuzzerTestOneInput`; constructor/destructor calling `gnutls_global_init/deinit`.
- **Dependencies/integration:** Included by almost every fuzzer target; centralizes protocol-version policy.
- **Risks/study notes:** Global init/deinit in constructors can interact with alternative harnesses/tooling unexpectedly.

### `sources/security/gnutls/fuzz/get_all_corpora`
- **Purpose:** Batch wrapper to refresh corpora for all `*_fuzzer.c` targets.
- **Important symbols/config:** Build-mode guard via `grep FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`.
- **Dependencies/integration:** Calls `./get_ossfuzz_corpora` per target.
- **Risks/study notes:** Simple filename glob; will miss nonstandard target layouts.

### `sources/security/gnutls/fuzz/get_ossfuzz_corpora`
- **Purpose:** Sync one target’s corpus from OSS-Fuzz, then merge/minimize locally.
- **Important symbols/config:** Uses `gsutil` bucket path, `.new` staging dir, `BUILD_ONLY=1 ./run-clang.sh`, two-step `-merge=1`.
- **Dependencies/integration:** Requires cloud SDK auth and prebuilt fuzz config; updates `${fuzzer}.in`.
- **Risks/study notes:** Assumes `${fuzzer}.in/*` exists; network/cloud tooling failures are common failure points.

### `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.c`
- **Purpose:** Exercises PEM/base64 decode APIs with arbitrary input.
- **Important symbols/config:** `gnutls_pem_base64_decode2`, `gnutls_pem_base64_decode`, `gnutls_base64_decode2`.
- **Dependencies/integration:** Standalone parser fuzzer using shared `fuzzer.h`.
- **Risks/study notes:** Fixed `result[50]` only tests bounded-buffer path for one size class.

### `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.dict`
- **Purpose:** libFuzzer dictionary seeds for PEM-like framing tokens.
- **Important symbols/config:** `"-----BEGIN "`, `"-----END "`.
- **Dependencies/integration:** Auto-used by `run-clang.sh` when matching `.dict` exists.
- **Risks/study notes:** Very small dictionary; good for structure hints but limited semantic guidance.

### `sources/security/gnutls/fuzz/gnutls_base64_encoder_fuzzer.c`
- **Purpose:** Exercises PEM/base64 encode APIs on arbitrary binary inputs.
- **Important symbols/config:** `gnutls_pem_base64_encode2`, `gnutls_pem_base64_encode`, `gnutls_base64_encode2`.
- **Dependencies/integration:** Parser/transformer fuzz coverage complementing decoder target.
- **Risks/study notes:** Fixed 50-byte buffer similarly constrains one code path.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.c`
- **Purpose:** Fuzz TLS client-side handshake and record receive path over in-memory transport.
- **Important symbols/config:** `GNUTLS_CLIENT`, priority `"NORMAL:+SIGN-EDDSA-ED448:" VERS_STR`, `mem_push/pull`.
- **Dependencies/integration:** Depends on `mem.h`; no real I/O; runs handshake until fatal/complete.
- **Risks/study notes:** Heavy `assert` usage aborts on setup failures by design; coverage depends on corpus realism.

### `sources/security/gnutls/fuzz/gnutls_client_rawpk_fuzzer.c`
- **Purpose:** Client handshake fuzzer for raw public-key (RPK) credential mode.
- **Important symbols/config:** `GNUTLS_ENABLE_RAWPK`, `gnutls_certificate_set_rawpk_key_mem`, `CTYPE-CLI/SRV-RAWPK` priority.
- **Dependencies/integration:** Uses `certs.h` rawpk PEM blobs + `mem.h`.
- **Risks/study notes:** RPK feature gating and priority string correctness are critical to reaching intended paths.

### `sources/security/gnutls/fuzz/gnutls_dn_parser_fuzzer.c`
- **Purpose:** Fuzz X.509 DN import and string re-export.
- **Important symbols/config:** `gnutls_x509_dn_import`, `gnutls_x509_dn_get_str`.
- **Dependencies/integration:** Pure parser target in x509 subsystem.
- **Risks/study notes:** Skips deeper semantic validation; mainly parser robustness.

### `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.c`
- **Purpose:** Fuzz raw TLS/DTLS extension parser callback pipeline.
- **Important symbols/config:** `gnutls_ext_raw_parse`; flags `TLS_CLIENT_HELLO`, `DTLS_CLIENT_HELLO`; no-op `cb`.
- **Dependencies/integration:** Isolates extension framing/parser logic.
- **Risks/study notes:** Callback always returns success; won’t explore consumer-side error handling.

### `sources/security/gnutls/fuzz/gnutls_handshake_client_fuzzer.c`
- **Purpose:** Drives handshake message ingestion through `gnutls_handshake_write` flow (client side).
- **Important symbols/config:** custom `gnutls_rnd` override; `handshake_pull`; TLS1.3-only priority; retry cap `HANDSHAKE_MAX_RETRY_COUNT`.
- **Dependencies/integration:** Uses `handshake.h` fake transport path rather than record layer.
- **Risks/study notes:** Deterministic RNG may miss randomness-dependent behavior but improves reproducibility.

### `sources/security/gnutls/fuzz/gnutls_handshake_server_fuzzer.c`
- **Purpose:** Server analogue of handshake-message fuzzer with multi-algorithm cert set.
- **Important symbols/config:** loads RSA/ECDSA/Ed25519/Ed448 credentials; custom `gnutls_rnd`; TLS1.3-only.
- **Dependencies/integration:** `certs.h` + `handshake.h` for direct handshake pipeline fuzzing.
- **Risks/study notes:** Credential-loading asserts make setup strict; coverage focused on handshake state machine.

### `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.c`
- **Purpose:** Fuzz IDNA mapping function.
- **Important symbols/config:** `gnutls_idna_map`; assertion `out.size == strlen(out.data)`.
- **Dependencies/integration:** Charset/IDN processing path target.
- **Risks/study notes:** Assumes NUL-terminated output on success; useful invariant check.

### `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.c`
- **Purpose:** Fuzz OCSP request import and pretty-print.
- **Important symbols/config:** `gnutls_ocsp_req_import`, `gnutls_ocsp_req_print`.
- **Dependencies/integration:** OCSP parser + rendering path.
- **Risks/study notes:** Print step broadens coverage beyond raw parse.

### `sources/security/gnutls/fuzz/gnutls_ocsp_resp_parser_fuzzer.c`
- **Purpose:** Fuzz OCSP response import and pretty-print.
- **Important symbols/config:** `gnutls_ocsp_resp_import`, `gnutls_ocsp_resp_print`.
- **Dependencies/integration:** OCSP response handling path.
- **Risks/study notes:** Same parser+printer strategy as request target.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.c`
- **Purpose:** Fuzz PKCS#12 import, MAC verify, and simple parse extraction.
- **Important symbols/config:** `gnutls_pkcs12_verify_mac`, `gnutls_pkcs12_simple_parse("1234", ...)`.
- **Dependencies/integration:** x509/pkcs12 APIs; deinit loops for extracted chains/extras/CRL.
- **Risks/study notes:** Fixed password narrows encrypted variant coverage; cleanup complexity is a bug-prone area.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.c`
- **Purpose:** Fuzz PKCS#7 DER import and full print path.
- **Important symbols/config:** `gnutls_pkcs7_import`, `gnutls_pkcs7_print`.
- **Dependencies/integration:** PKCS#7 parser and formatter coverage.
- **Risks/study notes:** DER-only import; PEM paths not exercised here.

### `sources/security/gnutls/fuzz/gnutls_pkcs8_key_parser_fuzzer.c`
- **Purpose:** Fuzz PKCS#8 key import (password path) and DER re-export.
- **Important symbols/config:** `gnutls_x509_privkey_import_pkcs8(...,"password",...)`, `export2`.
- **Dependencies/integration:** Private-key decoding/encoding path.
- **Risks/study notes:** Single password may miss alternative encryption/KDF code paths.

### `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.c`
- **Purpose:** Minimal DER private-key parser fuzz target.
- **Important symbols/config:** `gnutls_x509_privkey_import`.
- **Dependencies/integration:** Fast parser-only coverage with minimal post-processing.
- **Risks/study notes:** No export/inspect stage, so narrower downstream coverage.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.c`
- **Purpose:** Client-side PSK/ECDHE-PSK/DHE-PSK handshake fuzzing.
- **Important symbols/config:** `psk_key16`, username `"test"`, priority enables `+ECDHE-PSK:+DHE-PSK:+PSK`.
- **Dependencies/integration:** `psk.h` + `mem.h`; handshake then record receive loop.
- **Risks/study notes:** Static credentials simplify reproducibility but reduce auth-variant diversity.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.c`
- **Purpose:** Server-side PSK handshake fuzzing with optional cert auth suites.
- **Important symbols/config:** `psk_cb` allocator/copy logic; priority adds `+RSA-PSK`.
- **Dependencies/integration:** `certs.h`, `psk.h`, `mem.h`; dual credentials (`CRD_CERTIFICATE` + `CRD_PSK`).
- **Risks/study notes:** Callback allocations rely on GnuTLS ownership conventions; memory-lifetime assumptions are important.

### `sources/security/gnutls/fuzz/gnutls_reverse_idna_parser_fuzzer.c`
- **Purpose:** Fuzz reverse IDNA mapping.
- **Important symbols/config:** `gnutls_idna_reverse_map`; output NUL-length assertion.
- **Dependencies/integration:** Complements forward IDNA target.
- **Risks/study notes:** Similar invariant assumptions as forward map.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.c`
- **Purpose:** General server-side TLS handshake/record fuzzing using multiple cert key types.
- **Important symbols/config:** RSA/ECDSA/Ed25519/Ed448 credential loading; priority `"NORMAL:+SIGN-EDDSA-ED448:" VERS_STR`.
- **Dependencies/integration:** `certs.h` and `mem.h`.
- **Risks/study notes:** Broad cert algorithm coverage; corpus quality determines negotiated-path reachability.

### `sources/security/gnutls/fuzz/gnutls_server_rawpk_fuzzer.c`
- **Purpose:** Server-side raw public-key handshake fuzzing.
- **Important symbols/config:** `GNUTLS_ENABLE_RAWPK`, `set_rawpk_key_mem`, `CTYPE-*RAWPK` priority.
- **Dependencies/integration:** Uses rawpk PEM datum from `certs.h` and in-memory transport.
- **Risks/study notes:** Same RPK path sensitivity as client rawpk target.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.c`
- **Purpose:** Fuzz trust/CRL file loading APIs by intercepting `fopen` for virtual in-memory file content.
- **Important symbols/config:** global `g_data/g_size`; `fopen` interposition via `dlsym(RTLD_NEXT)` + `fmemopen`; calls trust/CRL set functions.
- **Dependencies/integration:** Requires `HAVE_FMEMOPEN` and non-Windows path; linked with `-ldl` per Makefile.
- **Risks/study notes:** Symbol interposition can be fragile across libc/linker environments.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.c`
- **Purpose:** Client SRP handshake fuzzing.
- **Important symbols/config:** `USERNAME/PASSWORD` from `srp.h`; priority `+SRP:+SRP-RSA:+SRP-DSS`; `gnutls_srp_set_prime_bits(1024)`.
- **Dependencies/integration:** `srp.h` + `mem.h`.
- **Risks/study notes:** SRP configuration is legacy-sensitive; target exists only when SRP enabled in build.

### `sources/security/gnutls/fuzz/gnutls_srp_server_fuzzer.c`
- **Purpose:** Server SRP handshake fuzzing with runtime-generated verifier and cert fallback.
- **Important symbols/config:** `srp_cb` builds salt/generator/prime and calls `gnutls_srp_verifier`.
- **Dependencies/integration:** `srp.h`, `certs.h`, `mem.h`; sets both cert and SRP credentials.
- **Risks/study notes:** Multiple allocations and early-return paths in callback are a key review hotspot.

### `sources/security/gnutls/fuzz/gnutls_x509_crl_parser_fuzzer.c`
- **Purpose:** Fuzz X.509 CRL DER import and print.
- **Important symbols/config:** `gnutls_x509_crl_import`, `gnutls_x509_crl_print`.
- **Dependencies/integration:** x509 CRL parser path.
- **Risks/study notes:** Pairs with CRQ/CRT parser targets for x509 object family coverage.

### `sources/security/gnutls/fuzz/gnutls_x509_crq_parser_fuzzer.c`
- **Purpose:** Fuzz X.509 certificate request DER import and print.
- **Important symbols/config:** `gnutls_x509_crq_import`, `gnutls_x509_crq_print`.
- **Dependencies/integration:** x509 CSR parsing path.
- **Risks/study notes:** Important to compare with Makefile wiring (CRL/CRQ source mapping issue).

### `sources/security/gnutls/fuzz/gnutls_x509_parser_fuzzer.c`
- **Purpose:** Fuzz X.509 certificate import/print plus relaxed-sanity import path.
- **Important symbols/config:** `gnutls_x509_crt_set_flags(...IGNORE_SANITY)` second-pass import.
- **Dependencies/integration:** Central cert parser coverage, including permissive parsing mode.
- **Risks/study notes:** Two-path strategy improves malformed-input reach.

### `sources/security/gnutls/fuzz/gnutls_x509_verify_fuzzer.c`
- **Purpose:** Fuzz chain verification logic against fixed CA and fuzzed leaf cert.
- **Important symbols/config:** embedded `_ca_der`; fixed time via `gnutls_global_set_time_function(mytime)`; verify flags include `ALLOW_BROKEN`, `DISABLE_TRUSTED_TIME_CHECKS`.
- **Dependencies/integration:** x509 verify engine, not just parser.
- **Risks/study notes:** Assertion expects failed verify or nonzero status; verifies robustness of “bad but accepted parse” cases.

### `sources/security/gnutls/fuzz/handshake.h`
- **Purpose:** Helpers for handshake-message fuzzers using synthetic handshake frame format.
- **Important symbols/config:** `HANDSHAKE_MAX_RETRY_COUNT`; `handshake_pull` format: 4-byte level + 4-byte size + payload; `error_push/pull`.
- **Dependencies/integration:** Used by handshake client/server fuzzers with `gnutls_handshake_write`.
- **Risks/study notes:** Input framing parser is itself a mini protocol; malformed framing quickly exits, affecting depth.

### `sources/security/gnutls/fuzz/main.c`
- **Purpose:** Dual harness main: corpus/repro regression runner (`TEST_RUN`) and AFL stdin loop mode.
- **Important symbols/config:** target name inferred from `argv[0]`; scans `${target}.in` and `${target}.repro`; AFL loop fallback.
- **Dependencies/integration:** Shared by all fuzz binaries via `COMMON_SOURCES`.
- **Risks/study notes:** `read()` single-shot assumes full read of file size; acceptable for local files but brittle in theory.

### `sources/security/gnutls/fuzz/mem.h`
- **Purpose:** In-memory transport shim for record-layer fuzzers.
- **Important symbols/config:** `mem_st`, `mem_pull`, `mem_push`, `mem_pull_timeout`, `MIN`.
- **Dependencies/integration:** Core transport backend for client/server/PSK/SRP/rawpk fuzzers.
- **Risks/study notes:** Push always succeeds and pull timeout is binary; simplifies behavior vs real sockets.

### `sources/security/gnutls/fuzz/psk.h`
- **Purpose:** Shared static 16-byte PSK material.
- **Important symbols/config:** `psk_key16`.
- **Dependencies/integration:** Used in PSK client/server fuzzers and trace generation docs.
- **Risks/study notes:** Fixed secret is intentional test fixture; no credential variability.

### `sources/security/gnutls/fuzz/run-afl.sh`
- **Purpose:** Build one target with AFL compiler and launch a 16-instance AFL fuzzing swarm.
- **Important symbols/config:** checks `config.log` for `afl-gcc`; builds `${TEST}` from `main.c + ${TEST}.c`; launches `-M` + many `-S` workers.
- **Dependencies/integration:** Uses `${TEST}.in` corpus and local `.libs` runtime.
- **Risks/study notes:** Hardcoded worker count/process strategy; little resource/adaptive control.

### `sources/security/gnutls/fuzz/run-clang.sh`
- **Purpose:** Build/run libFuzzer target with static `libgnutls.a`, optional dictionary, and corpus merge on Ctrl-C.
- **Important symbols/config:** build-mode guard; `BUILD_ONLY`; `-jobs/-workers`; `trap` merges `${fuzzer}.new` into `.in`.
- **Dependencies/integration:** Used directly and by corpus sync scripts.
- **Risks/study notes:** Toolchain/library assumptions are strict (static linking, `-lFuzzer`, dependency list).

### `sources/security/gnutls/fuzz/srp.h`
- **Purpose:** Shared SRP fixture constants.
- **Important symbols/config:** `USERNAME`, `PASSWORD`, fixed `SALT` and `SALT_SIZE`.
- **Dependencies/integration:** Used by SRP client/server fuzzers and verifier callback.
- **Risks/study notes:** Static fixtures prioritize determinism over parameter-space breadth.

### `sources/security/gnutls/fuzz/view-coverage.sh`
- **Purpose:** Per-target coverage runner/generator for fuzz test suites.
- **Important symbols/config:** `make check TESTS="$*" ... --coverage`; `lcov --remove '/usr/include*' '*/gl/*'`; `genhtml`.
- **Dependencies/integration:** Relies on prior coverage-prepared build and existing fuzz corpora.
- **Risks/study notes:** Coverage fidelity depends on corpus quality and selected targets; script opens local HTML directly.

