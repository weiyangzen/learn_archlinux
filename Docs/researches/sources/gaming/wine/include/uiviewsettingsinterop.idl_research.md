# Research: sources/gaming/wine/include/uiviewsettingsinterop.idl

Source group: `group-019955-b03a9ac19104`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/include/uiautomationcoreapi.h`
- **Purpose:** Declares Wine’s UI Automation core C ABI: error codes, identifier GUID catalog, condition/cache/event structs, and provider/client helper APIs.
- **Important symbols/config:** `UIA_E_*` HRESULT-style errors, opaque handles (`HUIANODE`, `HUIAEVENT`, etc.), massive `DEFINE_GUID(...)` sets for Property/Event/Pattern/ControlType IDs, enums like `AutomationIdentifierType`, `TreeScope`, `ConditionType`, `EventArgsType`.
- **Dependencies:** COM/Automation types (`IUnknown`, `VARIANT`, `SAFEARRAY`, `BSTR`, `PROPERTYID`, `PATTERNID`), accessibility/provider interfaces (`IRawElementProviderSimple`, `IAccessible`), Win32 handles.
- **Integration role:** Canonical contract between Wine UIA providers, accessibility bridges, and client-side automation consumers; these IDs and structs must match Windows behavior exactly.
- **Risks:** ABI breakage from struct/layout mismatch, GUID drift/typos, ownership/lifetime bugs for `VARIANT`/`SAFEARRAY`/BSTR, and subtle compatibility differences under `#ifndef __uiautomationclient_h__`.
- **Study notes:** Trace by API clusters: raising events (`UiaRaise*`), node navigation/cache (`UiaGetUpdatedCache`, `UiaFind`, `UiaNavigate`), and event subscription (`UiaAddEvent`/`UiaRemoveEvent`).

## FILE: `sources/gaming/wine/include/uiribbon.idl`
- **Purpose:** Defines COM interfaces and coclasses for Windows Ribbon framework integration.
- **Important symbols/config:** Enums (`UI_INVALIDATIONS`, `UI_EXECUTIONVERB`, `UI_COMMANDTYPE`, etc.); interfaces `IUIApplication`, `IUIFramework`, `IUICommandHandler`, `IUICollection`, `IUIRibbon`; coclasses `UIRibbonFramework`, `UIRibbonImageFromBitmapFactory`.
- **Dependencies:** `propsys.idl` (`PROPERTYKEY`, `PROPVARIANT`) plus core COM (`IUnknown`, `IStream`, HWND/HBITMAP/HINSTANCE types).
- **Integration role:** IDL for generated headers/proxies; enables Ribbon host app ↔ framework callbacks, command updates, and view lifecycle handling.
- **Risks:** `local` interfaces imply in-proc assumptions, `PROPVARIANT` ownership errors, and command invalidation ordering bugs (`InvalidateUICommand`/`FlushPendingInvalidations`).
- **Study notes:** Follow callback flow: `IUIApplication::OnCreateUICommand` → handler `Execute/UpdateProperty` → framework invalidation/update loop.

## FILE: `sources/gaming/wine/include/uiviewsettingsinterop.idl`
- **Purpose:** Minimal WinRT interop contract for getting view settings bound to an HWND.
- **Important symbols/config:** `IUIViewSettingsInterop : IInspectable` with `GetForWindow(HWND, REFIID, void**)`.
- **Dependencies:** `inspectable.idl` (WinRT base ABI), COM-style interface querying.
- **Integration role:** Bridge between classic window handles and WinRT view settings objects.
- **Risks:** Incorrect `riid` handling and `iid_is(riid)` marshalling mistakes can produce runtime `E_NOINTERFACE`/bad casts.
- **Study notes:** Validate expected returned interface types at call sites; this file only declares the ABI, not object model semantics.

## FILE: `sources/gaming/wine/include/unexposeenums2managed.h`
- **Purpose:** Cleanup shim to undo macro definitions used in enum-to-managed codegen stages.
- **Important symbols/config:** `#undef ENUM16` and `#undef TAG`.
- **Dependencies:** Include-order relationship with prior macro-defining headers/scripts.
- **Integration role:** Prevents macro leakage into downstream headers.
- **Risks:** If included out of order, can silently alter generated declarations or leave stale macros active.
- **Study notes:** Treat as a paired “epilogue” include in generation pipelines.

