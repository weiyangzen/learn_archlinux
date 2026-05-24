# Research: sources/gaming/wine/include/commoncontrols.idl

Source group: `group-019916-9d5b4236b58c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/include/commdlg.h`
- **Purpose:** Wine’s Win32 Common Dialog API surface (Open/Save, Color, Find/Replace, Font, Print, Page Setup), with A/W variants, flags, message constants, callback typedefs, and function prototypes.
- **Key symbols/config:** `OPENFILENAME[A/W]`, `CHOOSECOLOR[A/W]`, `FINDREPLACE[A/W]`, `CHOOSEFONT[A/W]`, `PRINTDLG[A/W]`, `PRINTDLGEX[A/W]`, `PAGESETUPDLG[A/W]`; flags like `OFN_*`, `CF_*`, `FR_*`, `PD_*`, `PSD_*`; notification/message ranges `CDN_*`, `CDM_*`.
- **Dependencies:** `prsht.h`, Win32 base types/macros (`HWND`, `HINSTANCE`, `WINELIB_NAME_AW`, `DECL_WINELIB_TYPE_AW`, message APIs).
- **Integration role:** Central compatibility header consumed by apps and Wine DLLs implementing `comdlg32`; ABI-sensitive struct layouts and constants must match Windows.
- **Risks:** Duplicate macro blocks for `CommDlg_OpenSave_*` appear repeated; strict packing on non-64-bit and placeholder alignment members (`___MISSING_ALIGNMENT__`) indicate ABI fragility; intentional legacy typo (`CHOOSECOLOR.hInstance` as `HWND`) must not be “fixed.”
- **Study notes:** Validate against current Windows SDK when touching struct fields/flags; changes here can silently break binary interop across many dialogs.

## FILE: `sources/gaming/wine/include/common.ver`
- **Purpose:** Shared version-resource template for Wine binaries (`VS_VERSION_INFO` block generation).
- **Key symbols/config:** Defaulting for `VER_LEGALCOPYRIGHT_STR`, `VER_FILEVERSION(_STR)`, `VER_ORIGINALFILENAME_STR`; language/translation selection via `_WIN32` and `VER_LANGNEUTRAL`.
- **Dependencies:** `verrsrc.h`, `ntverp.h`, resource compiler preprocessing.
- **Integration role:** Included by `.rc` resources to normalize file/product metadata across modules.
- **Risks:** Incorrect macro definitions upstream yield wrong version info strings/locale metadata in produced binaries.
- **Study notes:** Track with release/versioning policy; verify locale constants (`0409/04B0/04E4`) for expected codepage behavior.

## FILE: `sources/gaming/wine/include/commoncontrols.idl`
- **Purpose:** IDL definition for Common Controls v6 COM imagelist interfaces and coclass.
- **Key symbols/config:** `IImageList`, `IImageList2`, `IMAGELISTSTATS`, `ImageList_CoCreateInstance`, CLSIDs/IIDs.
- **Dependencies:** `oaidl.idl`, `ocidl.idl`; C-side type assumptions mirrored via `cpp_quote` guard stubs.
- **Integration role:** Drives proxy/stub/type library generation for COM imagelist interactions in shell/UI components.
- **Risks:** Divergence between IDL-declared structs and C headers (`commctrl.h`) can break marshaling/ABI; `local` interfaces limit remote COM use intentionally.
- **Study notes:** Compare method order/signatures with Microsoft definitions before extending; COM vtable stability is critical.

## FILE: `sources/gaming/wine/include/compobj.h`
- **Purpose:** Compatibility alias header mapping legacy `compobj.h` include to `objbase.h`.
- **Key symbols/config:** Only include guard and `#include <objbase.h>`.
- **Dependencies:** `objbase.h`.
- **Integration role:** Preserves source compatibility for code including old COM header names.
- **Risks:** Minimal; accidental additions would create duplicate-definition hazards.
- **Study notes:** Treat as shim-only file.

