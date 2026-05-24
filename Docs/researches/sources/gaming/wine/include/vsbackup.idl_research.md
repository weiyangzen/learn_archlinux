# Research: sources/gaming/wine/include/vsbackup.idl

Source group: `group-019956-c37da1e0f67e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/vfw.h`

- **Purpose**: Primary Wine header for Video for Windows (VfW): codec manager (ICM), AVIFile/AVIStream COM-style APIs, MCIWnd helper macros, DrawDib, and capture-window message contracts.
- **Important symbols/config**:
  - ICM constants/messages (`ICM_*`, `ICERR_*`, `ICMODE_*`, `ICQUALITY_*`), compressor/decompressor structs (`ICCOMPRESS*`, `ICDECOMPRESS*`), and helpers (`ICSendMessage`, inline `ICDecompressEx*`).
  - AVI structures/flags (`MainAVIHeader`, `AVIStreamHeader`, `AVIINDEXENTRY`, `AVICOMPRESSOPTIONS`, `FIND_*`).
  - COM interfaces: `IAVIStream`, `IAVIFile`, `IAVIEditStream`, `IGetFrame`, plus GUID definitions.
  - MCIWnd/AVICap macro message wrappers (`MCIWNDM_*`, `WM_CAP_*`) and DrawDib API (`DrawDib*`).
- **Dependencies**: `mmsystem.h`, `mmreg.h`, `msacm.h`, `ole2.h`; heavy use of Win32 multimedia, GDI, HWND/HDC types, and Wine `WINELIB_NAME_AW` A/W routing.
- **Integration role**: Acts as ABI contract between Wine multimedia implementations and apps expecting Windows VfW/AVI APIs; many callers will rely on exact numeric constants and struct layouts.
- **Risks**:
  - ABI/layout sensitivity (packed/legacy comments, pointer-sized fields, callback signatures).
  - Extensive macro wrappers can hide type mistakes and signedness issues.
  - Mixed ANSI/Unicode entrypoints and `WINELIB_NAME_AW` indirection can cause wrong-call variants.
  - Duplicate/legacy defines (e.g., repeated `AVIIF_KEYFRAME`) can confuse maintenance.
- **Study notes**: Trace implementations of `ICSendMessage`, AVI COM interfaces, and `capCreateCaptureWindow*` first; these are the practical dispatch points behind most macro APIs.

---

## `sources/gaming/wine/include/vfwmsgs.h`

- **Purpose**: Defines VfW/DirectShow HRESULT status and error constants (`VFW_S_*`, `VFW_E_*`).
- **Important symbols/config**: Large, flat mapping of media graph/render/codec/DVD/VMR errors; guarded fallback defines for `E_PROP_ID_UNSUPPORTED` and `E_PROP_SET_UNSUPPORTED`.
- **Dependencies**: Standard `HRESULT`/COM error code conventions.
- **Integration role**: Shared error vocabulary used by filter graph, renderer, and codec-facing code paths.
- **Risks**: Numeric mismatch vs Windows would break app error handling; near-duplicate names (`INVALIDMEDIATYPE` vs `INVALID_MEDIA_TYPE`) require careful usage.
- **Study notes**: Treat as canonical constant table; validate any implementation returns these exact HRESULTs for compatibility tests.

---

## `sources/gaming/wine/include/videoacc.idl`

- **Purpose**: IDL contract for legacy DirectShow video acceleration interfaces (`IAMVideoAccelerator*`).
- **Important symbols/config**:
  - `IAMVideoAccelerator`: capability query, buffer lifecycle, execute path, frame begin/end/display.
  - `IAMVideoAcceleratorNotify`: allocator-side surface negotiation and accelerator creation data.
  - `local` interfaces indicate in-proc COM usage expectations.
- **Dependencies**: `unknwn.idl`; references `IMediaSample`; relies on `amva.h` types (inside `cpp_quote` block context).
- **Integration role**: Negotiation boundary between decoder/filter and acceleration backend (DXVA-era path).
- **Risks**:
  - Buffer-count/size contracts are fragile and security-relevant.
  - `void*` execution payloads are version-sensitive.
  - `local` interface scope may differ from cross-proc assumptions in some callers.