## FILE: `sources/gaming/wine/include/unknwn.idl`
- **Purpose:** Core COM IDL for `IUnknown` and `IClassFactory`, including C/C++ projections and RPC proxy/stub declarations.
- **Important symbols/config:** `IUnknown` UUID, `QueryInterface/AddRef/Release`; `IClassFactory::CreateInstance/LockServer` with `[call_as]` remote variants; inline wrapper toggling via `WIDL_C_INLINE_WRAPPERS`.
- **Dependencies:** `wtypes.idl`, RPC-related types (`IRpcStubBuffer`, `PRPC_MESSAGE`), WIDL codegen behavior.
- **Integration role:** Foundational COM contract used transitively by nearly all COM-facing Wine IDL.
- **Risks:** Reference-count contract violations are catastrophic; remote/local signature divergence can break marshaling compatibility.
- **Study notes:** Compare generated C vs C++ forms to catch ABI/calling-convention mismatches early.

## FILE: `sources/gaming/wine/include/urlhist.idl`
- **Purpose:** URL history storage/enumeration COM interfaces matching IE-era APIs.
- **Important symbols/config:** `IEnumSTATURL`, `IUrlHistoryStg`, `IUrlHistoryStg2`, `IUrlHistoryNotify`; `STATURL` struct and `ADDURL_FLAG`.
- **Dependencies:** `objidl.idl`, `oleidl.idl`, `oaidl.idl`, `docobj.idl`.
- **Integration role:** Exposes browser-history style data and notification hooks for legacy components.
- **Risks:** Returned string lifetime in `STATURL`, filter semantics (`SetFilter`) drift, and compatibility expectations from old shell/browser code.
- **Study notes:** Verify behavior around `AddUrlAndNotify` and `ClearHistory` against native edge cases.

## FILE: `sources/gaming/wine/include/urlmon.idl`
- **Purpose:** Major URL Moniker / async binding / internet security IDL surface.
- **Important symbols/config:** Large interface set (`IBinding`, `IBindStatusCallback(Ex)`, `IInternetProtocol*`, `IInternetSecurityManager*`, `IInternetZoneManager*`, `IUri`, `IUriBuilder`, etc.), many bind/security enums/flags, CLSID/IID constants, and exported helper APIs (`CreateUri`, `URLDownloadToFile*`, `CoInternet*`).
- **Dependencies:** `objidl.idl`, `oleidl.idl`, `servprov.idl`, `msxml.idl`, COM marshalling (`[local]` + `[call_as]` pairs), WinInet/zone policy concepts.
- **Integration role:** Central compatibility layer for navigation, protocol handlers, MIME/security policy, and URI parsing in legacy Windows app stacks.
- **Risks:** Very high surface-area for ABI/behavior drift; security policy flag misinterpretation can cause incorrect allow/deny decisions; complex marshaling structs (`BINDINFO`, `RemBINDINFO`, `RemSTGMEDIUM`) are error-prone.
- **Study notes:** Study in domains: binding lifecycle callbacks, protocol handler pipeline, security manager policy methods, then `IUri`/builder APIs and feature toggles.

## FILE: `sources/gaming/wine/include/userenv.h`
- **Purpose:** User profile and Group Policy API declarations.
- **Important symbols/config:** `GROUP_POLICY_OBJECTA/W`, `GPO_LINK`, profile type flags (`PT_*`), and APIs like `CreateEnvironmentBlock`, `LoadUserProfile`, `GetAppliedGPOList`, `RegisterGPNotification`.
- **Dependencies:** `wbemcli.h`, `profinfo.h`, Win32 security/profile types (`HANDLE`, `PSID`, `GUID`).
- **Integration role:** Used by installers/services/login flows to load profile hives, expand user env vars, and inspect GPO application.
- **Risks:** ANSI/Unicode mixups, handle lifetime misuse (`Enter/LeaveCriticalPolicySection`), and partial GPO compatibility gaps affecting enterprise apps.
- **Study notes:** Track A/W alias macros (`WINELIB_NAME_AW`) and validate required privileges for profile operations.

## FILE: `sources/gaming/wine/include/usp10.h`
- **Purpose:** Uniscribe text shaping/layout API and data structures.
- **Important symbols/config:** Analysis/layout structs (`SCRIPT_ANALYSIS`, `SCRIPT_STATE`, `SCRIPT_VISATTR`, etc.), shaping APIs (`ScriptItemize`, `ScriptShape`, `ScriptPlace`, `ScriptTextOut`), string-analysis helpers (`ScriptString*`), OpenType extension paths.
- **Dependencies:** `windows.h`, GDI (`HDC`, `ABC`, `RECT`, `SIZE`), Unicode shaping semantics.
- **Integration role:** Core for complex-script rendering, bidi, glyph placement, cursor mapping, and fallback behavior in text-heavy apps.
- **Risks:** Bitfield layout/packing must match Windows; script/cache lifetime bugs (`SCRIPT_CACHE`, `SCRIPT_STRING_ANALYSIS`) can leak/crash; complex RTL/Arabic/Indic edge cases are easy to regress.
- **Study notes:** Understand canonical pipeline: itemize → shape → place → draw; then caret/cluster mapping (`ScriptCPtoX` / `ScriptXtoCP`).

