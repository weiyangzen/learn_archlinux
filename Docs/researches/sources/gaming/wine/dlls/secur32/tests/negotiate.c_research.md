# Research: sources/gaming/wine/dlls/secur32/tests/negotiate.c

Source group: `group-019417-f6bdf2df02f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/secur32/tests/Makefile.in`
- **Purpose**: Defines the Wine test DLL target for `secur32` tests and composes this suite from five C test units.
- **Important symbols/config**:
  - `TESTDLL = secur32.dll`
  - `IMPORTS = secur32 crypt32 ncrypt advapi32 ws2_32`
  - `SOURCES = main.c negotiate.c ntlm.c schannel.c secur32.c`
- **Dependencies**: Links SSPI/security (`secur32`), certificate/key stacks (`crypt32`, `ncrypt`), system auth/LSA (`advapi32`), and socket networking (`ws2_32`).
- **Integration role**: Aggregates provider-specific tests (Negotiate/NTLM/Schannel/Kerberos/general secur32 APIs) into one test module for Wine conformance.
- **Risks**: Any import ABI mismatch or platform feature gaps can fail many tests at once.
- **Study notes**: Use this file first to map test scope and cross-check that all provider areas are represented.

---

### FILE: `sources/gaming/wine/dlls/secur32/tests/main.c`
- **Purpose**: Basic smoke/contract tests for core secur32 entry points and logon session metadata retrieval.
- **Important symbols/config**:
  - `getSecError()` status decoder for assertion messages.
  - `testInitSecurityInterface()`, `testEnumerateSecurityPackages()`, `testQuerySecurityPackageInfo()`, `test_get_logon_session_data()`.
  - `setupPackageA()` wrapper around `QuerySecurityPackageInfoA`.
- **Dependencies**: SSPI (`InitSecurityInterfaceA`, `EnumerateSecurityPackagesA`, `QuerySecurityPackageInfoA`), LSA/token APIs (`OpenProcessToken`, `GetTokenInformation`, `LsaGetLogonSessionData`).
- **Integration role**: Validates that base package discovery and package metadata work before deeper provider-specific tests run.
- **Risks**:
  - Environment-sensitive (`num_packages` may be 0; several `todo_wine` paths).
  - Minimal semantic checks on logon payload fields (presence > deep correctness).
- **Study notes**: Good reference for expected package enumeration behavior and memory ownership (`FreeContextBuffer`, `LsaFreeReturnBuffer`).

---

### FILE: `sources/gaming/wine/dlls/secur32/tests/negotiate.c`
- **Purpose**: Exercises Negotiate SSP handshake lifecycle, LSA package calls, and credential acquisition edge cases.
- **Important symbols/config**:
  - Capability baselines: `NEGOTIATE_BASE_CAPS`, `NTLM_BASE_CAPS`.
  - Core harness: `struct sspi_data`, `setup_client/server`, `run_client/server`, `communicate`, `cleanup_buffers`.
  - Tests: `test_authentication()`, `test_Negotiate()`, `test_AcquireCredentialsHandle()`.
- **Dependencies**: SSPI handshake APIs, LSA package APIs (`LsaLookupAuthenticationPackage`, `LsaCallAuthenticationPackage`), RPC authn IDs.
- **Integration role**: Confirms Negotiate-to-NTLM fallback/selection behavior and checks returned context/package metadata against Windows expectations.
- **Risks**:
  - Highly version-dependent expected flags/values (`broken(...)`, optional capability combinations).
  - Buffer-size assumptions and strict heap layout checks can break with implementation changes.
- **Study notes**: Track how `SECPKG_ATTR_NEGOTIATION_INFO` and `SECPKG_ATTR_SIZES` are validated; this is the clearest behavioral contract for Negotiate in this suite.

---

### FILE: `sources/gaming/wine/dlls/secur32/tests/ntlm.c`
- **Purpose**: Deep NTLM SSP validation: handshake states, token format bits, signature/encryption operations, and credentials API variants.
- **Important symbols/config**:
  - `SspiData` test harness + `setup*`/`run*`/`communicate`.
  - NTLM protocol structures/fixtures: `server_challenge`, `message_signature`, `crypt_trailer_client`.
  - Major tests: `testInitializeSecurityContextFlags`, `testAuth`, `test_Signature`, `test_Encrypt`, `testAcquireCredentialsHandle*`, `test_cred_multiple_use`, `test_null_auth_data`.
