# Research: sources/gaming/wine/dlls/msctf/displayattributemgr.c

Source group: `group-019061-eb9352484b2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msctf/Makefile.in`
- **Purpose:** Build definition for `msctf.dll` in Wine’s TSF subsystem.
- **Important configuration:** `MODULE = msctf.dll`, `EXTRADLLFLAGS = -Wb,--prefer-native`, product version `5,1,2600,3319`.
- **Dependencies:** Imports `uuid`, `ole32`, `oleaut32`, `user32`, `advapi32`; compiles core TSF units (`threadmgr`, `documentmgr`, `context`, `inputprocessor`, etc.).
- **Integration role:** Central linkage point for all COM class implementations in this folder.
- **Risks/study notes:** Prefer-native flag can hide Wine behavior differences by deferring to native DLL in mixed environments.

## FILE: `sources/gaming/wine/dlls/msctf/categorymgr.c`
- **Purpose:** `ITfCategoryMgr` implementation; manages TIP/category registration and GUID atom mapping.
- **Important symbols:** `CategoryMgr`, `CategoryMgr_RegisterCategory`, `CategoryMgr_FindClosestCategory`, `CategoryMgr_RegisterGUID`, cookie-based GUID atom helpers.
- **Dependencies:** Windows registry (`HKLM\...\CTF\TIP`), `msctf_internal.h` cookie APIs (`generate_Cookie`, `enumerate_Cookie`, etc.).
- **Integration role:** Used by profile and thread manager code to resolve TIP categories and client IDs.
- **Risks:** Many methods are `E_NOTIMPL`; registry writes require permissions; GUID atom storage allocates heap GUIDs with lifecycle tied to cookie table (global lifetime risk).

## FILE: `sources/gaming/wine/dlls/msctf/compartmentmgr.c`
- **Purpose:** `ITfCompartmentMgr`, `ITfCompartment`, and GUID enumerator implementations for TSF compartments.
- **Important symbols:** `CompartmentMgr_GetCompartment`, `Compartment_SetValue` (supports `VT_I4`, `VT_BSTR`, `VT_UNKNOWN`), sink hookup via `ITfSource`.
- **Dependencies:** `oleaut32` VARIANT helpers, sink/cookie infra from `msctf_internal.h`, Wine list utilities.
- **Integration role:** Shared storage primitive for thread/document/context/global compartment state.
- **Risks:** `CompartmentEnumGuid_Skip` skips only one element regardless of `celt` (semantic bug); shallow VARIANT copy path relies on careful type handling; ownership enforcement in `ClearCompartment` may cause unexpected `E_UNEXPECTED`.

## FILE: `sources/gaming/wine/dlls/msctf/context.c`
- **Purpose:** Core `ITfContext` implementation plus related interfaces (`ITfSource`, `ITfInsertAtSelection`, `ITfSourceSingle`, `ITextStoreACPSink`, `ITextStoreACPServices`, composition services).
- **Important symbols:** `Context_RequestEditSession`, `TextStoreACPSink_OnLockGranted`, `Context_GetSelection/SetSelection`, `InsertAtSelection_InsertTextAtSelection`, `Context_Initialize/Uninitialize`.
- **Dependencies:** `ITextStoreACP` host integration, `Range_Constructor`, compartment manager aggregation, sink/cookie helpers.
- **Integration role:** Bridge between TSF edit sessions and app text store; dispatches edit notifications to text-edit sinks.
- **Risks:** Large surface is stubbed (`E_NOTIMPL`); edit-cookie validity is entirely cookie-table based; lock/session flow correctness is critical and easy to regress.

## FILE: `sources/gaming/wine/dlls/msctf/displayattributemgr.c`
- **Purpose:** Skeleton `ITfDisplayAttributeMgr`.
- **Important symbols:** `DisplayAttributeMgr_Constructor`, vtable with `OnUpdateInfo`, `EnumDisplayAttributeInfo`, `GetDisplayAttributeInfo`.
- **Dependencies:** Minimal (COM/lifetime scaffolding only).
- **Integration role:** Exposes class object for display attribute manager CLSID.
- **Risks:** Functional behavior missing (`E_NOTIMPL` for all interface methods).

## FILE: `sources/gaming/wine/dlls/msctf/documentmgr.c`
- **Purpose:** `ITfDocumentMgr` with context stack management and `IEnumTfContexts`.
- **Important symbols:** `contextStack[2]` (hard limit), `Push/Pop/GetTop/GetBase`, `CreateContext`, `ThreadMgrSink` callbacks.
- **Dependencies:** `Context_Constructor/Initialize/Uninitialize`, `CompartmentMgr`, thread manager destruction callback.
- **Integration role:** Owns per-document context lifecycle and notifies thread manager sinks on stack transitions.
- **Risks:** Stack is limited to 2 contexts (non-general TSF behavior); several calls assume `ThreadMgrSink` is valid; `Pop` forbids popping last context unless `TF_POPF_ALL`.

## FILE: `sources/gaming/wine/dlls/msctf/inputprocessor.c`
- **Purpose:** `ITfInputProcessorProfiles`, partial `ITfInputProcessorProfileMgr`, and profile enumerators.
- **Important symbols:** Registry path format constants, `Register/AddLanguageProfile/EnableLanguageProfile`, `SetDefaultLanguageProfile`, `EnumTfLanguageProfiles`.
- **Dependencies:** Registry under `HKLM/HKCU\Software\Microsoft\CTF\TIP`, `CategoryMgr` for category lookup, active textservice helpers from `msctf.c`.
- **Integration role:** Manages TIP/language profile metadata and activation state coordination.
- **Risks:** Many manager APIs stubbed; `currentLanguage` initialized via `GetUserDefaultLCID()` into `LANGID` (type mismatch risk); clone path in language-profile enumerator appears to reopen into wrong object field (possible bug).