- **Study notes**: Pair with `amva.h` and renderer/decoder implementations to understand expected buffer type indices and execute function IDs.

---

## `sources/gaming/wine/include/virtdisk.h`

- **Purpose**: Public Virtual Disk API declarations (open/dependency query + core enums/structs) for VHD/VHDX/ISO-related operations.
- **Important symbols/config**:
  - Device/vendor IDs (`VIRTUAL_STORAGE_TYPE_*`, Microsoft vendor GUID).
  - Flag/version enums for open/attach/compact/expand/dependency.
  - Versioned parameter unions (`OPEN_VIRTUAL_DISK_PARAMETERS`, etc.).
  - Exported functions: `OpenVirtualDisk()`, `GetStorageDependencyInformation()`.
- **Dependencies**: Win32 base types, GUIDs, handle APIs; flexible-array union section gated by compiler macros and `__WINESRC__`.
- **Integration role**: ABI surface for management tools and apps expecting virtdisk.dll behavior.
- **Risks**:
  - Typo in enum value name (`OPEN_VIRTUAL_DISK_VERSION_UNSCPECIFIED`) is compatibility-sensitive.
  - Versioned unions must match caller `Version` exactly.
  - Flexible-array conditional compilation may diverge across toolchains.
- **Study notes**: Verify implementation behavior by `Version` branch; validate structure packing and pointer-width assumptions on 32/64-bit builds.

---

## `sources/gaming/wine/include/vmr9.idl`

- **Purpose**: IDL for Video Mixing Renderer 9 (D3D9-based) interfaces and data structures.
- **Important symbols/config**:
  - Presenter/allocator/notify interfaces (`IVMRImagePresenter9`, `IVMRSurfaceAllocator9`, `IVMRSurfaceAllocatorNotify9`).
  - Windowless/mixer/filter/monitor/deinterlace/compositor controls.
  - Core structs and flags: `VMR9PresentationInfo`, `VMR9AllocationInfo`, `VMR9AlphaBitmap`, `VMR9VideoDesc`.
- **Dependencies**: `unknwn.idl`; references D3D9 and media types via forward declarations/cpp_quote typedef stubs.
- **Integration role**: COM contracts for graph renderer behavior, custom allocators, and advanced mixing/deinterlacing policies.
- **Risks**:
  - High COM/graphics ABI sensitivity (`DWORD_PTR`, pointer ownership, `in/out` params).
  - Enum mask values must be exact for app interop.
  - Timing fields (`REFERENCE_TIME`) and rect semantics are easy regression points.
- **Study notes**: Compare against `vmrender.idl` to distinguish VMR9 (D3D9) from older VMR7-style (DirectDraw) paths.

---

## `sources/gaming/wine/include/vmrender.idl`

- **Purpose**: IDL for older Video Mixing Renderer interfaces (DirectDraw-oriented, pre-VMR9).
- **Important symbols/config**:
  - Interfaces mirror VMR roles (`IVMRSurfaceAllocator`, `IVMRWindowlessControl`, `IVMRMixerControl`, etc.) but with `IDirectDraw*`.
  - Legacy enums/structs (`VMRALLOCATIONINFO`, `VMRVIDEOSTREAMINFO`, `VMRALPHABITMAP`).
  - Includes `ddraw.h` via `cpp_quote`.
- **Dependencies**: DirectDraw types, COM IDL base.
- **Integration role**: Compatibility layer for applications/filters built for VMR7-era contracts.
- **Risks**:
  - Easy confusion with similarly named VMR9 interfaces.
  - Bitmask differences from VMR9 can cause misconfiguration if mixed.
  - DirectDraw object lifetime management is historically error-prone.
- **Study notes**: Keep separate mental model for VMR7 vs VMR9 code paths; names overlap but types and capabilities differ.

---

