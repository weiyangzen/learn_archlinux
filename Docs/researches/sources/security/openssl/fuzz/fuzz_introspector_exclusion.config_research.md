# Research: sources/security/openssl/fuzz/fuzz_introspector_exclusion.config

Source group: `group-027016-c2c2f7b7c936`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/fuzz/README.md`
- **Purpose:** Operator guide for building/running OpenSSL fuzzers with LibFuzzer or AFL, including repro and corpus workflows.
- **Important config:** `enable-fuzz-libfuzzer` / `enable-fuzz-afl`, sanitizer flags (`enable-asan`, `enable-ubsan`), `-DFUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`, and compatibility toggles (`enable-weak-ssl-ciphers`, `enable-rc5`, `enable-md2`).
- **Dependencies:** `clang`/`afl-clang-fast`, explicit libFuzzer archive path, GCC `libstdc++-dev` matching clang-selected GCC, build tools.
- **Integration role:** Defines the expected harness lifecycle (`fuzz/helper.py`, corpora locations, crash artifacts, `*-test` repro binaries).
- **Risks/study notes:** Reproducibility depends on deterministic randomness/time hooks; corpus coverage shifts when TLS defaults change; unsafe fuzzing flags must not leak into production builds.

## `sources/security/openssl/fuzz/acert.c`
- **Purpose:** Fuzzer harness for `X509_ACERT` ASN.1 decode/print/re-encode paths.
- **Important symbols:** `FuzzerInitialize`, `FuzzerTestOneInput`, `d2i_X509_ACERT`, `X509_ACERT_print`, `i2d_X509_ACERT`.
- **Dependencies:** `libcrypto` ACERT/X509/BIO/ERR APIs plus common `fuzzer.h` interface.
- **Integration role:** Small single-object parser fuzzer; complements broad ASN.1 fuzzing with dedicated ACERT exercise.
- **Risks/study notes:** Minimal null checks on `BIO_new`; intentionally clears error queue each iteration to avoid stale errors impacting fuzz engine behavior.

## `sources/security/openssl/fuzz/asn1.c`
- **Purpose:** High-coverage ASN.1 structure fuzzing across many OpenSSL item types and legacy/new key/cert objects.
- **Important symbols/config:** `item_type[]` registry, `DO_TEST*` macros, global `ASN1_PCTX *pctx`, `FuzzerSetRand/FuzzerClearRand`, conditional blocks via `OPENSSL_NO_*`.
- **Dependencies:** Broad `libcrypto` + `libssl` parsing/printing APIs, deprecated APIs enabled with `OPENSSL_SUPPRESS_DEPRECATED`.
- **Integration role:** Core “wide net” fuzzer for ASN.1 decoders/encoders/printers; likely major coverage contributor.
- **Risks/study notes:** Huge surface can mask per-type triage; output size guard (`b - buf < 10000`) avoids timeout noise; compile-time feature flags materially change reachable code.

## `sources/security/openssl/fuzz/asn1parse.c`
- **Purpose:** Fuzzes `ASN1_parse_dump` text-dump parser logic (the engine behind `openssl asn1parse` behavior).
- **Important symbols:** global `bio_out`, `ASN1_parse_dump`.
- **Dependencies:** `libcrypto` ASN.1/X509 error stack APIs.
- **Integration role:** Focused on parser formatting/walk logic rather than specific object decoders.
- **Risks/study notes:** Output is discarded to null BIO; crashes here are likely in recursive parse/render paths.

## `sources/security/openssl/fuzz/bignum.c`
- **Purpose:** Differential property test for modular exponentiation implementations.
- **Important symbols:** `BN_mod_exp` vs `BN_mod_exp_simple`, input partitioning/sign-bit logic, `OPENSSL_assert(success)`.
- **Dependencies:** `BN_*` arithmetic APIs and `BN_CTX`.
- **Integration role:** Semantic correctness fuzzer, not just crash finder; asserts algorithmic equivalence.
- **Risks/study notes:** Assertion-driven failures are expected bug signals; prints operands/results on mismatch for repro minimization.

## `sources/security/openssl/fuzz/bndiv.c`
- **Purpose:** Validates division invariants `a = b*d + r` and sign/remainder constraints.
- **Important symbols/config:** `MAX_LEN` cap (256k), persistent globals (`BN_CTX`, `BIGNUM`s), `BN_div`, `BN_mul`, `BN_add`.
- **Dependencies:** `libcrypto` bignum core.
- **Integration role:** Stateful per-process setup for performance; targets arithmetic correctness and edge-sign handling.
- **Risks/study notes:** Shared globals assume single-threaded harness execution; invariant assertions make logic regressions immediately fatal.

## `sources/security/openssl/fuzz/build.info`
- **Purpose:** Build graph for all fuzz binaries and corresponding `*-test` corpus runners.
- **Important config:** Conditional program inclusion by feature flags (`ml-kem`, `cmp`, `quic`, `dtls`, etc.); external fuzzer include/lib plumbing via `withargs`.
- **Dependencies:** Links various targets to `../libcrypto`, `../libssl`, sometimes static `.a` for non-exported internals.
- **Integration role:** Central orchestrator connecting harness sources to build system and optional engines.
- **Risks/study notes:** Feature toggles alter target set significantly; static vs shared linkage affects reachable symbols and behavior.

## `sources/security/openssl/fuzz/client.c`
- **Purpose:** Fuzzes TLS client handshake/application-read path with memory BIO transport.
- **Important symbols/config:** fixed `time()` override (`FUZZTIME`), `FuzzerSetRand`, weak cipher policy `"ALL:eNULL:@SECLEVEL=0"`.
- **Dependencies:** `libssl` handshake stack + deterministic RAND provider.
- **Integration role:** Protocol-state machine fuzzer for client-side TLS parsing/negotiation.
- **Risks/study notes:** Only initial flow is exercised; non-Windows time interposition is best-effort and may reduce reproducibility portability.

## `sources/security/openssl/fuzz/cmp.c`
- **Purpose:** Fuzzes CMP message parsing and client/server processing workflows.
- **Important symbols:** `d2i_OSSL_CMP_MSG_bio`, `cmp_client_process_response`, server callbacks (`process_*` stubs), `transfer_cb`.
- **Dependencies:** Public CMP APIs plus internal header `../crypto/cmp/cmp_local.h`.
- **Integration role:** Deep protocol logic fuzzer beyond parse/serialize, including session execution paths.
- **Risks/study notes:** Uses internal structs/fields (`ctx->...`, `msg->body`), so API/internal changes can break harness; callback stubs intentionally raise errors to drive error paths.

## `sources/security/openssl/fuzz/cms.c`
- **Purpose:** Basic CMS DER parse and re-encode fuzzing.
- **Important symbols:** `d2i_CMS_bio`, `i2d_CMS_bio`.
- **Dependencies:** `libcrypto` CMS/BIO.
- **Integration role:** Narrow harness for CMS object decoder/encoder stability.
- **Risks/study notes:** No semantic validation, mostly structural robustness coverage.

## `sources/security/openssl/fuzz/conf.c`
- **Purpose:** Fuzzes OpenSSL config file parser via BIO input.
- **Important symbols:** `NCONF_new`, `NCONF_load_bio`, `eline`.
- **Dependencies:** `libcrypto` CONF subsystem.
- **Integration role:** Exercises textual config parsing and error handling.
- **Risks/study notes:** Ignores parse success/failure by design; catches crashes/memory issues rather than correctness of loaded config semantics.

## `sources/security/openssl/fuzz/crl.c`
- **Purpose:** Fuzzes X509 CRL decode/print/re-encode pipeline.
- **Important symbols:** `d2i_X509_CRL`, `X509_CRL_print`, `i2d_X509_CRL`.
- **Dependencies:** X509 CRL APIs and BIO.
- **Integration role:** Targeted certificate-revocation artifact parser coverage.
- **Risks/study notes:** Similar pattern to other object harnesses; print path can reveal formatting/pathological recursion bugs.

## `sources/security/openssl/fuzz/ct.c`
- **Purpose:** Fuzzes Certificate Transparency SCT list parsing and serialization.
- **Important symbols:** `d2i_SCT_LIST`, `SCT_LIST_print`, `i2d_SCT_LIST`.
- **Dependencies:** `libcrypto` CT module.
- **Integration role:** Focused parser for SCT stack handling and list internals.
- **Risks/study notes:** Uses pointer-to-pointer decode style; malformed-length handling is key risk area.

## `sources/security/openssl/fuzz/decoder.c`
- **Purpose:** Fuzzes generic OpenSSL decoder pipeline for key material into `EVP_PKEY`.
- **Important symbols/config:** `OSSL_DECODER_CTX_new_for_pkey`, `OSSL_DECODER_from_data`, `EVP_PKEY_*_check`, bit-size guards (2048/4096).
- **Dependencies:** Provider/decoder framework, EVP key validation routines, deterministic RAND.
- **Integration role:** Stresses provider-backed decode and key-check APIs across key types.
- **Risks/study notes:** Potential bug: `ctx` used before null-check in `EVP_PKEY_param_check/public_check`; expensive checks bounded by key size to avoid timeouts.

## `sources/security/openssl/fuzz/driver.c`
- **Purpose:** Adapter layer for LibFuzzer (`LLVMFuzzer*`) and AFL (`main` loop) to common harness API.
- **Important symbols/config:** `OPENSSL_NO_FUZZ_LIBFUZZER`, `OPENSSL_NO_FUZZ_AFL`, `__AFL_LOOP`, `BUF_SIZE`.
- **Dependencies:** compile-time fuzzer mode selection; calls `FuzzerInitialize/Test/Cleanup`.
- **Integration role:** Shared runtime entrypoint so each harness source only implements target logic.
- **Risks/study notes:** AFL path mallocs per iteration (simple but slower); assumes single-input stdin model.

## `sources/security/openssl/fuzz/dtlsclient.c`
- **Purpose:** DTLS counterpart of `client.c`, fuzzing client handshake with datagram protocol method.
- **Important symbols/config:** `DTLS_client_method`, fixed `time()`, deterministic RAND, permissive cipher list.
- **Dependencies:** `libssl` DTLS stack.
- **Integration role:** Protocol-state fuzzing for DTLS client parser and handshake transitions.
- **Risks/study notes:** Same reproducibility caveats as TLS client; path limited to initial handshake/application reads.

## `sources/security/openssl/fuzz/dtlsserver.c`
- **Purpose:** Fuzzes DTLS server handshake using embedded RSA/ECDSA/DSA key/cert material.
- **Important symbols/config:** large static PEM blobs, `SSL_CTX_use_PrivateKey/use_certificate`, `DTLS_server_method`, weak cipher config, fixed time/RAND hooks.
- **Dependencies:** `libssl` handshake/server state, PEM/X509 key loaders, deprecated key APIs under feature guards.
- **Integration role:** High-value server-side state-machine and cert/key handling target.
- **Risks/study notes:** Heavy setup cost per input; compile-time gates (`OPENSSL_NO_DEPRECATED_3_0`, `OPENSSL_NO_DSA`, etc.) drastically change active code; includes stderr error printing that may affect fuzz throughput.

## `sources/security/openssl/fuzz/fuzz_introspector_exclusion.config`
- **Purpose:** Declares functions/files excluded from fuzz introspector analysis.
- **Important config:** `FUNCS_TO_AVOID` and `FILES_TO_AVOID` lists (core init/mem/err/packet areas).
- **Dependencies:** Consumed by external fuzz coverage/introspection tooling.
- **Integration role:** Reduces noisy/unhelpful coverage attribution in reports.
- **Risks/study notes:** Over-exclusion can hide relevant paths; should be reviewed when coverage goals change.

## `sources/security/openssl/fuzz/fuzz_rand.c`
- **Purpose:** Registers a built-in deterministic RAND provider (`fuzz-rand`) for reproducible fuzz runs.
- **Important symbols:** provider dispatch table, `fuzz_rand_generate` incremental byte stream, `FuzzerSetRand/FuzzerClearRand`.
- **Dependencies:** OpenSSL provider core, RAND framework (`RAND_set_DRBG_type`, `OSSL_PROVIDER_try_load`).
- **Integration role:** Shared infra used by many protocol fuzzers to stabilize randomness-dependent coverage.
- **Risks/study notes:** Deterministic output can reduce exploration of true random-dependent branches; initialization failure hard-exits process (`exit(1)`).

## `sources/security/openssl/fuzz/fuzzer.h`
- **Purpose:** Common harness contract for all fuzz targets.
- **Important symbols:** `FuzzerInitialize`, `FuzzerTestOneInput`, `FuzzerCleanup`, `FuzzerSetRand`, `FuzzerClearRand`.
- **Dependencies:** basic types via `e_os2.h` and `stddef.h`.
- **Integration role:** Uniform interface consumed by `driver.c` and test-corpus harnesses.
- **Risks/study notes:** Minimal and stable; any signature change is repo-wide breakage.

## `sources/security/openssl/fuzz/hashtable.c`
- **Purpose:** Property-based fuzzer for internal hashtable operations with prediction model.
- **Important symbols/config:** `HT_*` key/type macros, operation opcodes (`INSERT/DELETE/LOOKUP/FLUSH/FOREACH/FILTER`), `prediction_table`, lock/unlock APIs.
- **Dependencies:** internal headers `internal/hashtable.h`, `internal/common.h`; not just public OpenSSL API.
- **Integration role:** Validates concurrency-safe hashtable semantics and typed wrapper macros.
- **Risks/study notes:** Heavy assertions and statefulness; `FLUSH` is intentionally rare; relies on free callback side effects to track allocation flags.

## `sources/security/openssl/fuzz/helper.py`
- **Purpose:** Convenience launcher creating corpus/crash directories and composing libFuzzer command line.
- **Important symbols/config:** `FUZZER`, `CORPORA_DIR`, `-artifact_prefix`, optional `*-seed` inclusion.
- **Dependencies:** Python stdlib (`os`, `subprocess`, `sys`) and compiled fuzzer binary in same dir.
- **Integration role:** Standardizes corpus layout and crash artifact capture for local fuzz runs.
- **Risks/study notes:** Minimal validation of CLI args; assumes first arg exists and binary path is valid.

## `sources/security/openssl/fuzz/mkfuzzoids.pl`
- **Purpose:** Generates `fuzz/oids.txt` from `obj_dat.h` constants.
- **Important symbols:** regex extracting `OBJ_*` rows, hex transform `0x..` -> `\x..`, copyright-year sync.
- **Dependencies:** Perl, `OpenSSL::copyright` helper under `util/perl`.
- **Integration role:** Keeps OID corpus dictionary synchronized with OpenSSL object database.
- **Risks/study notes:** Strict regex can miss format changes in source header; output is deterministic generated artifact.

## `sources/security/openssl/fuzz/ml-dsa.c`
- **Purpose:** Operation-table fuzzer for ML-DSA keygen/raw import/sign/verify/export/compare paths.
- **Important symbols/config:** `ops[]` dispatch table, `select_keytype_and_size`, raw vs real key generation, one-shot sign APIs, context-string params.
- **Dependencies:** EVP/provider APIs, internal `crypto/ml_dsa.h` length constants, RAND.
- **Integration role:** Exercises post-quantum signature provider plumbing and key serialization flows.
- **Risks/study notes:** `consume_size_t` appears buggy (`*val = *buf` with `sizeof(size_t)` advance), reducing entropy/usefulness; many failures are expected and only logged.

## `sources/security/openssl/fuzz/ml-kem.c`
- **Purpose:** Operation-table fuzzer for ML-KEM raw/real keygen, encaps/decaps, derive-based exchange, import/export, compare.
- **Important symbols/config:** `ops[]`, `select_keytype_and_size`, `mlkem_encap_decap`, `do_derive`, ML-KEM size constants.
- **Dependencies:** EVP KEM APIs, `openssl/ml_kem.h`, provider-backed key operations, RAND.
- **Integration role:** Main PQC KEM harness covering both direct KEM APIs and generic EVP derive flows.
- **Risks/study notes:** Derive-path shared-secret equality is TODO; invalid-alg/size branches intentionally hit error handling; verbose stderr prints may slow fuzzing.

## `sources/security/openssl/fuzz/oids.txt`
- **Purpose:** Generated OID dictionary (`OBJ_name="\x.."`) for fuzz inputs/seeds.
- **Important symbols/config:** Massive mapping across legacy, PKIX, CMS, CT, GOST, SM, PQC OIDs.
- **Dependencies:** Generated by `mkfuzzoids.pl` from OpenSSL object metadata.
- **Integration role:** Provides realistic ASN.1/OID tokens for corpus construction and parser exploration.
- **Risks/study notes:** Generated file should not be hand-edited; stale generation can miss new OIDs and reduce parser coverage.

## `sources/security/openssl/fuzz/pem.c`
- **Purpose:** Fuzzes low-level PEM block reader with variable flags from first input byte.
- **Important symbols/config:** `PEM_read_bio_ex(..., buf[0])`, secure-vs-regular free path based on `PEM_FLAG_SECURE`.
- **Dependencies:** PEM/BIO APIs and memory alloc/free discipline in `libcrypto`.
- **Integration role:** Targets parser + allocation mode correctness, including secure heap behavior.
- **Risks/study notes:** Writes parsed buffers back into BIO to touch memory; mismatch between allocation mode and free mode would surface quickly.

## `sources/security/openssl/fuzz/pkcs12.c`
- **Purpose:** Fuzzes PKCS#12 decode, MAC verification, and parse with null/empty passwords.
- **Important symbols:** `d2i_PKCS12_bio`, `PKCS12_verify_mac`, `PKCS12_parse`, cleanup of `EVP_PKEY/X509/STACK_OF(X509)`.
- **Dependencies:** PKCS12 + X509/EVP APIs in `libcrypto`.
- **Integration role:** Exercises both integrity-check and extraction paths under varied password semantics.
- **Risks/study notes:** Calls parse twice with different passwords, good for branching; no success assertions, so mostly crash/resource-safety focused.

