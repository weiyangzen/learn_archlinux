# Research: sources/base-system/openssh-portable/regress/unittests/sshbuf/test_sshbuf_getput_crypto.c

Source group: `group-004305-e6d2208f7e2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/openssh-portable/regress/unittests/sshbuf/Makefile`
- **Purpose:** Builds the `test_sshbuf` unit-test binary and defines regress execution target.
- **Important symbols/configuration:**
  - `PROG=test_sshbuf`
  - `SRCS` includes local test files plus core ssh buffer implementation files copied from `usr.bin/ssh` (`sshbuf*.c`, `atomicio.c`, `misc.c`, `ssherr.c`, etc.).
  - `run-regress-${PROG}` runs with `TEST_ENV` and `UNITTEST_ARGS`.
- **Dependencies:** Test helper framework, sshbuf implementation units, and shared OpenSSH support code (`xmalloc`, logging, address/match helpers).
- **Integration role:** This is the assembly point that links test code directly with production buffer code to validate behavior close to real runtime.
- **Risks:** Large source aggregation can hide accidental coupling; test build may break when shared ssh sources change signatures or compile flags.
- **Study notes:** Track which `SRCS` are production vs test to understand coverage boundaries.

## `sources/base-system/openssh-portable/regress/unittests/sshbuf/test_sshbuf.c`
- **Purpose:** Core behavioral tests for `sshbuf` lifecycle, sizing, reserve/consume semantics, compaction, reset, and parent/child consume coordination.
- **Important symbols/configuration:**
  - `#define SSHBUF_INTERNAL 1` enables internal-state assertions (e.g., `sshbuf_alloc`, chunking behavior).
  - Exercises key APIs: `sshbuf_new/free`, `set_max_size`, `reserve`, `consume`, `consume_end`, `reset`, `fromb`, `consume_upto_child`.
  - Checks explicit error contracts (`SSH_ERR_MESSAGE_INCOMPLETE`, `SSH_ERR_NO_BUFFER_SPACE`, `SSH_ERR_INVALID_ARGUMENT`).
- **Dependencies:** `test_helper.h` assertion macros, `sshbuf.h`, `ssherr.h`.
- **Integration role:** Baseline correctness net for buffer memory/accounting invariants used by many higher-level packet/encoding paths.
- **Risks:** Internal-layout assertions can become brittle if allocator/chunking internals evolve without semantic regression.
- **Study notes:** Good reference for expected state transitions (`len`, `avail`, pointer movement) after each mutating API call.

## `sources/base-system/openssh-portable/regress/unittests/sshbuf/test_sshbuf_fixed.c`
- **Purpose:** Verifies fixed/read-only buffer wrappers and parent-child shared-buffer behavior.
- **Important symbols/configuration:**
  - `sshbuf_from()` should produce read-only views (`sshbuf_mutable_ptr == NULL`, write APIs return `SSH_ERR_BUFFER_READ_ONLY`).
  - `sshbuf_fromb()` refcount/parent linkage checks (`sshbuf_refcount`, `sshbuf_parent`).
  - `sshbuf_froms()` parses SSH string-framed sub-buffers and validates incomplete-frame error handling.
- **Dependencies:** same unit-test/assertion framework plus `sshbuf` APIs for borrowed/view buffers.
- **Integration role:** Protects zero-copy/view semantics relied on by parser paths that avoid unnecessary buffer duplication.
- **Risks:** Refcount-related expectations are sensitive to implementation policy changes; misuse could hide lifetime bugs if semantics shift.
- **Study notes:** Distinguishes “borrowed read-only view” vs “framed sub-buffer extraction” patterns clearly.

## `sources/base-system/openssh-portable/regress/unittests/sshbuf/test_sshbuf_fuzz.c`
- **Purpose:** Randomized stress test for allocation/deallocation/consume/max-size behavior invariants.
- **Important symbols/configuration:**
  - `NUM_FUZZ_TESTS (1 << 18)` with speed scaling via `test_is_fast()` / `test_is_slow()`.
  - Probabilistic operation mix: small/big reserves, small/big consumes (front/back), max-size resets, rare reinitialization, giant reserve attempts.
  - Enforces invariants on `len`, `avail`, pointer non-null, and max-size cap.
- **Dependencies:** `arc4random*`, `sshbuf` internals, test helper macros.
- **Integration role:** Catches edge cases not covered by deterministic tests, especially around capacity boundaries and failed-operation non-modification guarantees.
- **Risks:** Runtime-heavy; randomness can complicate reproducing rare failures without captured seed/state.
- **Study notes:** The invariant checks are more important than exact random path; useful model for future property tests.

