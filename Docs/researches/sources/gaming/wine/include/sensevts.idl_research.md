# Research: sources/gaming/wine/include/sensevts.idl

Source group: `group-019949-84aa2cb55674`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/sapi.idl`
- **Purpose:** Core SAPI 5.4 COM contract for Wine: low-level speech recognition, grammar, audio, token registry, and voice interfaces.
- **Important symbols/config:** Large enum/struct surface (`SPEVENT`, `SPPHRASE*`, `SPRECO*`, `SPVOICESTATUS`, `SPSTREAMFORMAT`, `SPEAKFLAGS`), COM interfaces (`ISpRecognizer`, `ISpRecoContext`, `ISpVoice`, `ISpStream`, etc.), and `SpeechLib` coclasses (`SpVoice`, `SpStream`, `SpObjectToken`, etc.).
- **Dependencies:** `oaidl.idl`, `ocidl.idl`, `mmsystem.h` (`WAVEFORMATEX`), COM base types, and automation layer include via `#include "sapiaut.idl"` inside `library SpeechLib`.
- **Integration role:** Canonical ABI source for `sapi`/`sapi`-adjacent DLLs and typelibs; automation and native-style interfaces are bridged through the same type system.
- **Risks/study notes:** Many `[local]` methods (not proxy/stub marshaled), heavy bitmask/enums require exact numeric parity with Windows; naming quirks (e.g., enum typedef aliasing) are compatibility-sensitive and should not be “cleaned up” casually.

### `sources/gaming/wine/include/sapiaut.idl`
- **Purpose:** Automation (`IDispatch`/dual) SAPI layer for scripting clients (VB/VBA/COM automation).
- **Important symbols/config:** `ISpeech*` interfaces, large `DISPID_*` enums, automation-friendly enums mapping to core SAPI constants (`SpeechVoiceSpeakFlags -> SPEAKFLAGS`, etc.), many `defaultvalue(...)` optional params.
- **Dependencies:** Imports COM IDLs and relies on constants/types defined in `sapi.idl`; included by `sapi.idl` in `SpeechLib`.
- **Integration role:** High-level programmable facade over low-level `ISp*` interfaces, preserving Windows COM automation behavior/signatures.
- **Risks/study notes:** DISPIDs and parameter defaults are wire-compat critical; several historical spellings/typos (e.g., “Syncronous”, “Pronounciation”) are intentional compatibility artifacts.

### `sources/gaming/wine/include/sapiddk.idl`
- **Purpose:** SAPI DDK contract for engine providers (especially TTS engines and token enumerator builders).
- **Important symbols/config:** `ISpObjectTokenEnumBuilder`, `ISpTTSEngineSite`, `ISpTTSEngine`, `SPVTEXTFRAG`, control enums (`SPVSKIPTYPE`, `SPVESACTIONS`), `SpeechDDKLib` coclasses (`SpDataKey`, `SpObjectTokenEnum`).
- **Dependencies:** `sapi.idl` plus COM/OLE IDLs.
- **Integration role:** Extension surface for pluggable speech engines and token management implementation side.
- **Risks/study notes:** Engine-site callback sequencing (`GetActions`, `Write`, `CompleteSkip`) is behavior-sensitive; local interfaces imply in-proc assumptions.

### `sources/gaming/wine/include/scarderr.h`
- **Purpose:** Smart card (`winscard`) HRESULT/DWORD error/warning code definitions.
- **Important symbols/config:** `SCARD_*` success/error/warning constants, `FACILITY_SCARD`, guarded by `#ifndef SCARD_S_SUCCESS`.
- **Dependencies:** Expects base Windows types/macros (`DWORD`, `NO_ERROR`, `NTSTATUS`).
- **Integration role:** Shared constant source for smart-card API return handling across modules.
- **Risks/study notes:** Header comment warns inclusion order with `winerror.h` can suppress these definitions; callers must not assume both sources define identical symbols simultaneously.