## FILE: `sources/gaming/wine/include/compressapi.h`
- **Purpose:** Win32 Compression API declarations (compressor/decompressor handles, create/use/close functions).
- **Key symbols/config:** `COMPRESSOR_HANDLE`, `DECOMPRESSOR_HANDLE`, `COMPRESS_ALLOCATION_ROUTINES`, algorithms `COMPRESS_ALGORITHM_*`, APIs `CreateCompressor`, `Compress`, `CreateDecompressor`, `Decompress`.
- **Dependencies:** `windef.h` for base types/calling conventions.
- **Integration role:** Exposes kernel32-style compression API for apps and Wine implementation layers.
- **Risks:** Algorithm enum mismatches or allocation callback contract errors can cause interoperability/memory bugs.
- **Study notes:** Check runtime behavior parity (buffer sizing and error codes), not just prototypes.

## FILE: `sources/gaming/wine/include/comsvcs.idl`
- **Purpose:** COM+ Services IDL for resource dispenser and shared property manager interfaces/coclasses.
- **Key symbols/config:** `IHolder`, `IDispenserDriver`, `IDispenserManager`, `ISharedProperty*` interfaces; coclasses `DispenserManager`, `SharedPropertyGroupManager`.
- **Dependencies:** `unknwn.idl`, `objidl.idl`, `oaidl.idl`, `stdole2.tlb`.
- **Integration role:** Defines automation/COM contracts used by legacy COM+ transaction/resource-management clients.
- **Risks:** Threading model and `local` interface semantics affect behavior; automation dispatch IDs must stay stable.
- **Study notes:** Confirm CLSIDs/progids and dispids against Windows docs/tests when implementing missing methods.

## FILE: `sources/gaming/wine/include/concurrencysal.h`
- **Purpose:** Stub SAL annotations for concurrency/lock analysis (mingw-w64 compatibility).
- **Key symbols/config:** Many `_Acquires_*`, `_Requires_*`, `_Guarded_by_` macros defined empty.
- **Dependencies:** None significant; pure macro header.
- **Integration role:** Lets code using MSVC SAL compile without static-analysis infrastructure.
- **Risks:** No runtime/static guarantees; annotations are documentation only in this environment.
- **Study notes:** Don’t expect these macros to enforce locking correctness in Wine builds.

## FILE: `sources/gaming/wine/include/config.h.in`
- **Purpose:** Autoconf template for generated `config.h` feature-test and platform capability macros.
- **Key symbols/config:** Large `HAVE_*`, `SONAME_*`, `_FILE_OFFSET_BITS`, `_TIME_BITS`, package metadata placeholders.
- **Dependencies:** `configure.ac`/autotools generation pipeline.
- **Integration role:** Core portability switchboard controlling conditional compilation across Wine subsystems.
- **Risks:** Stale or inconsistent configure checks can enable wrong code paths; ABI-impacting macros (`_TIME_BITS`, `_FILE_OFFSET_BITS`) are high risk.
- **Study notes:** Treat as generated-template source of truth; runtime defects can stem from misdetected host features.

## FILE: `sources/gaming/wine/include/consoleapi.h`
- **Purpose:** Console API declarations and mode/control constants, including pseudoconsole support.
- **Key symbols/config:** `ENABLE_*` input/output flags, `PHANDLER_ROUTINE`, `CONSOLE_READCONSOLE_CONTROL`, APIs like `AllocConsole`, `ReadConsole*`, `CreatePseudoConsole`, `ResizePseudoConsole`.
- **Dependencies:** `wincontypes.h`; Win32 base macros/types.
- **Integration role:** Public API contract for console-hosted apps and conhost emulation layers.
- **Risks:** Incorrect mode bit handling breaks terminal behavior; pseudoconsole APIs require careful handle lifecycle (`ClosePseudoConsole`).
- **Study notes:** Validate VT mode interactions (`ENABLE_VIRTUAL_TERMINAL_*`) against modern terminal expectations.

