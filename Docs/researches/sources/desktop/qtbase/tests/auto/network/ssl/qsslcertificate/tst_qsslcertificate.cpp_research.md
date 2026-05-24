# Research: sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/tst_qsslcertificate.cpp

Source group: `group-016393-ed8f35537170`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/.gitignore`

- **Purpose**: Ignores the built test binary `tst_qsslcertificate` in this test directory.
- **Important symbols/configuration**: Single ignore pattern: `tst_qsslcertificate`.
- **Dependencies**: None (Git metadata behavior only).
- **Integration role**: Keeps local/build artifacts out of version control during Qt test builds.
- **Risks**: Minimal; if binary naming changes, stale artifacts may no longer be ignored.
- **Study notes**: Confirms expected test target name used by build scripts.

## FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/CMakeLists.txt`

- **Purpose**: Defines build/test wiring for the `tst_qsslcertificate` auto-test and bundles required certificate fixtures.
- **Important symbols/configuration**:
  - Standalone test bootstrap when not building inside full Qt (`find_package(Qt6BuildInternals ... STANDALONE_TEST)`).
  - Hard gate: returns early unless `QT_FEATURE_private_tests` is enabled.
  - Recursively collects test data from `certificates/`, `more-certificates/`, `verify-certs/`, `pkcs12/`.
  - `qt_internal_add_test(tst_qsslcertificate ...)` links `Qt::Network` and includes Android OpenSSL bundle flag.
- **Dependencies**:
  - CMake >= 3.16 in standalone mode.
  - Qt internal test infra (`Qt6BuildInternals`, `qt_internal_add_test`).
  - SSL fixture directories present in source tree.
- **Integration role**: Connects test source + large fixture set to Qt’s CI/test runner across platforms/backends.
- **Risks**:
  - `GLOB_RECURSE` may silently include unintended files.
  - Missing `private_tests` feature means test is skipped entirely (coverage gap if not noticed).
- **Study notes**: Data-driven test design depends heavily on fixture directory contents; fixture churn can change test behavior without C++ edits.

## FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/tst_qsslcertificate.cpp`

- **Purpose**: Comprehensive QtTest suite for `QSslCertificate` behavior: parsing, encoding, metadata extraction, verification, extensions, threading, PKCS#12 import, and backend-specific edge cases.
- **Important symbols/configuration**:
  - Test class: `tst_QSslCertificate`.
  - Fixture indexing structures: `CertInfo`, `certInfoList`, `subjAltNameMap`, `pubkeyMap`, `md5Map`, `sha1Map`.
  - Backend abstraction: `TLSBackend` + `currentBackend()` using `QSslSocket::activeBackend()`.
  - Data discovery in `initTestCase()` via filename regex conventions (`.san`, `.pubkey`, `.digest-md5`, `.digest-sha1`).
  - Many `_data()` methods drive matrix-style tests with `QTest` rows.
  - OpenSSL-gated behavior via `currentBackend()` checks and `QT_NO_OPENSSL` guards.
- **Dependencies**:
  - Qt modules: `QtTest`, `QtCore`, `QtNetwork`.
  - SSL APIs: `QSslCertificate`, `QSslKey`, `QSslSocket`, `QSslCertificateExtension`, `QSslConfiguration`, `QSslError`.
  - Optional OpenSSL headers/macros for specific attribute names/behavior.
  - Extensive on-disk certificate corpus under testdata dirs.
- **Integration role**:
  - Validates cross-backend TLS certificate semantics in Qt Network.
  - Exercises historical bug regressions (e.g., malformed certs, NUL-in-name attacks, lazy init, generalized-time dates, PKCS#12 failures).
  - Uses runtime skips/expect-fails to preserve portability while still asserting backend-specific contracts.
- **Risks**:
  - Backend divergence is explicit; several tests only pass on OpenSSL or are skipped elsewhere, reducing uniform coverage.
  - Some assertions are brittle to upstream library output/version changes (`toText()` accepts two known OpenSSL outputs only).
  - Data-coupled expectations (counts, wildcard matches, extension totals) can fail when fixture set changes.
  - `verify()` temporarily mutates global default SSL configuration; guarded restore exists, but this pattern can still be fragile in broader shared test environments.
- **Study notes**:
  - High-value areas: `verify()`, `extensions()/extensionsCritical()`, `pkcs12()`, and NUL-in-CN/SAN tests (security-sensitive behavior).
  - `threadSafeConstMethods()` specifically checks shallow-copy concurrent read safety.
  - `invalidDateTime()` documents backend discrepancy (OpenSSL may load cert with null dates; others may reject entirely).

