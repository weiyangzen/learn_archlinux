# Research: sources/security/gnutls/tests/windows/cng-windows.c

Source group: `group-026744-b57a0a6a9d8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/tests/windows/Makefile.am`
- **Purpose**: Defines a Windows-focused GnuTLS test target (`cng-windows`) plus two test-only shim DLLs (`ncrypt.la`, `crypt32.la`) used to emulate Windows crypto APIs under test.
- **Important symbols/config**:
  - `check_LTLIBRARIES = ncrypt.la crypt32.la` under `if WINDOWS`.
  - `LOG_COMPILER = $(srcdir)/check-output` (wraps test execution via Wine output checker).
  - `TESTS_ENVIRONMENT` sets `WINEDLLOVERRIDES="crypt32=n,ncrypt=n"` so Wine loads local replacement DLLs instead of built-ins.
  - `ctests += cng-windows`; `TESTS = $(ctests) $(dist_check_SCRIPTS)`.
- **Dependencies**: Links test program against `libutils.la`, `libgnu.la`, `libgnutls.la`; shim DLLs link `libgnu`, `libgnutls`, and Windows libs (`msvcrt`, `kernel32`, `user32`).
- **Integration role**: Build/test harness glue that forces the `cng-windows` test to run against controlled crypto provider behavior.
- **Risks**:
  - Heavy reliance on Wine override behavior; misconfiguration can silently test wrong DLL implementations.
  - Windows-only settings inside `if WINDOWS`; portability logic depends on source-level `_WIN32` guards.
- **Study notes**: This file is the control plane for the whole test setup; understanding `WINEDLLOVERRIDES` is key to interpreting outcomes.

### FILE: `sources/security/gnutls/tests/windows/check-output`
- **Purpose**: Shell wrapper that runs a Wine command, scans output for `Unhandled exception`, and fails test if found.
- **Important symbols/config**:
  - `TMPFILE=wine.$$.out`
  - `wine $* >$TMPFILE`
  - `grep -i "Unhandled exception" $TMPFILE` controls exit status.
- **Dependencies**: Requires `wine`, `grep`, POSIX `sh`.
- **Integration role**: Used as `LOG_COMPILER` so Automake tests are executed through this crash detector.
- **Risks**:
  - Does not capture `stderr`; Wine crashes written there may be missed.
  - Unquoted `$*` can break argument handling.
  - Prints temp filename unconditionally (extra noise in logs).
- **Study notes**: If test flakiness appears, first check whether exceptions are emitted on stderr and not being detected.

### FILE: `sources/security/gnutls/tests/windows/cng-windows.c`
- **Purpose**: Main functional test for Windows system-key signing via GnuTLS abstractions, backed by local `ncrypt`/`crypt32` stubs.
- **Important symbols/config**:
  - `doit()` initializes GnuTLS, optional debug logging, runs `test_sig()`.
  - `_WIN32` guard: non-Windows path exits `77` (skip).
  - Fixed test vectors: `sha256_hash_data`, `md5sha1_hash_data`, `invalid_hash_data`, `raw_data`.
  - Imports key via `gnutls_privkey_import_url(privkey, "system:win:id=123456", 0)`.
  - Tests:
    - RSA/SHA256 sign + verify success.
    - Verify failure on invalid digest (`GNUTLS_E_PK_SIG_VERIFY_FAILED`).
    - TLS1 RSA raw MD5+SHA1 path.
    - Raw DigestInfo path via `gnutls_encode_ber_digest_info`.
- **Dependencies**: GnuTLS core/x509/abstract/system-keys APIs, local `cert_dat` (`../cert-common.h`), `utils.h`, stub assertion macro header.
- **Integration role**: End-to-end consumer proving GnuTLS Windows system-key backend behavior against deterministic fake provider/cert-store layers.
- **Risks**:
  - Assertions abort test process; limited diagnostics on intermediate state.
  - Comment says “sha1 hash of hello” for SHA-256 vector (stale comment, potential confusion).