## FILE: `sources/gaming/wine/dlls/msctf/langbarmgr.c`
- **Purpose:** Skeleton `ITfLangBarMgr`.
- **Important symbols:** COM lifetime boilerplate and method stubs (`AdviseEventSink`, `ShowFloating`, etc.).
- **Dependencies:** None beyond base COM/Windows headers.
- **Integration role:** Provides class instantiation endpoint for lang bar manager CLSID.
- **Risks:** Entire interface behavior unimplemented.

## FILE: `sources/gaming/wine/dlls/msctf/msctf.c`
- **Purpose:** DLL entrypoint and shared infrastructure: class factory table, cookie system, sink helpers, active text-service activation/deactivation, exported helper APIs.
- **Important symbols:** `ClassesTable`, `DllGetClassObject`, `generate_Cookie/get/remove/enumerate`, `add_active_textservice`, `activate_textservices`, globals `tlsIndex`, `processId`, `globalCompartmentMgr`.
- **Dependencies:** COM activation (`CoCreateInstance`), TLS, registry key constants, internal constructors from other files.
- **Integration role:** Hub connecting exported APIs (`TF_CreateThreadMgr`, `TF_CreateInputProcessorProfiles`, etc.) and per-thread TSF runtime state.
- **Risks:** Global mutable cookie table and active-service list are process-wide/shared state; several exports return success while stubbed (`SetInputScope*`, `TF_InvalidAssemblyListCacheIfExist`), which can hide missing behavior.

## FILE: `sources/gaming/wine/dlls/msctf/msctf.spec`
- **Purpose:** Export map for `msctf.dll`.
- **Important symbols/config:** Marks many APIs as `@ stub`; only subset forwarded to implemented stdcall exports.
- **Dependencies:** Must stay aligned with implemented C exports and ordinals.
- **Integration role:** Defines Wine-visible ABI surface.
- **Risks:** Stub-heavy surface can satisfy linkage but fail at runtime feature expectations.

## FILE: `sources/gaming/wine/dlls/msctf/msctf_classes.idl`
- **Purpose:** COM coclass registration metadata for msctf objects.
- **Important symbols:** CLSIDs for `TF_ThreadMgr`, `TF_InputProcessorProfiles`, `TF_CategoryMgr`, `TF_LangBarMgr`, `TF_DisplayAttributeMgr`; `threading(apartment)`.
- **Dependencies:** Consumed by build/registration pipeline (`#pragma makedep register`).
- **Integration role:** Ties COM class IDs to interfaces exposed by this DLL.
- **Risks:** If class table in `msctf.c` and IDL drift, COM activation breaks or resolves incorrectly.

## FILE: `sources/gaming/wine/dlls/msctf/msctf_internal.h`
- **Purpose:** Internal contract for cross-file symbols, cookie magics, sink structures/macros.
- **Important symbols:** `COOKIE_MAGIC_*` constants, constructor prototypes, sink helpers, globals (`tlsIndex`, `processId`, `globalCompartmentMgr`), key constants.
- **Dependencies:** Wine `list.h` and TSF/COM types.
- **Integration role:** Shared ABI within module; enables loose coupling between managers.
- **Risks:** Cookie magic namespace is manual; collisions or misuse lead to subtle invalid-cast/unadvise bugs.

## FILE: `sources/gaming/wine/dlls/msctf/range.c`
- **Purpose:** `ITfRangeACP`/`ITfRange` object plus TF↔TS selection conversion helper.
- **Important symbols:** `Range_Constructor`, `Range_Collapse`, `Range_GetContext`, `TF_SELECTION_to_TS_SELECTION_ACP`.
- **Dependencies:** `ITfContext` ownership, context edit paths in `context.c`.
- **Integration role:** Represents text spans backing selection and insert APIs.
- **Risks:** Most range operations are stubbed; `unsafe_impl_from_ITfRange` assumes object layout without interface verification; extent/text operations unimplemented limits correctness.

## FILE: `sources/gaming/wine/dlls/msctf/threadmgr.c`
- **Purpose:** Central `ITfThreadMgrEx` implementation plus related interfaces (`ITfSource`, `ITfKeystrokeMgr`, `ITfMessagePump`, `ITfClientId`, `ITfUIElementMgr`, `ITfSourceSingle`) and document-manager enumeration.
- **Important symbols:** `ThreadMgr_ActivateEx/Deactivate`, focus association hook (`SetWindowsHookExW` with CBT), sink fanout via internal `ITfThreadMgrEventSink`, preserved key registry, created document list.
- **Dependencies:** TLS global from `msctf.c`, `DocumentMgr_Constructor`, `CategoryMgr` for client IDs, active textservice APIs.
- **Integration role:** Per-thread coordinator for TSF lifecycle, focus routing, keystroke sink ownership, and document managers.
- **Risks:** Many interfaces/methods are semi-stubbed; focus logic is fragile and hook-dependent; `IsThreadFocus` logic appears questionable (`focus == NULL`); preserved-key and sink behavior is partial versus native TSF.