## `sources/base-system/openssh-portable/regress/unittests/sshbuf/test_sshbuf_getput_basic.c`
- **Purpose:** Exhaustive deterministic coverage of primitive/get-put/peek-poke/string APIs and encoding helpers.
- **Important symbols/configuration:**
  - Validates endian macros `PEEK_U{16,32,64}` / `POKE_U{16,32,64}`.
  - Tests typed APIs (`get/put_u8/u16/u32/u64`), generic blob/string APIs, size-limit failures, giant-length rejection, and immutability-on-failure.
  - Covers cstring/null-terminated-string parsing semantics in detail.
  - Includes bignum2 byte encoding normalization tests (`sshbuf_put_bignum2_bytes`).
- **Dependencies:** `sshbuf.h`, `ssherr.h`, libc memory/string ops.
- **Integration role:** Defines protocol-encoding contract for most SSH binary message field operations.
- **Risks:** Very broad file; failures may require careful narrowing. Some tests assume exact return-code taxonomy across edge cases.
- **Study notes:** Treat as authoritative API behavior map, especially for truncation and format-error distinctions.

## `sources/base-system/openssh-portable/regress/unittests/sshbuf/test_sshbuf_getput_crypto.c`
- **Purpose:** Crypto-specific serialization/deserialization tests for bignum2 and EC public keys.
- **Important symbols/configuration:**
  - Entire file gated by `#ifdef WITH_OPENSSL`.
  - BIGNUM tests cover MSB-leading-zero behavior, truncation, oversized values, and negative-detection (`SSH_ERR_BIGNUM_IS_NEGATIVE`).
  - ECC tests additionally gated by `OPENSSL_HAS_ECC` and `OPENSSL_HAS_NISTP256`, checking wire encoding against known P-256 point bytes.
- **Dependencies:** OpenSSL (`bn.h`, `ec.h`, `objects.h`), compatibility shim, sshbuf crypto helpers.
- **Integration role:** Verifies SSH wire compatibility for key-material fields where format mistakes are security-critical.
- **Risks:** Build/coverage dependent on OpenSSL feature macros; ECC paths may be skipped in some environments.
- **Study notes:** Useful for understanding exact expected wire form of mpint and uncompressed EC points.

## `sources/base-system/openssh-portable/regress/unittests/sshbuf/test_sshbuf_getput_fuzz.c`
- **Purpose:** Mutation fuzzing for sequential parsing of a structured blob through multiple `sshbuf_get*` APIs.
- **Important symbols/configuration:**
  - `attempt_parse_blob()` parses u8/u16/u32/u64, SSH string, optional bignum2, and optional EC key from one buffer.
  - Fuzz operators: 1/2-bit flips, 1/2-byte flips, truncation at start/end; reduced set in fast mode.
  - `TEST_ONERROR(onerror, fuzz)` dumps current fuzz case for diagnostics.
- **Dependencies:** fuzz harness from `test_helper`, optional OpenSSL/ECC parsers.
- **Integration role:** Exercises parser robustness against malformed but structurally related inputs.
- **Risks:** Assertions require base blob path to remain valid; conditional crypto parsing means differing coverage by build config.
- **Study notes:** Complements `test_sshbuf_fuzz.c` by focusing on decode-path resilience rather than allocator dynamics.

## `sources/base-system/openssh-portable/regress/unittests/sshbuf/test_sshbuf_misc.c`
- **Purpose:** Tests utility helpers around dump/format/compare/find/base64/url-base64 and string duplication/equality behaviors.
- **Important symbols/configuration:**
  - Functions under test: `sshbuf_dump`, `sshbuf_dtob16`, `sshbuf_dtob64_string`, `sshbuf_b64tod`, `sshbuf_dup_string`, `sshbuf_cmp`, `sshbuf_find`, `sshbuf_equals`, `sshbuf_dtourlb64`.
  - Validates both success outputs and specific error classes (`SSH_ERR_INVALID_FORMAT`, `SSH_ERR_MESSAGE_INCOMPLETE`).
- **Dependencies:** stdio for `tmpfile`/`fread`, `strstr`, base64-related sshbuf helpers.
- **Integration role:** Guards convenience APIs often used in diagnostics, fingerprints, and parsing helpers outside core packet flow.
- **Risks:** Text-format tests (e.g., dump substrings) can be fragile if human-readable formatting intentionally changes.
- **Study notes:** Good quick catalog of “misc” API contracts that are easy to overlook in protocol-centric reviews.

## `sources/base-system/openssh-portable/regress/unittests/sshbuf/tests.c`
- **Purpose:** Test-suite entrypoint that dispatches all sshbuf unit test groups.
- **Important symbols/configuration:**
  - `tests()` calls: core, get/put basic, crypto (conditional), misc, fuzz alloc, fuzz get/put, fixed-buffer tests.
  - `benchmarks()` stub prints `"no benchmarks"`.
- **Dependencies:** Test helper runner convention plus exported test function symbols from sibling files.
- **Integration role:** Single orchestration hook consumed by regress harness for this unit-test binary.
- **Risks:** Minimal; primary risk is missing registration when new test files/functions are added.
- **Study notes:** First place to check when a test source exists but is not being executed.

