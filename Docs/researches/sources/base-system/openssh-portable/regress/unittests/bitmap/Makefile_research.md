# Research: sources/base-system/openssh-portable/regress/unittests/bitmap/Makefile

Source group: `group-004298-3309de611f0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/openssh-portable/regress/unittests/bitmap/Makefile`

- **Purpose**: Builds and runs the `bitmap` unit-test binary (`test_bitmap`) within OpenSSH’s regress framework.
- **Important symbols/configuration**:
  - `PROG=test_bitmap`: test executable name.
  - `SRCS=tests.c` plus many core OpenSSH utility sources (`bitmap.c`, `sshbuf*.c`, `xmalloc.c`, `log.c`, etc.) to make the unit test linkable outside full daemon/client builds.
  - `REGRESS_TARGETS=run-regress-${PROG}`: declares runnable regress target.
  - `run-regress-${PROG}` rule runs `env ${TEST_ENV} ./${PROG} ${UNITTEST_ARGS}`.
  - `.include <bsd.regress.mk>`: integrates OpenBSD regress conventions.
- **Dependencies**:
  - OpenBSD-style build system (`bsd.regress.mk`).
  - Source-level dependency on SSH utility modules listed in `SRCS`.
  - Runtime behavior depends on `TEST_ENV` and `UNITTEST_ARGS` environment/config passed by harness.
- **Integration role**:
  - Bridges unit test source into the repo-wide regress target structure; ensures bitmap tests run consistently with other OpenSSH unit tests.
- **Risks / caveats**:
  - Tight coupling to many shared utility files can make this unit target sensitive to unrelated refactors in common code.
  - Build portability is limited by OpenBSD make/regress include conventions.
- **Study notes**:
  - The source list indicates `bitmap` tests are not fully isolated; they validate bitmap behavior in near-production utility context.

### FILE: `sources/base-system/openssh-portable/regress/unittests/bitmap/tests.c`

- **Purpose**: Regression test for `bitmap.h` API, validating bit set/test/clear, size accounting, and serialization/deserialization correctness.
- **Important symbols/configuration**:
  - `DEFAULT_NTESTS 131`: baseline bit-range coverage.
  - `tests()`:
    - Entire body is gated by `#ifdef WITH_OPENSSL`.
    - Uses `test_is_fast()` / `test_is_slow()` to scale workload (`ntests /= 4` or `*= 2`).
    - Main triple loop over `i/j/k` in `[-1, ntests)` generates dense combinations of up to three set/clear operations.
    - Uses OpenSSL `BIGNUM` as oracle for correctness (`BN_set_bit`, `BN_is_bit_set`, `BN_num_bits`, `BN_num_bytes`, `BN_bn2bin`, etc.).
    - Verifies:
      - `bitmap_set_bit` / `bitmap_test_bit`
      - `bitmap_nbits` / `bitmap_nbytes`
      - `bitmap_to_string` output and buffer-boundary behavior (sentinel `0xfc` check)
      - `bitmap_from_string`
      - `bitmap_clear_bit`
  - `benchmarks()` prints `no benchmarks`.
- **Dependencies**:
  - Test harness macros from `../test_helper/test_helper.h` (`TEST_START`, `ASSERT_*`, `test_subtest_info`, `TEST_DONE`).
  - `bitmap.h` API under test.
  - OpenSSL BIGNUM APIs when `WITH_OPENSSL` is enabled.
- **Integration role**:
  - Serves as behavioral equivalence test against BIGNUM semantics; catches regression in bit math, wire-format conversion, and boundary handling.
- **Risks / caveats**:
  - If `WITH_OPENSSL` is not defined, `tests()` performs no checks (silent coverage drop).
  - Triple nested loop implies heavy runtime at full/slow settings; may impact CI duration.
  - Fixed `bbuf/bnbuf[1024]` assumes tested bitmap sizes remain within this test’s chosen range.
- **Study notes**:
  - `-1` index cases are used to represent “no bit set” paths rather than invalid API calls.
  - Sentinel-byte validation after `bitmap_to_string` is specifically checking for out-of-bounds write bugs.

