# Research: sources/desktop/qtbase/tests/manual/network/ssl/client-auth/tst_manual_ssl_client_auth.cpp

Source group: `group-017215-a08b2b2dcf08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/network/ssl/client-auth/CMakeLists.txt`

**Purpose**
- Defines a Qt **manual SSL client-auth test** target: `tst_manual_ssl_client_auth`.
- Bundles certificate/key fixtures into Qt resources for runtime lookup via `:/...` paths.

**Important symbols/configuration**
- `qt_internal_add_manual_test(...)`
  - Target name: `tst_manual_ssl_client_auth`
  - Source: `tst_manual_ssl_client_auth.cpp`
  - Link dependency: `Qt::Network`
- `qt_internal_add_resource(...)`
  - Resource name: `tst_manual_ssl_client_auth`
  - `PREFIX "/"` so files are addressable as `:/<name>.pem`
  - `BASE "certs"` trims resource paths to flat names (e.g., `:/rootCA.pem`).

**Dependencies**
- Build-time: Qt internal CMake API + `Qt::Network`.
- Runtime data: PEM cert/key files listed in `certs/`.

**Integration role**
- Connects the manual test binary to its required TLS material; without this resource block, runtime cert loading in the `.cpp` would fail.

**Risks**
- Resource/file name mismatch breaks `QSslCertificate::fromPath(...)` and key loading.
- Missing generated certs in source tree causes build/runtime failures.

**Study notes**
- Resource layout directly matches hardcoded runtime paths in the test (`:/rootCA.pem`, `:/127.0.0.1.pem`, etc.), so any rename must be synchronized.

---

### FILE: `sources/desktop/qtbase/tests/manual/network/ssl/client-auth/tst_manual_ssl_client_auth.cpp`

**Purpose**
- Manual test for **mutual TLS/client certificate verification** behavior using `QSslServer` + `QSslSocket`.
- Exercises success/failure scenarios by toggling compile-time booleans around CA trust and presented certs.

**Important symbols/configuration**
- Scenario toggles:
  - `TestServerPresentsIncorrectCa`
  - `TestClientPresentsIncorrectCa`
  - `UseGlobalConfiguration`
- `ServerThread : QThread`
  - Creates `QSslServer`, sets server cert/key, peer verify mode (`VerifyPeer`), starts listening on `127.0.0.1:24242`.
  - Emits debug logging for handshake, verification errors, and socket errors.
- Client setup (`main`)
  - Optionally overrides `QSslConfiguration::defaultConfiguration()` CA list with `:/rootCA.pem`.
  - Chooses client cert/key pair based on `TestClientPresentsIncorrectCa`.
  - Adjusts CA certificates depending on `UseGlobalConfiguration` and server-CA scenario.
  - Connects with `connectToHostEncrypted("127.0.0.1", 24242)` and logs `encrypted`, `sslErrors`, `errorOccurred`, `connected`.

**Dependencies**
- QtCore: `QCoreApplication`, `QThread`, `QFile`, `QFileInfo`.
- QtNetwork: `QSslSocket`, `QSslServer`, `QSslConfiguration`, `QSslKey`, `QSslError`.
- Qt resource cert/key files from the CMake resource target.

**Integration role**
- Lives under `tests/manual/...`: intended for developer/operator validation of SSL auth behavior, not automated CI pass/fail logic.
- Validates interaction between per-socket SSL config and global default SSL config overrides.

**Risks**
- Uses fixed localhost port `24242`; collisions can cause flaky/manual failures.
- `fromPath(...).first()` assumes non-empty cert list; missing resources may crash/assert depending on Qt behavior.
- Global SSL default override can affect trust expectations; code compensates by re-injecting system CAs in one branch.
- Threaded server + app quit signaling relies on event-loop timing; manual test may be timing-sensitive.

**Study notes**
- Key learning point is CA precedence: global default CA override vs socket-local CA lists.
- Scenario comments encode expected outcomes (e.g., “incorrect CA: should fail”); useful for constructing a quick test matrix when toggling constants.

