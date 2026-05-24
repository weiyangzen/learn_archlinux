# Research: sources/gaming/wine/dlls/mapi32/mapi32_main.c

Source group: `group-018990-0e18f0eb34c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/mapi32/Makefile.in`
- **Purpose:** Build definition for Wine’s `mapi32.dll` shim/implementation.
- **Important config:** `MODULE = mapi32.dll`, import lib `mapi32`, imported system libs: `uuid shlwapi shell32 user32 advapi32`.
- **Compilation units:** `imalloc.c`, `mapi32_main.c`, `prop.c`, `sendmail.c`, `util.c`, plus resource script `mapi32.rc`.
- **Integration role:** Declares this DLL as a hybrid provider-forwarding layer plus fallback MAPI implementation.
- **Risk/study notes:** Imported libs signal heavy runtime forwarding and Win32 API coupling; behavior depends on provider loading logic in `util.c`.

## FILE: `sources/gaming/wine/dlls/mapi32/imalloc.c`
- **Purpose:** Default `IMalloc` implementation exposed by `MAPIGetDefaultMalloc`.
- **Important symbols:** `MAPI_IMalloc` singleton, `MAPI_IMalloc_vt`, `MAPIGetDefaultMalloc`, global `MAPI_ObjectCount` (from `mapi32_main.c`).
- **Dependencies:** COM `IMalloc`, Local heap APIs (`LocalAlloc/ReAlloc/Free/Size`), provider indirection through `mapiFunctions.MAPIGetDefaultMalloc`.
- **Integration role:** Used when no external provider supplies allocator; contributes to DLL unload accounting via `MAPI_ObjectCount`.
- **Risks/study notes:** `AddRef/Release` return constant `1` (nonstandard COM ref semantics); `LocalReAlloc(..., LMEM_MOVEABLE)` after `LMEM_FIXED` allocation is compatibility-sensitive; `DidAlloc` hardcoded `-1` (unknown ownership).

## FILE: `sources/gaming/wine/dlls/mapi32/mapi32.rc`
- **Purpose:** English UI string resources for user-facing mail-send errors.
- **Important symbols/config:** `IDS_NO_MAPI_CLIENT`, `IDS_SEND_MAIL`; `LANG_ENGLISH`; includes `res.h`.
- **Dependencies:** Loaded at runtime by `sendmail.c` via `LoadStringW`.
- **Integration role:** Provides fallback message-box text when no usable MAPI client/provider exists.
- **Risks/study notes:** Minimal localization surface (English-only in this file).

## FILE: `sources/gaming/wine/dlls/mapi32/mapi32.spec`
- **Purpose:** ABI export table for `mapi32.dll` ordinals, names, calling conventions, and forwarders/stubs.
- **Important symbols/config:** Exports both undecorated and stdcall-decorated forms (e.g., `MAPILogonEx` and `MAPILogonEx@20`), many `stub` entries, several forwards to `kernel32` and `shlwapi`.
- **Dependencies:** Must stay ABI-compatible with Windows clients expecting historical ordinals.
- **Integration role:** Connects external callers to implemented functions in this DLL or forwarded system routines.
- **Risks/study notes:** Large stub surface indicates partial implementation; changing ordinals/signatures is high-risk binary breakage.

## FILE: `sources/gaming/wine/dlls/mapi32/mapi32_main.c`
- **Purpose:** Core DLL lifecycle and top-level MAPI entrypoint wrappers.
- **Important symbols:** `DllMain`, `DllGetClassObject`, `DllCanUnloadNow`, `MAPIInitialize/Uninitialize`, `MAPILogon/Logoff`, `MAPILogonEx`; globals `MAPI_ObjectCount`, `hInstMAPI32`.
- **Dependencies:** `load_mapi_providers`/`unload_mapi_providers` and `mapiFunctions` from `util.*`.
- **Integration role:** Acts as dispatch hub: forwards to loaded provider when available, otherwise returns fallback success/errors.
- **Risks/study notes:** Many fallbacks are stubs/`E_FAIL`/`MAPI_E_NOT_SUPPORTED`; object-count gating for unload depends on all internal objects correctly incrementing/decrementing.

