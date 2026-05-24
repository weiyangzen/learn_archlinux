# Research: sources/gaming/wine/dlls/wintrust/tests/Makefile.in

Source group: `group-019804-6d060cbf8eb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wintrust/tests/Makefile.in`
- **Purpose:** Defines the Wine test module for `wintrust` tests.
- **Important config/symbols:** `TESTDLL = wintrust.dll`, `IMPORTS = wintrust crypt32 advapi32`, `SOURCES = asn.c crypt.c register.c softpub.c`.
- **Dependencies:** Links test code against WinTrust/Crypt32/Advapi32 APIs.
- **Integration role:** Entry point that composes the full `wintrust` test suite from four focused source files.
- **Risks:** If imports drift from source usage, tests may build but skip runtime coverage due missing proc resolution.
- **Study notes:** This file is the suite manifest; source order reflects test areas (ASN, catalog crypto, registration, softpub/provider behavior).

## `sources/gaming/wine/dlls/wintrust/tests/asn.c`
- **Purpose:** Byte-accurate unit tests for ASN.1 encode/decode behavior of WinTrust-specific structs.
- **Important symbols/config:** `pCryptEncodeObjectEx`, `pCryptDecodeObjectEx`; tests for `SPC_FINANCIAL_CRITERIA`, `SPC_LINK`, `SPC_PE_IMAGE_DATA`, `SPC_INDIRECT_DATA_CONTENT`, `CAT_MEMBERINFO`, `CAT_NAMEVALUE`, `SPC_SP_OPUS_INFO`; many fixed DER blobs (`*_SPCLink`, `spcidcWith*`, etc.).
- **Dependencies:** `crypt32.dll` proc lookup; `wincrypt.h`, `wintrust.h`; Wine test macros (`ok`, `skip`, `todo_wine` style assertions).
- **Integration role:** Guards Wine’s ASN serializers/parsers against Windows wire-format and error-code behavior.
- **Risks:** Highly brittle to implementation differences (exact bytes, legacy OSS errors, version-specific failures like `CRYPT_E_ASN1_EOD`); several tests encode historical quirks.
- **Study notes:** Focus on choice/optional-field encoding patterns and decode allocation behavior (`CRYPT_DECODE_ALLOC_FLAG` + `LocalFree`).

## `sources/gaming/wine/dlls/wintrust/tests/crypt.c`
- **Purpose:** Exercises catalog-admin, catalog-file, CDF parsing, hashing, and SIP signed-data APIs in `wintrust`.
- **Important symbols/config:** Large fixtures `test_cdf`, `test_catalog`; dynamic procs like `CryptCATAdminAcquireContext(2)`, `CryptCATAdminCalcHashFromFileHandle(2)`, `CryptCATOpen`, CDF APIs, `CryptSIPGetSignedDataMsg`, `CryptSIPPutSignedDataMsg`; helper callback `cdf_callback`.
- **Dependencies:** WinTrust exports, file/registry/system-directory behavior, temp files, `mscat.h` types.
- **Integration role:** Validates end-to-end catalog lifecycle (context→hash→catalog open/add/remove/enumerate) and SIP message persistence semantics.
- **Risks:** Environment-sensitive tests (admin rights, `CatRoot/CatRoot2` side effects, OS-version error differences, `todo_wine` expectations); can be flaky across privilege levels.
- **Study notes:** Key coverage split is parameter validation, behavior parity, and backward-compat branches (`broken(...)`, legacy Windows differences).

## `sources/gaming/wine/dlls/wintrust/tests/register.c`
- **Purpose:** Tests WinTrust registration and policy-flag APIs.
- **Important symbols/config:** `WintrustAddActionID`, `WintrustRemoveActionID`, `WintrustAddDefaultForUsage`, `WintrustLoadFunctionPointers`, `WintrustGetRegPolicyFlags`, `WintrustSetRegPolicyFlags`; dummy GUID/providers for negative and partial registration cases.
- **Dependencies:** `wintrust.dll` dynamic proc resolution; registry APIs (`RegOpenKeyExA`, `RegQueryValueExA`) under HKCU Software Publishing key.
- **Integration role:** Confirms provider registration contracts and policy flag persistence/roundtrip.
- **Risks:** Cross-version `GetLastError` variance is explicit; registry writes are stateful (test restores original flags but still touches user profile state).
- **Study notes:** Good reference for expected “succeeds but sets error” oddities in old WinTrust APIs.

## `sources/gaming/wine/dlls/wintrust/tests/softpub.c`
- **Purpose:** Validates softpub provider pipeline internals and high-level `WinVerifyTrust` behavior, including digest handling and multi-signature files.
- **Important symbols/config:** `SAFE_PROVIDER_FUNCTIONS` shim typedefs (calling-convention safety), provider-step tests (`pfnInitialize`, `pfnObjectTrust`, `pfnCertificateTrust`, chain helpers), crafted PE image `bin`, large signed fixtures (`SelfSignedFile32`, `SelfSignedFile64`, `self_signed_3certs`), `test_multiple_signatures`, `test_wintrust_digest`, `test_get_known_usages`.
- **Dependencies:** `wintrust.dll`, `crypt32.dll` (`CryptSIPCreateIndirectData`, `CertFreeCertificateChain`), certificate store/chain APIs, PE/SIP structures.
- **Integration role:** Bridges low-level provider callbacks with externally visible trust-verification outcomes (including hash-only mode, signature indexing, and SIP indirect-data generation).
- **Risks:** Very fixture-heavy and version-sensitive (`todo_wine`, `broken`); subtle crashes if provider structures are partially initialized; large embedded blobs are hard to maintain.
- **Study notes:** Central file for understanding Wine’s trust decision flow: provider initialization → object/SIP resolution → cert chain evaluation → WinVerifyTrust status mapping.