## `sources/gaming/wine/include/vsbackup.idl`

- **Purpose**: Defines `IVssBackupComponents` interface and creation helper for VSS backup orchestration.
- **Important symbols/config**:
  - `CreateVssBackupComponentsInternal()` + inline wrapper.
  - Full method surface for metadata collection, snapshot lifecycle, restore config, writer status, and context control.
- **Dependencies**: `oaidl.idl`, `vswriter.idl`, `vss.idl`; forward refs to `IVssAsync`, `IVssEnumObject`, metadata/writer interfaces.
- **Integration role**: Main COM entrypoint used by backup clients to coordinate VSS writers/providers.
- **Risks**:
  - Large stateful workflow; call ordering errors likely (Initialize/Gather/Prepare/Snapshot/Complete).
  - Many pointer-out parameters and ownership semantics (BSTR, async objects).
- **Study notes**: Map methods into phases (init, gather, prepare, snapshot, restore) before implementing/testing behavior.

---

## `sources/gaming/wine/include/vss.idl`

- **Purpose**: Core VSS shared types/enums used by backup/writer interfaces.
- **Important symbols/config**:
  - Fundamental aliases (`VSS_ID`, `VSS_PWSZ`, `VSS_TIMESTAMP`).
  - Lifecycle/status enums (`VSS_BACKUP_TYPE`, `VSS_WRITER_STATE`, `VSS_SNAPSHOT_STATE`, etc.).
  - Snapshot descriptor struct `VSS_SNAPSHOT_PROP`.
- **Dependencies**: `oaidl.idl`.
- **Integration role**: Common schema layer consumed by `vsbackup.idl` and related VSS APIs.
- **Risks**: Enum value drift or struct field mismatch would break interop; wide-string pointer ownership expectations are critical.
- **Study notes**: Use this as the canonical vocabulary for VSS state transitions and snapshot metadata interpretation.

---

## `sources/gaming/wine/include/vsstyle.h`

- **Purpose**: Defines visual-style class names, parts, and state enums for UxTheme drawing.
- **Important symbols/config**:
  - `VSCLASS_*` theme class constants (many with compiler-dependent declaration strategy).
  - Extensive `*PARTS` and `*STATES` enums across controls (button, menu, tab, treeview, window, etc.).
  - Reserved range macros (`TMTVS_RESERVEDLOW/HIGH`).
- **Dependencies**: Win32 `WCHAR`; consumed by theme APIs elsewhere.
- **Integration role**: Symbolic mapping layer for theme part/state selection in themed rendering code.
- **Risks**:
  - Numeric enum correctness is compatibility-critical.
  - Compiler-conditional string declarations can diverge subtly between toolchains.
  - Very large surface increases typo/regression risk.
- **Study notes**: Cross-reference with `vssym32.h` property IDs; `vsstyle.h` describes *what part/state*, `vssym32.h` describes *which property*.

---

## `sources/gaming/wine/include/vssym32.h`

- **Purpose**: UxTheme property/type constants and additional class/part/state enums (`TMT_*`, `VSCLASS_*`).
- **Important symbols/config**:
  - Property type IDs (`TMT_INT`, `TMT_COLOR`, etc.) and huge property key space (`TMT_*` numeric IDs).
  - Supporting enums (fill/border/alignment/glyph types).
  - Additional classes beyond `vsstyle.h` (e.g., `LINK`, `MONTHCAL`, `TASKBAR`).
- **Dependencies**: Includes `vsstyle.h`.
- **Integration role**: Central keyspace for `GetTheme*`/`SetTheme*`-style property lookup and theme parsing.
- **Risks**:
  - Any ID mismatch causes incorrect theme resource lookup.
  - Overlapping macro names (`BT_*` in different enum domains) can confuse consumers if not scoped.
- **Study notes**: Treat as immutable numeric registry; validate generated headers keep exact values and ordering.

---

## `sources/gaming/wine/include/vswriter.idl`

