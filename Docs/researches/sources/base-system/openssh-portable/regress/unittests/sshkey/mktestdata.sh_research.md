# Research: sources/base-system/openssh-portable/regress/unittests/sshkey/mktestdata.sh

Source group: `group-004306-684e2ad6eb3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/openssh-portable/regress/unittests/sshkey/Makefile`
- **Purpose**: Builds and runs `test_sshkey` unit/regression binary for `sshkey` API coverage.
- **Important symbols/config**:
  - `PROG=test_sshkey`
  - `SRCS` mixes unittest files plus many production OpenSSH sources (sshbuf, sshkey, cipher/mac, authfile, SK, pkcs11, utf8, etc.).
  - `REGRESS_TARGETS=run-regress-${PROG}` with `-d ${.CURDIR}/testdata`.
- **Dependencies**: OpenBSD regress framework (`bsd.regress.mk`), local `testdata`, OpenSSL-backed digest/ed25519 source selection (`digest-openssl.c`, `ed25519-openssl.c`).
- **Integration role**: Links tests against near-real ssh core code paths, reducing mocking and increasing behavioral fidelity.
- **Risks**:
  - Tight coupling to source list; drift in upstream `usr.bin/ssh` files can break or silently reduce coverage.
  - Backend choice is compile-time; commented libc alternatives are untested here.
- **Study notes**: This Makefile is effectively a mini-integration build, not a narrow unit-only target.

## `sources/base-system/openssh-portable/regress/unittests/sshkey/common.c`
- **Purpose**: Shared helpers for loading test fixtures and extracting key parameters for assertions.
- **Important symbols/config**:
  - `load_file`, `load_text_file` (EOL trimming + NUL terminator).
  - OpenSSL-only helpers: `load_bignum`, `rsa_n/e/p/q`.
  - Heavy use of `ASSERT_*` macros for fail-fast setup.
- **Dependencies**: `test_helper` harness, `sshbuf`, `sshkey`, `authfile`, OpenSSL BN/RSA APIs.
- **Integration role**: Normalizes fixture ingestion so test cases stay focused on sshkey behavior, not I/O/parsing boilerplate.
- **Risks**:
  - Assumes fixture text formatting conventions (hex + trailing whitespace acceptable).
  - OpenSSL API surface (e.g., RSA getters) is compatibility-sensitive across lib variants.
- **Study notes**: `load_text_file()`’s NUL append is key: many call sites cast buffer to C string safely after this.

## `sources/base-system/openssh-portable/regress/unittests/sshkey/common.h`
- **Purpose**: Declares reusable helper interface for file/BIGNUM loading and RSA component access.
- **Important symbols/config**: Function prototypes for `load_file`, `load_text_file`, `load_bignum`, `rsa_n/e/p/q`.
- **Dependencies**: Implicit OpenSSL `BIGNUM` and `struct sshkey` types.
- **Integration role**: Shared contract used by `test_file.c` and `test_sshkey.c` to avoid duplicated helper logic.
- **Risks**:
  - No conditional guards around OpenSSL-specific prototypes; compile expectations depend on include order/build flags.
- **Study notes**: Minimal header; correctness mostly enforced by `common.c` and build-time feature macros.

## `sources/base-system/openssh-portable/regress/unittests/sshkey/mktestdata.sh`
- **Purpose**: Deterministically regenerates key/cert/passphrase/fingerprint fixtures consumed by tests.
- **Important symbols/config**:
  - `PW=mekmitasdigoat`.
  - Functions: `rsa_params`, `ecdsa_params` extract expected numeric params via `openssl ... -text` + awk/grep/tr.
  - Generates multiple key types: RSA/ECDSA/Ed25519 + `*-sk` with `sk-dummy.so`.
  - Produces old/new format keys, encrypted variants, certs, SHA1/SHA512 RSA cert signature variants, fingerprints (`.fp`, `.fp.bb`), `pw`.
- **Dependencies**: `ssh-keygen`, `openssl`, standard POSIX tools, `misc/sk-dummy` build artifact.
- **Integration role**: Source of truth for `testdata` expectations used in parse/load/cert/fingerprint tests.
- **Risks**:
  - Output parsing depends on OpenSSL text format stability.
  - Requires dummy security-key provider path resolution; missing artifact hard-fails.
  - Uses fixed validity windows and serials; intentional but static.
- **Study notes**: If fixture mismatches appear, regenerate with this script first before suspecting parser regressions.