## FILE: `sources/gaming/wine/dlls/mapi32/prop.c`
- **Purpose:** Property utility layer (`SPropValue` helpers) plus in-process default `IPropData` (`IMAPIPropData`) implementation.
- **Important symbols:** `PropCopyMore`, `UlPropSize`, `FPropContainsProp`, `LPropCompareProp`, `ScCountProps/ScCopyProps/ScRelocProps/ScDupPropset`, `FBad*` validators, `CreateIProp`, `IPropDataImpl`.
- **Dependencies:** MAPI type system (`mapival.h` macros), COM-style interfaces, Wine list/critical section primitives, memory funcs (`MAPIAllocateBuffer/More/Free`).
- **Integration role:** Provides common data manipulation utilities used by MAPI consumers/providers and exposes a default mutable property container.
- **Risks/study notes:** Multiple “semi-stub” areas and validation patterns using `IsBad*` APIs; several suspicious index/type usages (e.g., MV binary loops and relocation switch source), so edge-case fuzzing around multi-valued props and relocation is important.

## FILE: `sources/gaming/wine/dlls/mapi32/res.h`
- **Purpose:** Resource ID definitions shared by RC and C sources.
- **Important symbols:** `IDS_NO_MAPI_CLIENT = 1`, `IDS_SEND_MAIL = 2`.
- **Dependencies:** Included by `mapi32.rc` and `sendmail.c`.
- **Integration role:** Stable contract between compiled resources and runtime string loading.
- **Risks/study notes:** Low complexity; ID drift would break user-visible error text resolution.

## FILE: `sources/gaming/wine/dlls/mapi32/sendmail.c`
- **Purpose:** Implements `MAPISendMail`, `MAPISendMailW`, and `MAPISendDocuments`, including Extended-MAPI fallback mail composition flow.
- **Important symbols:** `sendmail_extended_mapi`, conversion helpers (`convert_to_unicode` / `convert_from_unicode`), resource-driven error path, attachment streaming logic.
- **Dependencies:** Extended MAPI COM interfaces (`IMAPISession`, `IMsgStore`, `IMAPIFolder`, `IMessage`, `IAttach`, `IStream`), provider function table `mapiFunctions`, Win32 file/UI APIs.
- **Integration role:** Main user-facing functionality in this DLL when simple provider is absent; bridges Simple MAPI call pattern to Extended MAPI object model.
- **Risks/study notes:** Complex control flow with many partial-failure paths; attachment filename parsing loop appears index-fragile; allocation/conversion return values are not consistently validated.

## FILE: `sources/gaming/wine/dlls/mapi32/util.c`
- **Purpose:** Utility/runtime plumbing: allocator trio, string/hex/time helpers, provider loading/unloading, and assorted MAPI helper exports.
- **Important symbols:** `mapiFunctions` global dispatch table; `MAPIAllocateBuffer/MAPIAllocateMore/MAPIFreeBuffer`; `load_mapi_providers`/`unload_mapi_providers`; helper exports (`FBinFromHex`, `HexFromBin`, `FGetComponentPath`, `HrQueryAllRows`, etc.).
- **Dependencies:** Registry (`HKLM\Software\Clients\Mail`), dynamic loading (`LoadLibrary/GetProcAddress`), MAPI/COM/Win32 APIs, `msi.dll` for component lookup.
- **Integration role:** Central indirection layer that decides whether calls are forwarded to external provider DLLs or handled by Wine fallback implementations.
- **Risks/study notes:** Several helpers intentionally mimic legacy quirks (ASCII-via-wide prototypes, partial stubs); provider discovery is registry-dependent and fragile across client configurations.

## FILE: `sources/gaming/wine/dlls/mapi32/util.h`
- **Purpose:** Shared declarations for provider lifecycle and `MAPI_FUNCTIONS` dispatch structure.
- **Important symbols:** `MAPI_FUNCTIONS` function-pointer table, `mapiFunctions`, `hInstMAPI32`, `load_mapi_providers`, `unload_mapi_providers`.
- **Dependencies:** `mapi.h`, `mapix.h`; consumed by multiple module sources.
- **Integration role:** Defines the module’s runtime forwarding contract between high-level wrappers (`mapi32_main.c`, `sendmail.c`, `imalloc.c`, `util.c`) and loaded provider exports.
- **Risks/study notes:** Signature mismatches between table declarations and provider exports would fail at runtime silently (NULL pointers) and trigger fallback/stub behavior.