## FILE: `sources/gaming/wine/include/control.idl`
- **Purpose:** DirectShow/Quartz type library definitions for core media-control automation interfaces.
- **Key symbols/config:** `IMediaControl`, `IBasicAudio`, `IVideoWindow`, `IBasicVideo(2)`, `IMediaEvent(Ex)`, `IMediaPosition`; typedefs `REFTIME`, `OAHWND`, `OAEVENT`.
- **Dependencies:** `oaidl.idl`, `stdole2.tlb`.
- **Integration role:** COM automation surface used by legacy multimedia apps/scripts.
- **Risks:** `dual`/`oleautomation` signatures must remain exact; property/method DISPIDs implicit ordering matters for automation clients.
- **Study notes:** Behavior parity depends on underlying Quartz implementation, but IDL stability is prerequisite.

## FILE: `sources/gaming/wine/include/cor.idl`
- **Purpose:** .NET metadata dispenser COM interface definitions and related CLR entrypoint declarations.
- **Key symbols/config:** `IMetaDataDispenser`, `IMetaDataDispenserEx`, CLSIDs for metadata dispensers, `_Cor*` startup helpers in `cpp_quote`.
- **Dependencies:** `propidl.idl`, plus C headers via `cpp_quote` (`ole2.h`, `corerror.h`, `corhdr.h`).
- **Integration role:** Enables CLR metadata readers/writers and hosting components to discover/open scopes.
- **Risks:** `local` interface-only declarations mean marshaling assumptions; metadata constants block guarded by `_DEFINE_META_DATA_META_CONSTANTS` can conflict if duplicated.
- **Study notes:** Cross-check token/type constants with `corhdr.h` whenever modifying metadata tooling.

## FILE: `sources/gaming/wine/include/cordebug.idl`
- **Purpose:** Large COM contract for CLR debugging APIs (`ICorDebug*`) including process/thread/control, stepping, eval, EnC, callbacks.
- **Key symbols/config:** Core interfaces `ICorDebug`, `ICorDebugProcess`, `ICorDebugThread`, `ICorDebugManagedCallback(2)`, enums for step reasons, register sets, exception callbacks, many collection enums.
- **Dependencies:** `unknwn.idl`, `objidl.idl`; relies on metadata types noted from `corhdr.idl`/headers via stubs.
- **Integration role:** Required for managed debugger interop and tooling compatibility.
- **Risks:** Extremely ABI-sensitive vtable order/types; architecture register enum multiplexing (x86/amd64/ia64) can cause confusion if mishandled.
- **Study notes:** Treat as spec-level file; any method reorder/signature drift is a breaking change.

## FILE: `sources/gaming/wine/include/corerror.h`
- **Purpose:** .NET/CLR HRESULT catalog and helper macros for facility `FACILITY_URT`.
- **Key symbols/config:** `SMAKEHR/EMAKEHR`, aliases (`COR_E_*`), extensive groups (`CORDBG_*`, `CORPROF_*`, `META_*`, `VER_*`, etc.).
- **Dependencies:** `winerror.h`.
- **Integration role:** Shared error-code vocabulary across CLR, metadata, profiler, debugger, and verification layers.
- **Risks:** Typos/value mismatches break error handling parity; duplicate/overlapping defines are historically possible.
- **Study notes:** Prefer numeric parity checks with official headers/tests when auditing failures.

## FILE: `sources/gaming/wine/include/corhdr.h`
- **Purpose:** CLR metadata/token/type core definitions (token kinds, element types, attributes, helper macros).
- **Key symbols/config:** `CorTokenType`, `CorElementType`, token helpers (`RidFromToken`, `TypeFromToken`), metadata typedefs (`mdToken`, `mdMethodDef`, etc.), attribute enums (`CorTypeAttr`, `CorMethodAttr`, `CorFieldAttr`).
- **Dependencies:** Win32 base types (assumed via inclusion chain), WCHAR helper literals.
- **Integration role:** Foundation header for metadata parsing/emission and many CLR-facing IDLs/APIs.
- **Risks:** Bitmask or enum errors cascade widely; string constants for enum ctor field names must match runtime conventions.
- **Study notes:** Keep synchronized with ECMA/.NET metadata semantics before altering flags.

