# Research: sources/gaming/wine/dlls/ole32/compositemoniker.c

Source group: `group-019287-4c438a83660e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ole32/Makefile.in`
- **Purpose:** Build recipe for `ole32.dll` in Wine; defines module identity, imports, source set, and proxy/stub generation flags.
- **Important symbols/config:**
  - `MODULE = ole32.dll`, `IMPORTLIB = ole32`, `EXTRADEFS = -D_OLE32_`.
  - Core imports: `uuid advapi32 user32 gdi32 combase rpcrt4 kernelbase coml2`; delayed import: `oleaut32`.
  - `VER_OLESELFREGISTER = 1` indicates self-registration version metadata.
  - `SOURCES` mixes C, IDL, RC, and SVG assets; moniker/binding/clipboard/storage/COM core all compile into one DLL.
  - `dlldata_EXTRADEFS` sets proxy entry prefix + proxy CLSID + `WINE_REGISTER_DLL` for generated marshaling code.
- **Dependencies/integration role:** Central composition point wiring all `ole32` subsystems into one binary and defining generated RPC proxy behavior.
- **Risks:** Build/link fragility if imports or IDL/proxy flags drift from code expectations; wide source scope increases regression blast radius.
- **Study notes:** Track which APIs come from `combase` vs local `ole32` implementations; map IDL outputs to runtime class factory paths.

## FILE: `sources/gaming/wine/dlls/ole32/antimoniker.c`
- **Purpose:** Implements `CLSID_AntiMoniker` (`IMoniker`, `IPersistStream`, `IROTData`, custom `IMarshal` delegation).
- **Important symbols/config:**
  - `AntiMonikerImpl` holds `count` (order), `pMarshal`, and dual interfaces (`IMoniker`/`IROTData`).
  - `is_anti_moniker()` + `unsafe_impl_from_IMoniker()` detect native anti-moniker by vtable identity.
  - Persistence serializes only `count` (`Load` caps at `0xfffff`).
  - ROT comparison data = `CLSID_AntiMoniker + count`.
- **Dependencies/integration role:** Used by generic/composite moniker logic (`ClassMoniker_Inverse`, composition/reduction flows).
- **Risks:**
  - Several COM methods are `E_NOTIMPL` (`BindToObject`, `BindToStorage`, `ParseDisplayName`, etc.).
  - `Enum` returns `S_OK` with `NULL` enumerator, which callers may not expect.
  - `unsafe_impl_from_IMoniker` relies on exact local vtable pointer (strict type identity).
- **Study notes:** Verify Windows parity for `Hash`, `RelativePathTo`, and display name format (`"\\.."` repeats by `count`).

## FILE: `sources/gaming/wine/dlls/ole32/bindctx.c`
- **Purpose:** Implements `IBindCtx` (`CreateBindCtx`, `BindMoniker`) and object parameter/bound-object table management.
- **Important symbols/config:**
  - `BindCtxImpl` owns dynamic `bindCtxTable` of `BindCtxObject` entries (`regType` distinguishes bound object vs named param).
  - `BINDCTX_FIRST_TABLE_SIZE = 4`, doubling expansion via `BindCtxImpl_ExpandTable`.
  - Default bind options set in `CreateBindCtx`: `STGM_READWRITE`, `CLSCTX_SERVER`, thread locale.
- **Dependencies/integration role:** Core binding context used by moniker APIs and `CoGetObject` path.
- **Risks:**
  - No explicit thread safety around table mutations.
  - `EnumObjectParam` is `E_NOTIMPL`.
  - `GetObjectParam`/revoke paths return `E_FAIL` for missing keys (behavior-sensitive for callers expecting specific `MK_E_*` codes).
- **Study notes:** Check overwrite semantics in `RegisterObjectParam` and duplicate object behavior in `RegisterObjectBound` against native edge cases.

## FILE: `sources/gaming/wine/dlls/ole32/classmoniker.c`
- **Purpose:** Implements class moniker (`CLSID_ClassMoniker`) including parse/display, binding, persistence, and ROT comparison.
- **Important symbols/config:**
  - `ClassMoniker` stores `header {clsid, data_len}` plus optional suffix `data`.
  - `BindToObject`: if no left moniker -> `CoGetClassObject`; otherwise uses left-bound `IClassActivator`.
  - Display format uses `clsid:GUID...:` with optional appended data.
  - `ClassMoniker_CreateFromDisplayName` parses `clsid:` syntax (optional braces, optional trailing `:`).
- **Dependencies/integration role:** Bridges moniker binding to COM class activation; integrates with anti-moniker (`Inverse`, `ComposeWith`).
- **Risks:**
  - Multiple methods intentionally limited (`IsRunning` `E_NOTIMPL`, `RelativePathTo` `MK_E_NOTBINDABLE`).
  - `Hash` does not validate output pointer before write.
  - Parsing and suffix handling are strict; malformed names return `MK_E_SYNTAX`.
- **Study notes:** Good target for compatibility tests around `IClassActivator` path and exact display-name roundtrip.

## FILE: `sources/gaming/wine/dlls/ole32/clipboard.c`
- **Purpose:** OLE clipboard subsystem: `OleSetClipboard`, `OleGetClipboard`, `OleFlushClipboard`, `OleIsCurrentClipboard`, with delayed rendering and snapshot `IDataObject`.
- **Important symbols/config:**
  - Singleton `ole_clipbrd` tracks source object, hidden message window, cached format enumeration, marshal stream, latest consumer snapshot.
  - Registers many OLE clipboard formats (`DataObject`, `Embed Source`, `Ole Private Data`, Wine marshaled format).
  - `snapshot` object delegates to unmarshaled source `IDataObject` when available; otherwise wraps Win32 clipboard handles.
  - `clipbrd_wndproc` handles `WM_RENDERFORMAT`/`WM_RENDERALLFORMATS`/`WM_DESTROYCLIPBOARD`.
