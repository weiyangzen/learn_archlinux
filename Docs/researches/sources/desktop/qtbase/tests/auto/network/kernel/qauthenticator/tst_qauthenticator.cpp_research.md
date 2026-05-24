# Research: sources/desktop/qtbase/tests/auto/network/kernel/qauthenticator/tst_qauthenticator.cpp

Source group: `group-016354-152b59af16c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/network/kernel/qauthenticator/CMakeLists.txt`

- **Purpose**: Declares and gates the `tst_qauthenticator` auto test target for Qt Network authentication behavior.
- **Important symbols/configuration**:
  - `QT_BUILD_STANDALONE_TESTS` / `QT_BUILDING_QT`: decides whether to bootstrap standalone test project config.
  - `find_package(Qt6BuildInternals ... STANDALONE_TEST)`: pulls Qt internal test infrastructure when outside full Qt build.
  - `QT_FEATURE_private_tests`: hard gate; returns early if private tests are disabled.
  - `qt_internal_add_test(tst_qauthenticator ...)` with source `tst_qauthenticator.cpp`.
  - Links `Qt::NetworkPrivate`, confirming private API usage in test code.
- **Dependencies**: CMake >= 3.16 (standalone path), Qt6 build internals, Qt Network private module.
- **Integration role**: Wires this test into Qt’s auto-test suite with explicit private-module linkage, so internal authenticator state/methods can be validated.
- **Risks**:
  - Test silently excluded when `QT_FEATURE_private_tests` is off.
  - Reliance on private module/API increases fragility across refactors.
- **Study notes**:
  - This is intentionally an internal test harness, not a public-API-only test.
  - Build gating logic is important when reproducing failures in standalone vs in-tree builds.

## FILE: `sources/desktop/qtbase/tests/auto/network/kernel/qauthenticator/tst_qauthenticator.cpp`

- **Purpose**: Verifies `QAuthenticator` behavior across Basic, NTLM, Digest selection, method support checks, equality operators, and `clear()` semantics.
- **Important symbols/configuration**:
  - Test class: `tst_QAuthenticator` with slots:
    - `basicAuth_data/basicAuth`
    - `ntlmAuth_data/ntlmAuth`
    - `sha256AndMd5Digest`
    - `equalityOperators`
    - `isMethodSupported`
    - `testClear`
  - Private API use:
    - `QAuthenticatorPrivate::getPrivate(auth)`
    - `parseHttpResponse(...)`
    - `calculateResponse(...)`
    - `phase` checks (`Start`, `Done`)
    - `QAuthenticatorPrivate::isMethodSupported(...)`
  - Uses `QHttpHeaders` to emulate `WWW-Authenticate` challenges.
  - `QEXPECT_FAIL` marks known NTLM realm-extraction limitation for specific rows.
  - Conditional behavior in `isMethodSupported()` for `negotiate` depends on `QT_CONFIG(sspi)` or `QT_CONFIG(gssapi)`.
- **Dependencies**:
  - QtCore (`QString`, `QCoreApplication` via test harness).
  - QtTest (`QTest`, data-driven rows, assertions).
  - QtNetwork (`QAuthenticator`, `QHttpHeaders`).
  - Private header `qauthenticator_p.h` (internal behavior verification).
- **Integration role**:
  - Acts as regression coverage for auth handshake parsing/response generation logic in Qt Network internals.
  - Confirms algorithm preference policy: when Digest offers SHA-256 and MD5, implementation chooses MD5 (current supported path).
  - Validates method-support matrix and platform-conditional `negotiate` support.
- **Risks**:
  - Heavy dependence on exact encoded NTLM/basic response strings can break on intentional protocol-flag/implementation updates.
  - Expected-failure NTLM realm tests may hide regressions if behavior changes without updating expectations.
  - Digest test codifies current lack of SHA-256 support; future support rollout requires updating this assertion.
  - Private API coupling makes test maintenance sensitive to internal refactors.
- **Study notes**:
  - `detach()` + private pointer access is central for asserting internal state transitions, not just public output.
  - NTLM test distinguishes SSO vs explicit credentials by only setting user/password in non-SSO rows.
  - `testClear()` asserts `clear()` resets fields but keeps object non-null, which is a subtle semantic contract.