### `sources/gaming/wine/include/schannel.h`
- **Purpose:** Schannel/SSPI TLS package names, protocol flags, credential and context structures.
- **Important symbols/config:** Package name macros (`UNISP_NAME`, `SCHANNEL_NAME`), protocol bitmasks (`SP_PROT_TLS1_3_*`, DTLS/TLS aggregates), credential structs (`SCHANNEL_CRED`, optional `SCH_CREDENTIALS` under `SCHANNEL_USE_BLACKLISTS`), connection/cipher context structs.
- **Dependencies:** `minschannel.h`, `wincrypt.h`.
- **Integration role:** Primary public header for Schannel consumers via SSPI-style credential/context exchange.
- **Risks/study notes:** Bitmask correctness is critical; alias macros and legacy protocol flags are easy regression points. Conditional `SCHANNEL_USE_BLACKLISTS` changes ABI surface.

### `sources/gaming/wine/include/schemadef.h`
- **Purpose:** Macro DSL for generating theme schema enums/properties.
- **Important symbols/config:** `BEGIN_TM_*`, `TM_*`, `END_TM_*` macros that expand to enum declarations and values.
- **Dependencies:** None beyond C preprocessor.
- **Integration role:** Build-time helper for schema definition files to emit consistent enum symbols.
- **Risks/study notes:** Pure macro layer; misuse can create odd enum scopes/names. No type safety beyond preprocessor expansion.

### `sources/gaming/wine/include/schnlsp.h`
- **Purpose:** Thin compatibility wrapper around `schannel.h`.
- **Important symbols/config:** Include guard and single include.
- **Dependencies:** `schannel.h`.
- **Integration role:** Alternate include name expected by some codebases/SDK variants.
- **Risks/study notes:** No independent API; any schannel changes transitively affect this header.

### `sources/gaming/wine/include/sddl.h`
- **Purpose:** SDDL constants and conversion API declarations for SID/security descriptor string translation.
- **Important symbols/config:** Revision constants, SDDL tokens/separators (`SDDL_OWNER`, `SDDL_SEPERATOR`, etc.), A/W APIs (`ConvertSidToStringSid*`, `ConvertStringSecurityDescriptor*`).
- **Dependencies:** Security types (`PSID`, `PSECURITY_DESCRIPTOR`, `SECURITY_INFORMATION`), Winelib A/W macro conventions.
- **Integration role:** Public conversion interface between binary security descriptors and textual SDDL.
- **Risks/study notes:** Misspellings like `SEPERATOR`/`DELIMINATOR` intentionally mirror Windows headers; must preserve for source compatibility.

### `sources/gaming/wine/include/sdkddkver.h`
- **Purpose:** Windows target-version macro map (`NTDDI_*`, `_WIN32_WINNT_*`) and derivation helpers.
- **Important symbols/config:** Version constants from Win2K through Win10 releases, `NTDDI_VERSION_FROM_WIN32_WINNT`, conditional `NTDDI_VERSION` derivation.
- **Dependencies:** Preprocessor only.
- **Integration role:** Central compile-time feature gating/version targeting.
- **Risks/study notes:** Missing newer Windows constants can gate features unintentionally; aliases must remain numerically exact to avoid subtle build-logic drift.

### `sources/gaming/wine/include/secext.h`
- **Purpose:** Extended account/computer naming API declarations.
- **Important symbols/config:** `EXTENDED_NAME_FORMAT` enum and `GetComputerObjectName*`, `GetUserNameEx*`, `TranslateName*`.
- **Dependencies:** Security/account name types and Winelib A/W macros.
- **Integration role:** SSPI/security-adjacent identity formatting helpers.
- **Risks/study notes:** Caller buffer-size semantics (`PULONG`) are typical Win32 in/out patterns and easy misuse point.

### `sources/gaming/wine/include/security.h`
- **Purpose:** Aggregator header for SSPI/security naming with Negotiate package name constants.
- **Important symbols/config:** `NEGOSSP_NAME_A/W`, inclusion of `sspi.h`, conditional `secext.h` when `SECURITY_WIN32` or `SECURITY_KERNEL`.
- **Dependencies:** `sspi.h`, optionally `secext.h`.
- **Integration role:** Common top-level include for auth/security package consumers.
- **Risks/study notes:** Conditional include behavior can change visible API surface depending on compile defines.

### `sources/gaming/wine/include/sensapi.h`
- **Purpose:** SENS network reachability/status API declarations.
- **Important symbols/config:** `NETWORK_ALIVE_*` flags, `QOCINFO`, `IsDestinationReachable*`, `IsNetworkAlive`.
- **Dependencies:** Basic Win32 networking/system types.
- **Integration role:** Legacy connectivity checks used by applications/services.
- **Risks/study notes:** Semantics are coarse and legacy; flags may not represent modern network stack realities.

