# Research: sources/desktop/qtbase/tests/auto/network/ssl/qpassworddigestor/tst_qpassworddigestor.cpp

Source group: `group-016392-814411345a63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/network/ssl/qpassworddigestor/CMakeLists.txt`

**Purpose**
- Declares and wires the `tst_qpassworddigestor` auto-test target for Qt Network SSL password-derivation coverage.

**Important symbols / configuration**
- `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` guards standalone invocation.
- `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)` provides Qt’s test build helpers outside a full Qt build.
- `qt_internal_add_test(tst_qpassworddigestor ...)` defines the test.
- `LIBRARIES Qt::Network` links the test against network/SSL APIs under test.
- `BUNDLE_ANDROID_OPENSSL_LIBS` ensures OpenSSL runtime libs are bundled on Android test runs.

**Dependencies**
- CMake >= 3.16 (only in standalone path).
- Qt build internals package for standalone tests.
- Qt Network module.

**Integration role**
- Connects the test source into QtBase’s auto-test infrastructure so CI/local runs can validate `QPasswordDigestor` behavior across supported platforms.

**Risks**
- Relies on internal Qt CMake functions (`qt_internal_add_test`), so portability outside Qt’s build ecosystem is limited.
- Android-specific OpenSSL bundling behavior may hide platform packaging differences elsewhere.

**Study notes**
- This file is pure test registration; algorithmic assertions are entirely in `tst_qpassworddigestor.cpp`.


## `sources/desktop/qtbase/tests/auto/network/ssl/qpassworddigestor/tst_qpassworddigestor.cpp`

**Purpose**
- Validates `QPasswordDigestor::deriveKeyPbkdf1` and `deriveKeyPbkdf2` for both invalid-input handling and known-answer test vectors.

**Important symbols / configuration**
- Test class: `tst_QPasswordDigestor` with slots:
  - `inputSanityChecks()`
  - `pbkdf1Vectors_data()` / `pbkdf1Vectors()`
  - `pbkdf2Vectors_data()` / `pbkdf2Vectors()`
- `QTest::ignoreMessage(...)` asserts specific warning paths for invalid parameters.
- `QCryptographicHash::Algorithm` is data-driven via `QTest::addColumn`/`QFETCH`.
- `QTEST_MAIN(tst_QPasswordDigestor)` registers executable entry point.

**Dependencies**
- Qt Test (`QTest`, `QCOMPARE`, data tables).
- Qt Network (`qpassworddigestor.h`).
- Qt Core (`QByteArray`, `QCryptographicHash`).
- C++ `<limits>` for PBKDF2 maximum derived-key-length boundary test.

**Integration role**
- Acts as regression and conformance coverage for KDF behavior in Qt Network SSL stack.
- Exercises:
  - PBKDF1 constraints (only SHA-1/MD5, salt length exactly 8, iteration/key-size validity).
  - PBKDF2 boundary checks and RFC-based expected outputs (RFC6070 + RFC3962 sets).

**Risks**
- Warning-message matching is string-exact; message text changes can break tests without functional regressions.
- PBKDF1 vector source is noted as non-official (web archive), so trust level is weaker than RFC vectors.
- High-cost RFC6070 case (`16777216` iterations) is disabled, leaving extreme-iteration runtime behavior untested in regular CI.
- Coverage shown is primarily SHA-1 vectors; broader algorithm combinations are not exercised here.

**Study notes**
- Good example of Qt’s data-driven test style with `*_data()` + `QFETCH`.
- Null-byte handling is explicitly tested (`"pass\0word"`, `"sa\0lt"`), which is important for binary-safe password/salt treatment.
- Includes explicit max-length overflow check for PBKDF2 using `quint32` block-count limit math, useful for understanding implementation guardrails.