- **Dependencies/integration role:** Connects COM `IDataObject` world with Win32 clipboard and inter-process marshaling data blob.
- **Risks:**
  - File TODOs explicitly note incomplete cross-process behavior and unimplemented conversion cases.
  - Complex handle ownership (`HGLOBAL`, metafile, bitmap, storage/stream) is leak/corruption-prone if error paths diverge.
  - Concurrency is partially guarded (latest snapshot CS) but global singleton state is broad.
- **Study notes:** Focus review on delayed-render path, marshaled data exposure/cleanup, and `TYMED_*` conversion correctness.

## FILE: `sources/gaming/wine/dlls/ole32/comcat.c`
- **Purpose:** COM Category Manager implementation (`ICatRegister`, `ICatInformation`) backed by registry.
- **Important symbols/config:**
  - Static singleton `COMCAT_ComCatMgr` exposes both interfaces.
  - Registry roots: `HKCR\Component Categories`, `HKCR\CLSID\{...}\Implemented Categories`, `...\Required Categories`.
  - Enumerator implementations: `IEnumCATEGORYINFO`, `IEnumGUID` for class/category enumeration.
- **Dependencies/integration role:** Provides category registration/query used by COM component discovery and filtering.
- **Risks:**
  - Locale handling is simplified (`FIXME` in `COMCAT_GetCategoryDesc`).
  - Enumerator `Skip` methods note non-native/incomplete `S_FALSE` behavior.
  - Direct registry dependence means WOW64/view differences can affect results.
- **Study notes:** Validate exact HRESULT parity for missing categories/classes and edge-case registry data corruption.

## FILE: `sources/gaming/wine/dlls/ole32/compobj.c`
- **Purpose:** Core `ole32` COM runtime glue: registry key helpers, activation-context class metadata, process attach/detach lifecycle, selected exported APIs, and manual-reset-event COM class.
- **Important symbols/config:**
  - HKCR handling via native `NtCreateKey` wrappers (`create_key`, `create_classes_key`, `open_classes_key`) with cached synthetic `classes_root_hkey`.
  - `actctx_get_miscstatus()` reads COM redirection metadata from activation context.
  - `MREImpl` implements `ISynchronize` + `ISynchronizeHandle` (`CLSID_ManualResetEvent`).
  - Exports include `CoInitialize`, `CoBuildVersion`, `CoGetObject`, `CoLoadLibrary`/`CoFreeLibrary`, `CoGetState`/`CoSetState`, `IsEqualGUID`.
- **Dependencies/integration role:** Foundational infrastructure shared across clipboard, monikers, class activation, and registry-based COM lookup.
- **Risks:**
  - High-centrality file; small behavior changes can cascade widely.
  - WOW64/HKCR mapping and activation-context fallbacks are subtle compatibility surfaces.
  - Some APIs remain stubs or simplified behavior (`CoAllowSetForegroundWindow`).
- **Study notes:** Prioritize call-path mapping from public APIs to helper layers (`COM_OpenKeyForCLSID`, `Handler_DllGetClassObject`, actctx vs registry resolution).

## FILE: `sources/gaming/wine/dlls/ole32/compobj_private.h`
- **Purpose:** Internal header defining OLE private TLS layout, shared prototypes, globals, and utility helpers used across `ole32`.
- **Important symbols/config:**
  - `struct oletls` mirrors `TEB->ReservedForOle` payload (apartment pointer, init counters, call state, spies, etc.).
  - `COM_CurrentInfo()` lazy-allocates TLS via `InternalTlsAllocData`.
  - Declares internal factories/helpers (GIT, marshaling, handler class objects, clipboard globals, registry helpers).
  - `copy_formatetc()` deep-copies `DVTARGETDEVICE` via `CoTaskMemAlloc`.
- **Dependencies/integration role:** Contract surface tying many `.c` units together; changing it impacts ABI-internal assumptions globally.
- **Risks:**
  - TLS struct layout is sensitive; accidental field changes can break internal consumers.
  - Shared extern globals (clipboard format IDs, proxy handles) increase coupling.
- **Study notes:** Treat as authoritative map of internal subsystem boundaries and cross-file ownership.

## FILE: `sources/gaming/wine/dlls/ole32/compositemoniker.c`
- **Purpose:** Implements generic composite moniker (`IMoniker` + `IROTData` + custom `IMarshal`) and internal `IEnumMoniker`.
- **Important symbols/config:**
  - `CompositeMonikerImpl` stores `left`, `right`, `comp_count`; supports load/save, bind/reduce, prefix/relative, inverse, hashing.
  - Composition simplification via tree model (`comp_node`) and anti/generic compose rules.
  - ROT comparison data concatenates component `IROTData` blobs prefixed by `CLSID_CompositeMoniker`.
  - Marshaling is state-based: marshals/unmarshals left and right component monikers.
- **Dependencies/integration role:** Central to multi-part moniker behavior and interaction with anti/class/file/etc. moniker types.
- **Risks:**
  - Several unimplemented or partial paths (`EnumMonikerImpl_Clone`, `MonikerCommonPrefixWith` stub).
  - Tree-manipulation logic is complex and error-prone; memory-management paths warrant careful audit.
  - Equality/prefix/relative-path semantics are compatibility-sensitive and rely on many nested COM calls.
- **Study notes:** Add focused tests for flattening/simplification, marshal round-trip, and prefix/relative behavior across mixed moniker types.