## FILE: `sources/gaming/wine/include/uuids.h`
- **Purpose:** Bulk GUID registry header for multimedia/DirectShow and related COM/media identifiers.
- **Important symbols/config:** `OUR_GUID_ENTRY` macro abstraction, thousands of `CLSID_*`, `IID_*`, `MEDIATYPE_*`, `MEDIASUBTYPE_*`, category/pin/time-format GUIDs, plus `#include <ksuuids.h>`.
- **Dependencies:** `DEFINE_GUID` availability and downstream multimedia headers expecting these canonical IDs.
- **Integration role:** Shared source of truth for GUID constants across filters, graph builders, codecs, and media type negotiation.
- **Risks:** Single GUID typo can cause non-obvious runtime failures (`QueryInterface`, filter registration/binding); duplication/conflict hazards in large constant sets.
- **Study notes:** Treat as data, not logic; verify mismatches with generated/imported GUID lists when debugging COM activation failures.

## FILE: `sources/gaming/wine/include/uxtheme.h`
- **Purpose:** UXTheme API declarations for themed drawing, metrics, and buffered painting/animation.
- **Important symbols/config:** `HTHEME`, draw/query APIs (`DrawTheme*`, `GetTheme*`, `OpenThemeData*`), option structs (`DTBGOPTS`, `DTTOPTS`, `MARGINS`, `INTLIST`), buffered paint APIs (`BeginBufferedPaint`, `BeginBufferedAnimation`).
- **Dependencies:** `commctrl.h`, GDI/USER handles (`HDC`, `HWND`, `HRGN`, `HBITMAP`), theme service behavior.
- **Integration role:** Enables native-looking control rendering and non-client theming compatibility.
- **Risks:** DPI/theming state divergence (`OpenThemeDataForDpi`), incorrect flags causing rendering artifacts, and lifecycle misuse of paint/animation buffers.
- **Study notes:** Group by use-case: immediate draw APIs, property query APIs, then double-buffer/animation lifecycle.

## FILE: `sources/gaming/wine/include/vdmdbg.h`
- **Purpose:** Declares legacy VDM/WOW task/process enumeration callbacks and functions.
- **Important symbols/config:** Callback typedefs (`PROCESSENUMPROC`, `TASKENUMPROC`, `TASKENUMPROCEX`) and APIs `VDMEnumProcessWOW`, `VDMEnumTaskWOW`, `VDMEnumTaskWOWEx`.
- **Dependencies:** Win32 base types and 16-bit/WOW subsystem compatibility expectations.
- **Integration role:** Primarily for old debuggers/tools inspecting WOW/VDM tasks.
- **Risks:** Largely legacy; behavior may be stubbed or limited on modern systems/Wine configurations.
- **Study notes:** Confirm real implementation support before relying on enumeration results.

## FILE: `sources/gaming/wine/include/ver.h`
- **Purpose:** Obsolete compatibility wrapper.
- **Important symbols/config:** Includes only `<winver.h>` and notes obsolescence.
- **Dependencies:** `winver.h`.
- **Integration role:** Preserves source compatibility for code still including `ver.h`.
- **Risks:** None functionally, but can hide that consumers should migrate to `winver.h`.
- **Study notes:** Treat as alias header.

## FILE: `sources/gaming/wine/include/verrsrc.h`
- **Purpose:** Version resource constants, flags, and `VS_FIXEDFILEINFO` structure.
- **Important symbols/config:** `VS_FF*`, `VOS_*`, `VFT*`, install/query flags (`VIF_*`, `VFF*`, `VIFF*`), `FILE_VER_GET_*`, and LP64/LLP64 helper `__MSABI_LONG`.
- **Dependencies:** Resource system constants (`RT_VERSION`), Win32 types (`DWORD`, `WCHAR`).
- **Integration role:** Shared definitions for parsing/building VERSIONINFO resources and installer/version APIs.
- **Risks:** Numeric-width mismatch without `__MSABI_LONG` can break binary/resource compatibility; flag interpretation bugs can misreport file/version state.
- **Study notes:** Pay attention to RC vs C sections (`#ifndef RC_INVOKED`) and cross-platform constant width handling.

