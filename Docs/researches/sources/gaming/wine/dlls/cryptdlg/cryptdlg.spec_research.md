# Research: sources/gaming/wine/dlls/cryptdlg/cryptdlg.spec

Source group: `group-018577-2e9dc30abab2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/cryptdlg/Makefile.in`
- **Purpose:** Build recipe for `cryptdlg.dll` in Wine.
- **Important config/symbols:** `MODULE=cryptdlg.dll`, `SOURCES=cryptdlg.rc main.c`, `EXTRADEFS=-D_CRYPTDLG_`, `EXTRADLLFLAGS=-Wb,--prefer-native`.
- **Dependencies:** Links against `cryptui`, `crypt32`, `wintrust`, `user32`, `advapi32`.
- **Integration role:** Declares this DLL as a crypto-dialog/trust-policy component with both UI (`cryptui/user32`) and trust-chain backend (`crypt32/wintrust`).
- **Risks:** `--prefer-native` can bias runtime behavior toward native DLL availability, potentially masking Wine implementation gaps during mixed environments.
- **Study notes:** Dependency list is a quick map of functional surface: cert parsing/chain (`crypt32`), trust provider pipeline (`wintrust`), cert UI display (`cryptui`).

### `sources/gaming/wine/dlls/cryptdlg/cryptdlg.rc`
- **Purpose:** Resource string table for certificate policy/qualifier formatting text.
- **Important symbols/config:** `LANGUAGE LANG_ENGLISH, SUBLANG_DEFAULT`; string IDs like `IDS_CERT_POLICY`, `IDS_CPS`, `IDS_USER_NOTICE`.
- **Dependencies:** Includes `cryptres.h` for ID constants.
- **Integration role:** Provides localized/static labels consumed by formatting logic (notably policy extension rendering in `FormatVerisignExtension` and helpers).
- **Risks:** English-only resource here; behavior is correct but localization coverage depends on external `.po` workflow (`#pragma makedep po`).
- **Study notes:** `#msgctxt#...#CPS` indicates translation-context handling for ambiguous “CPS” text.

### `sources/gaming/wine/dlls/cryptdlg/cryptdlg.spec`
- **Purpose:** Export definition and calling conventions for DLL entry points.
- **Important symbols/config:** Mix of `stdcall` implemented exports and `stub` placeholders; private COM-style registration exports (`DllRegisterServer`, `DllUnregisterServer`).
- **Dependencies:** Contract with callers expecting CRYPTDLG API symbols by ordinal/name.
- **Integration role:** Defines what Wine exposes to Win32 consumers and trust/OID registration flows.
- **Risks:** Multiple stubs (`CertConfigureTrust*`, encode/decode helpers, selection APIs, etc.) mean feature holes despite exported surface; callers may get runtime failures.
- **Study notes:** Implemented core path appears to be trust final policy, cert property viewing, and policy extension formatting.

### `sources/gaming/wine/dlls/cryptdlg/cryptres.h`
- **Purpose:** Resource ID definitions shared between C code and `.rc`.
- **Important symbols/config:** `IDS_*` constants 100–110.
- **Dependencies:** Includes `windef.h`; consumed by `cryptdlg.rc` and `main.c` `LoadStringW` calls.
- **Integration role:** Stable binding between numeric resources and runtime lookup.
- **Risks:** ID drift would silently break label loading/format output quality.
- **Study notes:** Small but critical for string-driven output formatting paths.

### `sources/gaming/wine/dlls/cryptdlg/main.c`
- **Purpose:** Main implementation of trust-policy callbacks, cert property dialog bridge, OID formatter/registration logic.
- **Important symbols/configuration:**
- `DllMain` stores `hInstance` for resource loading.
- `GetFriendlyNameOfCertA/W` wrappers to `CertGetNameString*`.
- Trust provider callbacks: `CertTrustInit`, `CertTrustFinalPolicy`, partial `CertTrustCertPolicy`/`CertTrustCleanup` (`FIXME`/`E_NOTIMPL`).
- Chain/verification helpers: `CRYPTDLG_CheckOnlineCRL`, `CRYPTDLG_IsCertAllowed`, `CRYPTDLG_MakeEngine`, `CRYPTDLG_CopyChain`.
- UI bridge: `CertViewPropertiesA/W` via `WinVerifyTrust` state and `CryptUIDlgViewCertificateW`.
- Formatters: `FormatVerisignExtension` plus helper formatters for CPS/user-notice/hex.
- Registration: `DllRegisterServer`/`DllUnregisterServer` map action IDs and OID encode/decode/format handlers.
- **Dependencies:** Heavy use of `crypt32`, `wintrust`, `cryptui`, registry APIs (`advapi32`), and Win32 string/memory routines.
- **Integration role:** Acts as the glue between WinVerifyTrust certificate action, certificate chain evaluation, and human-readable cert policy display.
- **Risks:**
- Trust pipeline is incomplete (`CertTrustCertPolicy` always `FALSE`, cleanup unimplemented), so behavior may diverge from native in policy evaluation.
- `CertTrustFinalPolicy` returns `S_OK` even on internal failure (sets `dwFinalError`), requiring callers to inspect final error correctly.
- Registry flag magic value (`0x00010000`) is undocumented in headers; fragile if assumptions differ.
- Formatting code is complex and manual size-accounting heavy; prone to boundary/encoding edge cases.
- **Study notes:**
- `CRYPTDLG_GetVerifyData` enforces `WTD_CHOICE_BLOB` + exact struct size, so caller data shape is strict.
- Chain engine creation supports caller-supplied root/trust/additional stores, enabling custom trust contexts.
- Policy formatter maps known qualifier OIDs to friendly labels and falls back to raw hex for unknown qualifier payloads.