## FILE: `sources/gaming/wine/include/corsym.idl`
- **Purpose:** COM interfaces for unmanaged symbol writer (PDB generation pipeline).
- **Key symbols/config:** `ISymUnmanagedDocumentWriter`, `ISymUnmanagedWriter` through `ISymUnmanagedWriter5`, `CLSID_CorSymWriter_SxS`.
- **Dependencies:** `unknwn.idl`, `objidl.idl`, `oaidl.idl`, metadata token types from `corhdr`.
- **Integration role:** Used by compilers/toolchains to emit debug symbol data and sequence points.
- **Risks:** Signature buffer parameters and token remap APIs are easy to misuse; versioned interface inheritance must remain strict.
- **Study notes:** Confirm compatibility with managed toolchains expecting exact CorSym COM contracts.

## FILE: `sources/gaming/wine/include/cpl.h`
- **Purpose:** Control Panel applet ABI definitions (`.cpl` entrypoint and message protocol).
- **Key symbols/config:** `APPLET_PROC`, `CPLINFO`, `NEWCPLINFO[A/W]`, message IDs `CPL_INIT`…`CPL_SETUP`, launch messages `WM_CPL_*`.
- **Dependencies:** Win32 types/messages; packed struct layout (`#pragma pack(push,1)`).
- **Integration role:** Enables Control Panel host to enumerate and invoke third-party applets.
- **Risks:** Packing/alignment mismatch breaks host-applet communication.
- **Study notes:** Message sequencing (`CPL_INIT`→`CPL_GETCOUNT`→`CPL_INQUIRE`/`CPL_NEWINQUIRE`) is behavior-critical.

## FILE: `sources/gaming/wine/include/crtrow.idl`
- **Purpose:** OLE DB `ICreateRow` interface for URL-based row object creation.
- **Key symbols/config:** `CreateRow` local method and `[call_as] RemoteCreateRow` remoting shape.
- **Dependencies:** OLE DB-related types (`DBBINDURLFLAG`, `DBIMPLICITSESSION`, `DBBINDURLSTATUS`, `IAuthenticate`) expected from broader IDL environment.
- **Integration role:** Data-access provider interoperability, especially moniker/URL binding flows.
- **Risks:** Remote/local signature divergence can cause marshaling bugs; many `[unique]` pointer parameters require strict null handling.
- **Study notes:** Check corresponding OLE DB headers/IDLs for complete type context when implementing.

## FILE: `sources/gaming/wine/include/cryptdlg.h`
- **Purpose:** Legacy Crypto dialog APIs for certificate selection/view/trust editing.
- **Key symbols/config:** `CERT_SELECT_STRUCT_[A/W]`, `CERT_VIEWPROPERTIES_STRUCT_[A/W]`, trust/validity flags, `CERT_VERIFY_CERTIFICATE_TRUST`, APIs like `CertSelectCertificate`, `CertViewProperties`, `CertModifyCertificatesToTrust`.
- **Dependencies:** `prsht.h` plus crypto types (`PCCERT_CONTEXT`, `HCERTSTORE`, `HCRYPTPROV`) from crypto headers.
- **Integration role:** UI-oriented cert management surface used by older Win32 security workflows.
- **Risks:** Noted comment about `PROPSHEETPAGE*` compatibility mismatch vs PSDK; trust flag semantics are subtle and security-sensitive.
- **Study notes:** Validate trust-chain behavior against `cryptui`/`wintrust` interactions, not just dialog rendering.