- **Study notes**: This is the best entry point for understanding expected API flow and success/failure semantics.

### FILE: `sources/security/gnutls/tests/windows/crypt32.c`
- **Purpose**: Minimal `crypt32` replacement DLL exporting selected CryptoAPI routines with canned behavior.
- **Important symbols/config**:
  - `VALID_PTR` sentinel used as fake store/context handle.
  - `CertOpenSystemStore`, `CertOpenStore`, `CertFindCertificateInStore` return fake success/context.
  - `CertGetCertificateContextProperty` returns synthetic values for:
    - `CERT_FRIENDLY_NAME_PROP_ID`
    - `CERT_KEY_IDENTIFIER_PROP_ID`
    - `CERT_NCRYPT_KEY_HANDLE_TRANSFER_PROP_ID`
    - `CERT_KEY_PROV_INFO_PROP_ID`
  - Most CAPI routines (`Crypt*`) are placeholders returning failure/neutral values.
- **Dependencies**: Windows crypto headers, `assert`, `ncrypt-int.h`, `utils.h`.
- **Integration role**: Simulates cert-store discovery/property access so GnuTLS can find an NCrypt-backed key without real Windows store state.
- **Risks**:
  - Uses `snprintf` for binary-ish property payloads; behavior may not match real property encoding.
  - Hardcoded assertions tightly couple expected call patterns; backend changes can fail test for non-semantic reasons.
- **Study notes**: Focus on property IDs returned here; they define what GnuTLS “sees” from the certificate context.

### FILE: `sources/security/gnutls/tests/windows/ncrypt-int.h`
- **Purpose**: Test-local assertion helper macro.
- **Important symbols/config**:
  - `#define assert_int_nequal(x, y) assert((x) == (y))`
- **Dependencies**: Requires `assert` from including translation unit.
- **Integration role**: Used across stubs/tests for quick equality checks.
- **Risks**:
  - Name suggests “not equal” but implementation checks equality; easy to misread and misuse.
- **Study notes**: Treat this macro as “assert equal,” despite naming.

### FILE: `sources/security/gnutls/tests/windows/ncrypt.c`
- **Purpose**: Dummy `ncrypt` replacement DLL implementing enough NCrypt behavior to back signing/decryption tests with a hardcoded private key.
- **Important symbols/config**:
  - `NCryptOpenKey`: creates `gnutls_privkey_t` from `key_dat` and casts it to `NCRYPT_KEY_HANDLE`.
  - `NCryptSignHash`: maps `BCRYPT_PKCS1_PADDING_INFO.pszAlgId` (`SHA1`/`SHA256`) to GnuTLS digest IDs; supports raw TLS1 RSA path when alg is absent.
  - `NCryptDecrypt`: decrypts via `gnutls_privkey_decrypt_data` with `NCRYPT_PAD_PKCS1_FLAG`.
  - `NCryptFreeObject`: deinitializes casted `gnutls_privkey_t`.
  - `NCryptGetProperty`: returns `BCRYPT_RSA_ALGORITHM`.
- **Dependencies**: GnuTLS private-key APIs, Windows NCrypt types, `key_dat` from `../cert-common.h`, local assert macro.
- **Integration role**: Bridges Windows NCrypt API surface to GnuTLS internals so system-key code path can run deterministically in tests.
- **Risks**:
  - Handle casting between NCrypt handles and `gnutls_privkey_t` is test-only and unsafe outside this controlled environment.
  - Several functions return non-standard status patterns (`1`, `0x0000ffff`) that may diverge from real NCrypt semantics.
  - Buffer sizing behavior is fixed (`256`) for probe calls; can mask size-related edge cases.
- **Study notes**: This file is the core emulation layer; compare its return conventions against real NCrypt docs when diagnosing backend compatibility issues.