- **Dependencies**: SSPI core, RPC constants, crypt algorithm IDs (`CALG_RC4`), `secext` username APIs.
- **Integration role**: Acts as protocol-level conformance coverage for NTLM message generation/verification and context attribute behavior.
- **Risks**:
  - Relies on fixed token byte expectations and known dummy signatures in specific auth modes.
  - Legacy crash-avoidance comments indicate unstable behavior for malformed inputs on Windows.
  - Multiple `todo_wine`/`broken` branches imply expected divergence.
- **Study notes**: Prioritize `testInitializeSecurityContextFlags()` and `test_Signature()/test_Encrypt()` to understand how request attributes map to NTLM negotiate flags and message protection semantics.

---

### FILE: `sources/gaming/wine/dlls/secur32/tests/schannel.c`
- **Purpose**: Comprehensive Schannel coverage across credential acquisition, TLS/DTLS handshakes, ALPN negotiation, context attributes, message crypto, renegotiation/shutdown, and CNG key handling.
- **Important symbols/config**:
  - Embedded cert/key fixtures: `bigCert`, `selfSignedCert`, `privKey`, `pfxdata`.
  - Credential helpers: `init_cred`, `test_supported_protocols`, `test_supported_algs`, `test_strength`.
  - Handshake/data-path helpers: `init_buffers`, `reset_buffers`, `receive_data`, `test_context_output_buffer_size`.
  - High-value tests: `test_communication`, `test_application_protocol_negotiation`, `test_server_protocol_negotiation`, `test_dtls`, `test_connection_shutdown`, `test_ncrypt_key_credentials`.
- **Dependencies**: SSPI/Schannel, Winsock, CryptoAPI (`CryptAcquireContext`, `CryptImportKey`, `CryptHashCertificate`), Cert store APIs (`PFXImportCertStore`), CNG (`NCrypt*`).
- **Integration role**: Primary interoperability and behavioral contract suite for Schannel provider implementation, including real network handshake against `test.winehq.org`.
- **Risks**:
  - External network dependency makes tests flaky/offline-sensitive.
  - OS-version variability is high (`todo_wine`, `broken` for cipher suites, buffer semantics, renegotiation details).
  - Large static key/cert blobs increase maintenance burden and readability cost.
- **Study notes**: Split reading by concern: credential acquisition matrix, handshake state machine, post-handshake attribute validation, then DTLS/shutdown edge paths.

---

### FILE: `sources/gaming/wine/dlls/secur32/tests/secur32.c`
- **Purpose**: Validates secur32 exported utility APIs (name APIs, SSPI function table, auth identity encode/decode helpers) plus Kerberos package and ticket-cache interactions.
- **Important symbols/config**:
  - Dynamic proc loading from `secur32.dll`/`security.dll` (`GetProcAddress` for optional exports).
  - Name format sweep: `formats[]` through `GetComputerObjectName*` and `GetUserNameEx*`.
  - SSPI identity helpers: `SspiEncodeStringsAsAuthIdentity`, `SspiEncodeAuthIdentityAsStrings`, `SspiPrepareForCredWrite`, `SspiZeroAuthIdentity`.
  - Kerberos coverage: `test_kerberos()`, `test_ticket_cache()` via LSA auth package calls.
- **Dependencies**: secur32/security exports, SSPI, credential manager constants (`CRED_TYPE_DOMAIN_PASSWORD`), LSA/Kerberos package APIs.
- **Integration role**: Bridges low-level provider tests with higher-level secur32 utility surface and Kerberos LSA plumbing.
- **Risks**:
  - Many outcomes depend on domain join/state and mapped identity availability.
  - Optional exports vary by platform; tests must gracefully skip.
  - One notable typo-risk in cleanup path (`FreeCredentialHandle` spelling in `test_kerberos`) is worth double-checking against headers/macros.
- **Study notes**: Useful as a map of secur32 “public utility” contracts and expected error codes for null/size-probing patterns.

