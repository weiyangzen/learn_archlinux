# Research: sources/desktop/qtbase/tests/auto/network/access/qnetworkcookiejar/testdata/publicsuffix/public_suffix_list.dafsa

Source group: `group-016342-eff7f77faf5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/network/access/qnetworkcookiejar/testdata/publicsuffix/public_suffix_list.dafsa`

- **Purpose**: Binary Public Suffix List fixture (DAFSA-encoded) used by `tst_qnetworkcookiejar` to exercise effective-TLD and cookie-domain security behavior in test runs.
- **Important symbols/configuration**:
  - File header is `.DAFSA@PSL_0   \n` (verified via hex dump), matching Qt’s expected DAFSA header/version loader logic in `src/network/kernel/qtldurl.cpp`.
  - Test is feature-gated by `QT_CONFIG(topleveldomain)` and `QT_CONFIG(publicsuffix_system)` in `tst_qnetworkcookiejar.cpp` (`initTestCase()`).
  - Test setup injects `XDG_DATA_DIRS` to point at testdata so system-PSL lookup resolves this fixture path (`testdata/publicsuffix/public_suffix_list.dafsa`).
- **Dependencies**:
  - Consumed indirectly through Qt network private TLD logic (`qIsEffectiveTLD`, `qtldurl` path).
  - Included as test data in `tests/auto/network/access/qnetworkcookiejar/CMakeLists.txt`.
  - Format/tooling comes from bundled libpsl tooling (`src/3rdparty/libpsl/src/psl-make-dafsa`).
- **Integration role**:
  - Supports `effectiveTLDs` and related cookie acceptance/rejection assertions (`.co.uk`, wildcard/exception PSL cases, IDN cases) by backing runtime PSL lookup during tests.
  - Validates that cookie jar rejects setting cookies on effective TLDs while allowing proper registrable domains.
- **Risks**:
  - **Staleness risk**: outdated PSL fixture can cause false failures/pass rates when PSL rules evolve.
  - **Format risk**: any corruption/header mismatch breaks loader path and invalidates TLD-dependent tests.
  - **Coverage skew**: when `publicsuffix_system` is disabled, this fixture path is not exercised.
- **Study notes**:
  - Treat as opaque binary artifact; do not manually edit.
  - Regeneration procedure is documented in `src/3rdparty/libpsl/README.txt` (binary output command targets this exact file).
  - Useful verification checks: `file` reports “Public Suffix List data (optimized) (Version 0)” and header bytes match Qt loader expectations.