## `sources/base-system/openssh-portable/regress/unittests/sshkey/test_file.c`
- **Purpose**: File-oriented regression tests for loading/parsing private/public/cert keys and fingerprint outputs.
- **Important symbols/config**:
  - Entry: `sshkey_file_tests()`.
  - Tests RSA/ECDSA/Ed25519 and `*-sk` (under `ENABLE_SK`) for:
    - parse private (plain + passphrase + new-format where applicable),
    - load public,
    - load cert,
    - fingerprint checks (`SHA256/base64`, `SHA1/bubblebabble`).
  - OpenSSL-specific deep checks compare parsed math params to fixture BIGNUMs.
- **Dependencies**: `common.*` helpers, `sshkey`/`authfile` APIs, OpenSSL/ECC feature macros, generated testdata.
- **Integration role**: Verifies on-disk compatibility across key encodings and certificate signature algorithm labeling.
- **Risks**:
  - Some checks are intentionally incomplete (`/* XXX check key contents */` for Ed25519/SK internals).
  - Feature-gated coverage can hide regressions when OpenSSL/ECC/SK disabled.
- **Study notes**: Strong fixture-based golden tests; excellent for catching serialization or fingerprint behavior drift.

## `sources/base-system/openssh-portable/regress/unittests/sshkey/test_fuzz.c`
- **Purpose**: Robustness tests that mutate key blobs and signatures to validate parser/verifier failure behavior.
- **Important symbols/config**:
  - Helpers: `public_fuzz`, `sig_fuzz`, `onerror`.
  - Mutators include bit/byte flips and truncation; base64 fuzzing for private key files.
  - `NUM_FAST_BASE64_TESTS=1024` plus `test_is_fast()/test_is_slow()` to scale runtime.
- **Dependencies**: fuzz framework in `test_helper`, `sshkey` parse/sign/verify paths, key fixtures.
- **Integration role**: Complements deterministic tests with malformed-input exploration, targeting memory-safety and validation strictness.
- **Risks**:
  - Coverage is mutation-based, not structure-aware; may miss grammar-specific edge cases.
  - Known TODO gaps (`/* XXX fuzz decoded new-format blobs too */`, XMSS).
- **Study notes**: Treat as negative-testing safety net; it asserts many malformed signatures fail, not that all malformed forms are explored.

## `sources/base-system/openssh-portable/regress/unittests/sshkey/test_sshkey.c`
- **Purpose**: Core API behavior tests and micro-benchmarks for key lifecycle, equality, signing, certification, and type handling.
- **Important symbols/config**:
  - Entries: `sshkey_tests()`, `sshkey_benchmarks()`.
  - Utility functions:
    - `put_opt` (cert option encoding),
    - `build_cert` (manual cert blob assembly + signing),
    - `signature_test(s)` over varied payload lengths via `banana()` pattern,
    - bench helpers for sign/verify/generate.
  - Exercises generation constraints, demotion via `sshkey_from_private`, key equality semantics, certification flow, nested cert rejection.
- **Dependencies**: `sshkey`, `sshbuf`, `authfile`, `ssh2` cert constants, OpenSSL conditionals, fixture keys for cross-key sign/verify.
- **Integration role**: Main semantic testbed for `sshkey` API contract and performance smoke benchmarking.
- **Risks**:
  - In `build_cert`, `put_opt(critopts, "permit-X11-forwarding", NULL)` appears to target critical options instead of `exts`; potential test-construction bug/oddity.
  - Benchmarks are environment-sensitive and best interpreted comparatively, not absolutely.
  - `kd` is declared and used in mismatch-equality tests without visible initialization in this file excerpt; correctness depends on unseen behavior or latent defect.
- **Study notes**: This file is the highest-value map of expected `sshkey` semantics across types and cert operations.

## `sources/base-system/openssh-portable/regress/unittests/sshkey/tests.c`
- **Purpose**: Test harness aggregator that defines suite and benchmark execution order.
- **Important symbols/config**:
  - `tests()` calls `sshkey_tests`, `sshkey_file_tests`, `sshkey_fuzz_tests`.
  - `benchmarks()` calls `sshkey_benchmarks()` after printing a newline.
- **Dependencies**: `test_helper` framework and the three test modules.
- **Integration role**: Single orchestration point used by the unittest runner.
- **Risks**:
  - Minimal logic; primary risk is omission/order changes impacting runtime profile or diagnostics.
- **Study notes**: Order runs deterministic API/file tests before fuzz, which is useful for early precise failures.