## FILE: `sources/gaming/wine/include/cryptuiapi.h`
- **Purpose:** Modern CryptoUI API declarations for certificate dialogs, sign/import/export wizards, signer views.
- **Key symbols/config:** `CryptUIDlgViewContext`, `CryptUIDlgViewCertificate[A/W]`, `CryptUIWizDigitalSign`, `CryptUIWizExport`, `CryptUIWizImport`, many `CRYPTUI_*` structs/flags.
- **Dependencies:** `wintrust.h`, `wincrypt.h`, `prsht.h`.
- **Integration role:** High-level certificate UX interface used by installers, sign tools, and admin workflows.
- **Risks:** Large union-heavy structs with size/version fields; wrong `dwSize` or union branch selection causes runtime failures.
- **Study notes:** Keep A/W parity and pack(8) assumptions aligned with Windows ABI.

## FILE: `sources/gaming/wine/include/cryptxml.h`
- **Purpose:** XML digital-signature API declarations (open/decode/verify and object model structs).
- **Key symbols/config:** `HCRYPTXML`, `CRYPT_XML_E_*` HRESULTs, transform/provider callback types, key info/reference/signature/doc context structs, APIs `CryptXmlOpenToDecode`, `CryptXmlVerifySignature`, status APIs.
- **Dependencies:** `wincrypt.h`, `bcrypt.h`, `ncrypt.h`.
- **Integration role:** Bridges XMLDSIG-style verification to CNG/Crypto APIs in Wine.
- **Risks:** Complex nested structs and ownership semantics; transform-chain extensibility and key parsing are attack surface areas.
- **Study notes:** Pay attention to flags like `CRYPT_XML_FLAG_DISABLE_EXTENSIONS` and status bits for secure default behavior.

## FILE: `sources/gaming/wine/include/ctfutb.idl`
- **Purpose:** Text Services Framework language bar interfaces and event/item management contracts.
- **Key symbols/config:** `TF_LANGBARITEMINFO`, `ITfLangBarItem`, `ITfLangBarItemMgr`, `ITfLangBarMgr`, `ITfLangBarEventSink`, enumeration interfaces.
- **Dependencies:** `oaidl.idl` (conditionally), TSF-related forward declarations.
- **Integration role:** Input method/language bar UI integration across threads and services.
- **Risks:** Cross-thread methods (`GetThread*`) and sink cookie lifecycle are easy sources of leaks/stale callbacks.
- **Study notes:** Validate item status/update propagation and GUID-based identity consistency.

## FILE: `sources/gaming/wine/include/ctxtcall.idl`
- **Purpose:** Defines `IContextCallback` COM interface for invoking callbacks in a COM context.
- **Key symbols/config:** `ComCallData`, `PFNCONTEXTCALL`, `IContextCallback::ContextCallback`.
- **Dependencies:** `wtypes.idl`, `objidl.idl`, `unknwn.idl`.
- **Integration role:** Supports COM apartment/context transitions used by runtime frameworks.
- **Risks:** Callback function pointer and user data must be trusted/validated by caller; wrong context usage can deadlock/reenter unexpectedly.
- **Study notes:** Review with COM context/marshaling code paths when diagnosing apartment-bound bugs.

## FILE: `sources/gaming/wine/include/custcntl.h`
- **Purpose:** Custom control metadata/style callback definitions (dialog editor/control customization style support).
- **Key symbols/config:** `CCSTYLE[A/W]`, `CCSTYLEFLAG[A/W]`, `CCINFO[A/W]`, callbacks `LPFNCCSTYLE*`, `LPFNCCSIZETOTEXT*`, `LPFNCCINFO*`, constants `CCHCC*`, `CCF_NOTEXT`.
- **Dependencies:** Win32 GUI types and Wine A/W helper macros.
- **Integration role:** Provides contract for describing custom controls and style text conversion in tooling/frameworks.
- **Risks:** Struct layout differences between A/W variants (field order differences in `CCINFOW` vs `CCINFOA`) can trip generic code.
- **Study notes:** Verify callback expectations and style-mask semantics before implementing new custom-control descriptors.