- **Purpose**: Defines VSS writer-related enums (usage/source/component/restore status types).
- **Important symbols/config**: `VSS_USAGE_TYPE`, `VSS_SOURCE_TYPE`, `VSS_ALTERNATE_WRITER_STATE`, `VSS_COMPONENT_TYPE`, `VSS_FILE_RESTORE_STATUS`.
- **Dependencies**: `oaidl.idl`.
- **Integration role**: Shared enum definitions referenced by backup component interfaces (`vsbackup.idl`) and writer metadata flows.
- **Risks**: Small file but high compatibility sensitivity; enum numeric values must stay stable.
- **Study notes**: Combine with `vss.idl` when reasoning about writer state vs writer component semantics.

---

## `sources/gaming/wine/include/vwchp.idl`

- **Purpose**: Defines OLE DB `IViewChapter` interface for chaptered rowset/view operations.
- **Important symbols/config**:
  - Methods: `GetSpecification()` and `OpenViewChapter()`.
  - Dual local/remote forms using `[call_as]` and explicit `IErrorInfo**` in remote signatures.
- **Dependencies**: COM/OLE DB types (`HCHAPTER`, `IErrorInfo`, `IUnknown`) expected from surrounding IDL includes.
- **Integration role**: Interop contract for providers exposing chapter-based views.
- **Risks**:
  - Local vs remote signature mismatch is easy to implement incorrectly.
  - Error propagation relies on explicit remote `IErrorInfo`.
- **Study notes**: Check generated proxy/stub behavior for `[call_as]` mapping and handle lifetime of chapter identifiers.

---

## `sources/gaming/wine/include/vwflt.idl`

- **Purpose**: Defines OLE DB `IViewFilter` interface for retrieving/setting rowset filter criteria.
- **Important symbols/config**:
  - `GetFilter`, `GetFilterBindings`, `SetFilter`.
  - Uses accessor/binding primitives (`HACCESSOR`, `DBBINDING`, `DBCOMPAREOP`, `DBCOUNTITEM`).
  - Remote binding method via `[call_as(RemoteGetFilterBindings)]`.
- **Dependencies**: OLE DB core types from surrounding IDL/toolchain.
- **Integration role**: Enables provider-neutral filter metadata exchange between consumers/providers.
- **Risks**:
  - Complex pointer/array marshalling (`compare[]`, `criteria` blob, size annotations).
  - Potential confusion over ownership and mutability of returned binding arrays.
- **Study notes**: Focus on NDR annotations and binding-count correctness; those are usual failure points.

---

## `sources/gaming/wine/include/wbemcli.idl`

- **Purpose**: Major WMI COM API contract (locator/services/objects/sinks/refresher/unsecured apartment and related coclasses/enums).
- **Important symbols/config**:
  - CLSIDs for `WbemLocator` and `WbemStatusCode`.
  - Huge `WBEMSTATUS` and supporting flag/type enums (`WBEM_GENERIC_FLAG_TYPE`, `CIMTYPE_ENUMERATION`, etc.).
  - Core interfaces: `IWbemLocator`, `IWbemServices`, `IWbemClassObject`, `IEnumWbemClassObject`, `IWbemContext`, `IWbemObjectSink`, qualifier/refresher/access interfaces.
  - Coclasses: `UnsecuredApartment`, `WbemClassObject`, `WbemStatusCodeText`, `WbemRefresher`, `WbemContext`.
- **Dependencies**: `oaidl.idl`, `objidl.idl`; deep COM automation and SAFEARRAY/VARIANT usage.
- **Integration role**: Foundational management API surface for Wine’s WMI compatibility layer.
- **Risks**:
  - Very large interface set with synchronous/asynchronous variants; high chance of partial implementation gaps.
  - Security-sensitive semantics (`IUnsecuredApartment`, async sink callbacks, access checks).
  - Marshalling complexity for arrays, BSTRs, and object lifetimes.
- **Study notes**: Start from `IWbemLocator::ConnectServer` and `IWbemServices` query/get paths; these are most app-visible and unlock broad compatibility quickly.

