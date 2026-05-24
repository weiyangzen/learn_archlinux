# Research: sources/desktop/qtbase/tests/auto/network/ssl/qsslkey/rsa-with-passphrase-aes192.pem

Source group: `group-016402-86e5f3a90242`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslkey/.gitignore`
- **Purpose:** Ignores the built test binary `tst_qsslkey` in this test directory.
- **Important symbols/configuration:** Single ignore entry: `tst_qsslkey`.
- **Dependencies:** Git ignore behavior only.
- **Integration role:** Keeps local/test build artifacts out of source control for this auto-test.
- **Risks:** If binary name changes, stale artifacts may stop being ignored.
- **Study notes:** Confirm whether other generated files (logs/core dumps) are intentionally tracked elsewhere.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslkey/CMakeLists.txt`
- **Purpose:** Defines build/test target for SSL key tests and collects key fixture data files.
- **Important symbols/configuration:**
  - Standalone-test bootstrap via `Qt6BuildInternals` when not building full Qt.
  - `file(GLOB_RECURSE ...)` collects `keys/*` and `rsa-*.pem` into `TESTDATA`.
  - `qt_internal_add_test(tst_qsslkey ...)` links `Qt::Network`.
  - Conditional link to `WrapOpenSSL::WrapOpenSSL` for developer builds with OpenSSL linked.
  - Conditional link to `Qt::CorePrivate` and `Qt::NetworkPrivate` in developer builds.
- **Dependencies:** Qt test infra, Qt Network, optional OpenSSL wrapper/private Qt libs.
- **Integration role:** Ensures the test executable and all key fixtures are available across backends/configs.
- **Risks:** Recursive globs can silently pull unexpected files; test behavior depends on backend feature flags.
- **Study notes:** Check CI matrix for `QT_FEATURE_openssl_linked` and backend-specific coverage.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslkey/rsa-with-passphrase-3des.pem`
- **Purpose:** Encrypted RSA private key fixture using `DES-EDE3-CBC` (3DES).
- **Important symbols/configuration:** PEM headers include `Proc-Type: 4,ENCRYPTED` and `DEK-Info: DES-EDE3-CBC,...`.
- **Dependencies:** Backend support for 3DES decryption when constructing `QSslKey`.
- **Integration role:** Used by passphrase and decryption correctness tests (`passphraseChecks`).
- **Risks:** Legacy cipher; behavior may vary with provider policy in modern OpenSSL builds.
- **Study notes:** In test code, expected passphrase for this file is `"123"`.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslkey/rsa-with-passphrase-aes128.pem`
- **Purpose:** Encrypted RSA private key fixture using `AES-128-CBC`.
- **Important symbols/configuration:** `DEK-Info: AES-128-CBC,...`.
- **Dependencies:** AES support in active TLS backend/OpenSSL build.
- **Integration role:** Validates passphrase handling and encrypted-key loading.
- **Risks:** AES tests are conditionally compiled/run depending on backend/OpenSSL AES availability.
- **Study notes:** Test expects passphrase `"1234"` for AES-encrypted fixtures.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslkey/rsa-with-passphrase-aes192.pem`
- **Purpose:** Encrypted RSA private key fixture using `AES-192-CBC`.
- **Important symbols/configuration:** `DEK-Info: AES-192-CBC,...`.
- **Dependencies:** Same AES/backend constraints as other AES fixtures.
- **Integration role:** Broadens cipher coverage beyond AES-128/AES-256.
- **Risks:** Backend differences can cause selective test skips/failures if AES unsupported.
- **Study notes:** Passphrase in tests is `"1234"`.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslkey/rsa-with-passphrase-aes256.pem`
- **Purpose:** Encrypted RSA private key fixture using `AES-256-CBC`.
- **Important symbols/configuration:** `DEK-Info: AES-256-CBC,...`.
- **Dependencies:** AES-256 handling in backend/OpenSSL.
- **Integration role:** Tests high-strength AES encrypted PEM parsing and passphrase validation.
- **Risks:** Feature gating can reduce effective coverage on non-OpenSSL/generic backends.
- **Study notes:** Passphrase in tests is `"1234"`.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslkey/rsa-with-passphrase-des.pem`
- **Purpose:** Encrypted RSA private key fixture using legacy `DES-CBC`.
- **Important symbols/configuration:** `DEK-Info: DES-CBC,...`.
- **Dependencies:** Legacy DES availability (not default in OpenSSL 3 provider model).
- **Integration role:** Exercises backward compatibility for legacy-encrypted private keys.
- **Risks:** Often unavailable by default in OpenSSL 3; test code conditionally excludes in that case.
- **Study notes:** Passphrase in tests is `"123"`.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslkey/rsa-with-passphrase-rc2.pem`
- **Purpose:** Encrypted RSA private key fixture using `RC2-CBC`.
- **Important symbols/configuration:** `DEK-Info: RC2-CBC,...`.
- **Dependencies:** RC2 support; backend semantics differ (notably Schannel RC2 key-size behavior).
- **Integration role:** Covers RC2 decryption path and wrong/correct passphrase behavior.
- **Risks:** RC2 is legacy; OpenSSL 3/provider and Schannel behavior can cause skips/expected failures.
- **Study notes:** Passphrase in tests is `"123"`.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslkey/rsa-without-passphrase.pem`
- **Purpose:** Unencrypted RSA private key fixture.
- **Important symbols/configuration:** Plain PKCS#1-style PEM private key (no encrypted headers).
- **Dependencies:** Basic RSA PEM parsing only.
- **Integration role:** Baseline for constructor/serialization/copy/length tests and no-passphrase checks.
- **Risks:** If accidentally replaced with encrypted key, `noPassphraseChecks` semantics break.
- **Study notes:** Used to confirm null/empty/arbitrary passphrase still succeeds for unencrypted keys.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslkey/tst_qsslkey.cpp`
- **Purpose:** Main Qt auto-test suite for `QSslKey` parsing, conversion, copy semantics, passphrase handling, and internal crypto helper behavior.
- **Important symbols/configuration:**
  - Test class `tst_QSslKey`, fixture struct `KeyInfo`, dynamic test row generation from `keys/` files.
  - Backend detection via `QSslSocket::activeBackend()` (`openssl`, `securetransport`, `schannel`).
  - Algorithm/fixture filtering in `algorithmsSupported()` and unsupported-curve filtering.
  - OpenSSL-internal handle test (`constructorHandle`) gated by `QT_BUILD_INTERNAL` and symbol resolution.
  - Passphrase tests for DES/RC2/3DES/AES fixtures; OpenSSL 3 legacy-provider caveats handled.
  - `TEST_CRYPTO` section validates `QSslKeyPrivate::encrypt/decrypt` vectors for DES/3DES/RC2/AES.
- **Dependencies:** Qt Test (`QTest`), Qt Network SSL APIs, optional private Qt/OpenSSL internals, runtime TLS backend capabilities.
- **Integration role:** Regression safety net for cross-backend SSL key behavior; catches format/cipher/passphrase/serialization regressions.
- **Risks:**
  - Backend-conditional skips can hide regressions on specific providers.
  - OpenSSL version/provider differences materially change algorithm availability.
  - One placeholder test remains unimplemented: `equalsOperator()`.
- **Study notes:**
  - Filename regex in `initTestCase()` maps fixtures to algorithm/type/length/format, including ML-DSA names for newer OpenSSL.
  - `toPemOrDer()` explicitly documents known format-normalization limitations for PKCS#8 and OpenSSL conversions.
  - Good entry points for behavior reading: `constructor()`, `toEncryptedPemOrDer()`, `passphraseChecks()`, `encrypt()`.