### `sources/gaming/wine/include/sensevts.idl`
- **Purpose:** COM event interfaces for System Event Notification Service (network, power, logon/session events).
- **Important symbols/config:** `SensEvents` library, `ISensNetwork`, `ISensOnNow`, `ISensLogon`, `ISensLogon2`, `SENS_QOCINFO`.
- **Dependencies:** `wtypes.idl`, `oaidl.idl`, `IDispatch`.
- **Integration role:** Event sink contracts for components subscribing to SENS notifications.
- **Risks/study notes:** Event method signatures must remain exact for COM connection-point compatibility; session-aware vs non-session interfaces are distinct.

### `sources/gaming/wine/include/servprov.idl`
- **Purpose:** Defines `IServiceProvider` COM interface.
- **Important symbols/config:** `QueryService` `[local]` + `RemoteQueryService` `[call_as]` marshaled form; `LPSERVICEPROVIDER` typedef.
- **Dependencies:** `objidl.idl`, `IUnknown`, GUID/RIID types.
- **Integration role:** Cross-component service discovery primitive used by many COM subsystems (including speech resource manager in this group).
- **Risks/study notes:** Local/remote dual-method pattern is marshaling-sensitive; wrong proxy behavior breaks service resolution.

### `sources/gaming/wine/include/sesprp.idl`
- **Purpose:** OLE DB `ISessionProperties` interface definition with RPC forms.
- **Important symbols/config:** `GetProperties`/`SetProperties` and `Remote*` versions with `DBPROPIDSET`, `DBPROPSET`, `DBPROPSTATUS`, `IErrorInfo`.
- **Dependencies:** OLE DB property types and COM base interfaces.
- **Integration role:** Session-level property negotiation for DB providers/consumers.
- **Risks/study notes:** Complex array sizing attributes (`size_is`, `in,out`) are high-risk for marshaling or memory ownership bugs.

### `sources/gaming/wine/include/setupapi.h`
- **Purpose:** Very large SetupAPI public header for INF parsing, device installation, driver selection, file queues, and class installer operations.
- **Important symbols/config:** Core handles (`HINF`, `HDEVINFO`, `HSPFILEQ`), many structs (`SP_DEVINFO_DATA`, `SP_DEVINSTALL_PARAMS_*`, `SP_DRVINFO_*`, etc.), extensive flags/error codes (`DIF_*`, `DI_*`, `SP_COPY_*`, `SPFILENOTIFY_*`), and broad A/W function prototypes.
- **Dependencies:** `commctrl.h`, `devpropdef.h`, many Win32 types, Winelib A/W mapping macros, architecture-dependent packing.
- **Integration role:** Foundation header for Plug-and-Play/device installer behavior in user-mode setup flows.
- **Risks/study notes:** Extremely high compatibility surface; small macro/name mismatches can break builds or ABI. Watch for legacy quirks/typos in macro mappings and duplicated constants.

### `sources/gaming/wine/include/sfc.h`
- **Purpose:** System File Checker / Windows File Protection API declarations.
- **Important symbols/config:** `PROTECTED_FILE_DATA`, `SfcGetNextProtectedFile`, `SfcIsFileProtected`, `SfcIsKeyProtected`, `SfpVerifyFile`.
- **Dependencies:** Registry and filesystem/security handle types.
- **Integration role:** Exposes protected-file query/verification interface.
- **Risks/study notes:** Mostly declaration-only surface; runtime behavior depends heavily on underlying policy implementation, often stubbed/partial in compatibility layers.

### `sources/gaming/wine/include/shcore.h`
- **Purpose:** Minimal SHCore surface included here for stream adaptation helper.
- **Important symbols/config:** `BSOS_OPTIONS`, `CreateRandomAccessStreamOverStream`.
- **Dependencies:** `objidl.h` (`IStream`, `REFIID`).
- **Integration role:** Bridges classic COM `IStream` to random-access stream abstractions used by newer APIs/components.
- **Risks/study notes:** Small API footprint but COM `riid`/`ppv` contract must be exact; option behavior (`BSOS_PREFERDESTINATIONSTREAM`) may affect wrapper semantics.

