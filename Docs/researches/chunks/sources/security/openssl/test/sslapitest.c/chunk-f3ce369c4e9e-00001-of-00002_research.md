## CHUNK Notes — `sources/security/openssl/test/sslapitest.c` (bytes 0–262144)

### Purpose
This chunk is the core of OpenSSL’s SSL/TLS API regression and behavior test suite. It validates handshake behavior, session/ticket semantics, key logging, OCSP stapling, TLS 1.3 early data, PSK flows, key updates, ciphersuite/group negotiation, BIO ownership/refcount rules, KTLS paths, and related edge cases across protocol versions and build modes.

### Important symbols / configuration
- Compile-time gates heavily shape coverage: `OPENSSL_NO_*`, `OSSL_NO_USABLE_TLS1_3`, KTLS feature macros, FIPS checks.
- Shared global test state:
  - Context/cert paths: `libctx`, `cert*`, `privkey*`, `certsdir`, `tmpfilename`, etc.
  - PSK/ticket/session counters and objects: `clientpsk`, `serverpsk`, `use_session_cb_cnt`, `find_session_cb_cnt`, `new_called`, `remove_called`, `get_called`.
  - Keylog buffers and counters.
  - OCSP callback state and signer controls.
- Reusable helpers:
  - Keylog parsing/validation: `test_keylog_output`, `compare_hex_encoded_buffer`.
  - Early-data setup/control: `setupearly_data_test`, `check_early_data_timeout`.
  - Cookie/stateless helpers, custom extension callbacks, group/cipher setup helpers.
- Uses internal structs/APIs in places (`SSL_CONNECTION_FROM_SSL_ONLY`, record-layer sequence access), not just public API surface.

### Dependencies
- Public OpenSSL subsystems: `ssl`, `ocsp`, `srp`, `x509`, providers, params, RAND, DH.
- Test framework and utilities: `helpers/ssltestlib.h`, `testutil.h`, `testutil/output.h`.
- Internal headers for advanced assertions: `ssl_local.h`, record internals, KTLS internals, group internals.
- Environment/corpus dependencies: certificate/key fixtures and SRP/OCSP files under test data dirs.

### Integration role
This file acts as an integration stress-test for `libssl` behavior under many runtime and compile-time combinations. It verifies contract-level semantics that other code assumes:
- session cache lifecycle and callbacks,
- PSK callback precedence (new vs old style),
- early-data accept/reject rules including HRR/replay paths,
- custom extension API behavior (old/new API and TLS context mapping),
- TLS 1.3 ticket and key update state-machine behavior,
- protocol/ciphersuite/group negotiation invariants,
- OCSP stapling single/multi-response logic.

### Risks and fragility points
- Global mutable counters/state can cause order-dependence or leakage across tests if cleanup is missed.
- Timing-sensitive early-data checks (`check_early_data_timeout`) can still be flaky in slow CI.
- KTLS tests are platform/kernel/cipher dependent and frequently skip; behavior differs by TX/RX capability.
- Internal-structure assertions (sequence numbers, record buffers) are brittle across refactors.
- Buffer/token parsing assumptions:
  - fixed-size keylog buffers (`LOG_BUFFER_SIZE`) can overflow test expectations,
  - `strtok` mutates buffers and is stateful.
- FIPS/version-conditional behavior causes divergent pass/fail/skip expectations.
- Network/BIO state-machine tests (`SSL_set_bio`, retry BIOs, partial handshake driving) are sensitive to subtle ownership/refcount changes.

### Study notes
- The chunk is organized as feature clusters; read in this order for comprehension:
  1. Keylog and cert-chain verification tests.
  2. ClientHello/EMS/CCS/large-record tests.
  3. KTLS and sendfile tests.
  4. Session cache/ticket machinery (incl. post-handshake auth interactions).
  5. Early data matrix (normal, replay, skip/HRR, PSK consistency checks, per-ciphersuite).
  6. TLS 1.3 ciphersuite/group/key-exchange and negotiated-group semantics.
  7. BIO ownership/refcount regression tests and custom extension APIs.
  8. Key exporter and KeyUpdate state-machine tests.
- The chunk ends mid-SRP test setup (`test_srp`), so SRP coverage is incomplete in this partial view.
