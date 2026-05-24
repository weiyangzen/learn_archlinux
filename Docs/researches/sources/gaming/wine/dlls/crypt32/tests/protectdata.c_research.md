# Research: sources/gaming/wine/dlls/crypt32/tests/protectdata.c

Source group: `group-018574-eba438a57df0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/gaming/wine/dlls/crypt32/tests/msg.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/crypt32/tests/msg.c)
- **Purpose:** Exhaustive behavioral regression suite for `CryptMsg*` APIs across message classes (`DATA`, `HASHED`, `SIGNED`, `ENVELOPED`) and decode/control paths.
- **Important symbols/config:** `test_*` blocks by lifecycle (`open`, `update`, `get_param`, `encoding`, `control`); helpers `check_param`, `check_updates`, `compare_signer_info`, `compare_cms_signer_info`; CMS macros enabled before `wincrypt.h`; many fixed ASN.1 fixtures and expected byte streams.
- **Dependencies:** CryptoAPI (`CryptMsg*`, `CryptAcquireContext*`, `CryptImportKey`, cert/CRL APIs), CNG (`CryptImportPublicKeyInfoEx2`, `BCryptDestroyKey`), Wine test harness (`ok`, `todo_wine`).
- **Integration role:** Acts as compatibility spec for Wine’s `crypt32` implementation, including Windows-version quirks and edge/error semantics.
- **Risks:** Highly brittle to provider behavior/version differences (many alternate expected errors, `todo_wine`), relies on static key material/ASN.1 blobs, exercises crash-prone paths (documented but guarded), and manipulates CSP key containers.
- **Study notes:** Track by API phase first (`Open->Update->GetParam->Control`) and by message type second; detached/streaming behavior and signer-version/CMS transitions are key complexity hotspots.

## [sources/gaming/wine/dlls/crypt32/tests/object.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/crypt32/tests/object.c)
- **Purpose:** Tests `CryptQueryObject` content/format detection for raw certs, PKCS#7 signed blobs, Base64 variants, and embedded PE signature blobs.
- **Important symbols/config:** `bigCert`, Base64 narrow/wide fixtures, `signedWithCertWithValidPubKeyContent*`, large `signed_pe_blob`; `content_type` assertion to `CERT_QUERY_CONTENT_PKCS7_SIGNED_EMBED`.
- **Dependencies:** `CryptQueryObject`, blob/file query modes, environment variable manipulation (`TMP`) for temp extraction behavior.
- **Integration role:** Verifies object-sniffing logic used by higher-level signature/certificate flows.
- **Risks:** Behavior depends on format parser paths and temp-directory validity; very large static PE fixture is maintenance-heavy.
- **Study notes:** The wide-base64 cert case intentionally fails while wide-base64 signed-message case succeeds; this is an important nuance.

## [sources/gaming/wine/dlls/crypt32/tests/oid.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/crypt32/tests/oid.c)
- **Purpose:** Validates OID/AlgID mapping, OID function sets, dynamic function-address install/retrieval, and OID registration APIs.
- **Important symbols/config:** Mapping tables `oidToAlgID` / `algIDToOID`; callback `funky`; OID registry tests around `CryptRegisterOIDFunction`, `CryptRegisterDefaultOIDFunction`, `CryptRegisterOIDInfo`; extra OID info fields (CNG/ECC checks).
- **Dependencies:** Crypto OID APIs + Windows Registry (`winreg.h`, HKLM paths), admin rights for registration paths.
- **Integration role:** Covers crypt32’s extensibility/discovery layer that links encoders/decoders/providers to OIDs and algorithms.
- **Risks:** Registry-mutating tests are privilege-sensitive and version-sensitive; partial cleanup of created keys is necessary and imperfect.
- **Study notes:** Distinguishes legacy CAPI alg IDs vs CNG-only metadata (`CALG_OID_INFO_CNG_ONLY`, ECC parameters flags).

## [sources/gaming/wine/dlls/crypt32/tests/protectdata.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/crypt32/tests/protectdata.c)
- **Purpose:** Functional/error-path tests for DPAPI wrappers `CryptProtectData` / `CryptUnprotectData`.
- **Important symbols/config:** Global test vectors (`secret`, `secret2`, `key`) and stored blobs (`cipher`, `cipher_entropy`, `cipher_no_desc`); roundtrip helper `test_simpleroundtrip`.
- **Dependencies:** DPAPI functions and `LocalFree` ownership discipline.
- **Integration role:** Basic contract coverage for encryption/decryption with and without entropy and description fields.
- **Risks:** Environment-specific DPAPI behavior can differ outside normal user contexts; tests rely on exact error codes for invalid input.
- **Study notes:** Mixes null-terminated payload checks (`+1` length) with raw-length roundtrip checks (`strlen`), so both conventions are intentionally exercised.

## [sources/gaming/wine/dlls/crypt32/tests/sip.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/crypt32/tests/sip.c)
- **Purpose:** Tests Subject Interface Package APIs: provider add/remove, subject GUID detection, and SIP dispatch loading.
- **Important symbols/config:** GUID fixtures (`unknown`, `unknown2`, `unknown3`, CAB GUID), `SIP_DISPATCH_INFO`, exported crypt32 wrapper pointers, CAB sample bytes for format detection.
- **Dependencies:** `mssip.h` APIs (`CryptSIP*`), filesystem probes (`regedit.exe`, temp files), registry writes for provider registration.
- **Integration role:** Ensures crypt32 can locate SIP handlers and route operations correctly for signed file types.
- **Risks:** Admin rights required for provider registry mutation; test order matters due SIP DLL caching (explicitly documented in file); OS-dependent subject GUID behavior.
- **Study notes:** `CryptSIPLoad` returns crypt32 trampoline functions (not direct provider entrypoints), and reserved parameter validation (`must be 0`) is explicitly asserted.

