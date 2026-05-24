# Research: sources/gaming/wine/include/exposeenums2managed.h

Source group: `group-019933-8b296c800e4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/evr9.idl`
- **Purpose:** Declares EVR-related Media Foundation COM contracts for video mixer alpha bitmaps and DXVA2-backed video processor control.
- **Important symbols/config:** `MFVideoAlphaBitmapParams`, `MFVideoAlphaBitmap`, `MFVideoAlphaBitmapFlags`, `IMFVideoMixerBitmap`, `IMFVideoProcessor`.
- **Dependencies:** Imports `unknwn.idl`, `evr.idl`, `dxva2api.idl`; uses `IDirect3DSurface9`, `DXVA2_*`, `COLORREF`, `RECT`.
- **Integration role:** Feeds WIDL-generated headers/proxies used by Wine media stack and apps expecting EVR9 interfaces.
- **Risks:** Pointer ownership/allocation semantics for `[size_is(*count)] GUID **modes` can be implementation-sensitive; union field (`HDC` vs `IDirect3DSurface9*`) requires strict flag/field consistency.
- **Study notes:** Verify behavior parity for `SetAlphaBitmap`/`UpdateAlphaBitmapParameters` and processor mode/procamp/filtering methods against Windows edge cases.

## `sources/gaming/wine/include/excpt.h`
- **Purpose:** Defines SEH disposition/result constants and compiler-exception helper mappings.
- **Important symbols/config:** `EXCEPTION_DISPOSITION`, `EXCEPTION_EXECUTE_HANDLER`, `EXCEPTION_CONTINUE_SEARCH`, `EXCEPTION_CONTINUE_EXECUTION`, `USE_COMPILER_EXCEPTIONS` logic.
- **Dependencies:** Compiler feature gates (`_MSC_VER`, `__clang_major__`, arch macros).
- **Integration role:** Shared low-level exception ABI glue for Wine-compatible headers and code paths using MS-style SEH helpers.
- **Risks:** Version/arch-conditional `USE_COMPILER_EXCEPTIONS` logic is brittle across toolchain updates; wrong path can break exception helper resolution.
- **Study notes:** Track why clang thresholds (`>=19`, `>=21`) were selected and confirm against current Wine CI compiler matrix.

## `sources/gaming/wine/include/exdisp.idl`
- **Purpose:** Large SHDocVw/IE automation type library definition (browser interfaces, events, coclasses, shell helper/search/name-space automation).
- **Important symbols/config:** `IWebBrowser`, `IWebBrowserApp`, `IWebBrowser2`, `DWebBrowserEvents`, `DWebBrowserEvents2`, `IShellWindows`, `IShellUIHelper*`, `IShellNameSpace`, `ISearchAssistantOC*`, multiple coclasses.
- **Dependencies:** Imports `ocidl.idl`, `docobj.idl`; includes `olectl.h`, `exdispid.h`; relies on COM/OLE Automation types and DISPIDs.
- **Integration role:** Core typelib contract for IE/Explorer automation compatibility used by scripts, COM clients, and legacy apps.
- **Risks:** Extremely wide surface area; DISPID mismatches or signature drift can silently break automation/event sinks.
- **Study notes:** Treat `exdispid.h` as paired source of truth for event IDs and validate dual/dispatch inheritance behavior in generated artifacts.

## `sources/gaming/wine/include/exdispid.h`
- **Purpose:** Central DISPID constant definitions used by `exdisp.idl` event/method dispatch contracts.
- **Important symbols/config:** `DISPID_*` ranges for browser events, shell UI helper APIs, script error list, namespace events/ops.
- **Dependencies:** Consumed by `exdisp.idl` and any C/C++ code doing manual `IDispatch::Invoke`.
- **Integration role:** Stability anchor for COM automation binary compatibility.
- **Risks:** Any renumbering is breaking; coexistence of legacy and newer IDs requires careful backward compatibility.
- **Study notes:** Cross-check all DISPIDs referenced in `exdisp.idl` are present and numerically aligned.

## `sources/gaming/wine/include/exposeenums2managed.h`
- **Purpose:** Preprocessor bridge for enum/tag naming differences between managed/unmanaged build contexts.
- **Important symbols/config:** `MANAGED_ENUMS`, `TAG(x)`, `ENUM16`.
- **Dependencies:** Pure macro layer; intended inclusion by headers with enum/tag declarations.
- **Integration role:** Keeps source-compatible declarations across managed interop scenarios.
- **Risks:** Macro side effects if included in unexpected order/scope.
- **Study notes:** Audit include sites to ensure `MANAGED_ENUMS` is consistently defined where needed.

## `sources/gaming/wine/include/fci.h`
- **Purpose:** File Compression Interface (FCI) declarations for creating CAB archives.
- **Important symbols/config:** `ERF`, `TCOMP` bitfields/macros, `FCIERROR`, `CCAB`, callback typedef set (`PFNFCI*`), `FCICreate/FCIAddFile/...`.
- **Dependencies:** `basetsd.h`, calling conventions, packing control (`#pragma pack(push,4)` on non-`_WIN64`).
- **Integration role:** Public contract for CAB creation APIs in setup/installer tooling compatibility.
- **Risks:** Callback ABI/calling convention mismatches and structure packing differences can corrupt runtime behavior.
- **Study notes:** Compare with `fdi.h` shared block guarded by `INCLUDED_TYPES_FCI_FDI` to avoid duplicate-definition drift.

## `sources/gaming/wine/include/fdi.h`
- **Purpose:** File Decompression Interface (FDI) declarations for reading/extracting CAB archives.
- **Important symbols/config:** `FDIERROR`, `FDICABINETINFO`, `FDIDECRYPT`, `FDINOTIFICATION`, `PFNFDINOTIFY`, `FDICreate/FDICopy/FDIIsCabinet/...`.
- **Dependencies:** Same shared FCI/FDI type block and packing pragmas; extra packed `FDISPILLFILE` with `#pragma pack(push,1)`.
- **Integration role:** Compatibility surface for cabinet extraction and notification-driven install flows.
- **Risks:** Decrypt/notify callback contracts are complex and easy to misuse; packing-sensitive structs are high-risk ABI points.
- **Study notes:** Validate notification sequencing (`fdint*`) against expected Windows behavior during multi-cab flows.

## `sources/gaming/wine/include/featurestagingapi.h`
- **Purpose:** Minimal feature-staging API declarations (feature usage recording and related enums/types).
- **Important symbols/config:** `FEATURE_STATE_CHANGE_SUBSCRIPTION`, `FEATURE_STATE_CHANGE_CALLBACK`, `FEATURE_CHANGE_TIME`, `FEATURE_ENABLED_STATE`, `RecordFeatureUsage`.
- **Dependencies:** Windows base macros/types (`DECLARE_HANDLE`, `WINAPI`, integer types).
- **Integration role:** Enables apps expecting this newer Windows header surface to compile/link.
- **Risks:** Sparse API surface suggests partial implementation expectations; consumers may expect additional staging APIs not declared here.
- **Study notes:** Confirm downstream code only relies on `RecordFeatureUsage` + enums, not broader Feature Management APIs.

## `sources/gaming/wine/include/fibersapi.h`
- **Purpose:** Declares Fiber Local Storage APIs and thread-fiber query.
- **Important symbols/config:** `FlsAlloc`, `FlsFree`, `FlsGetValue`, `FlsSetValue`, `IsThreadAFiber`.
- **Dependencies:** `minwindef.h`, `PFLS_CALLBACK_FUNCTION`.
- **Integration role:** Lightweight wrapper header for fiber/FLS APIs used by modern runtimes/libs.
- **Risks:** Missing broader fiber APIs in this header may confuse users expecting full fibers surface (conversion/switching APIs are elsewhere).
- **Study notes:** Confirm include layering with `winbase.h`/`processthreadsapi.h` in call sites.

## `sources/gaming/wine/include/fileapi.h`
- **Purpose:** Declares a small subset of file API additions.
- **Important symbols/config:** `CREATEFILE2_EXTENDED_PARAMETERS`, `CreateFile2`, `FindFirstFileNameW`, `GetTempPath2A/W`.
- **Dependencies:** Windows base types (`DWORD`, `HANDLE`, `LPSECURITY_ATTRIBUTES`, `WCHAR`).
- **Integration role:** Compatibility for apps targeting post-`CreateFileW` era APIs.
- **Risks:** `CreateFile2` parameter struct versioning relies on correct `dwSize`; partial header surface may hide related APIs elsewhere.
- **Study notes:** Verify interaction with `winbase` declarations to avoid duplicate/ordering issues.

## `sources/gaming/wine/include/filter.idl`
- **Purpose:** Defines `IFilter` COM interface used by indexing/filtering pipelines.
- **Important symbols/config:** `FULLPROPSPEC`, enums (`IFILTER_INIT`, `IFILTER_FLAGS`, `CHUNKSTATE`, `CHUNK_BREAKTYPE`), structs (`FILTERREGION`, `STAT_CHUNK`), methods (`Init`, `GetChunk`, `GetText`, `GetValue`, local `BindRegion`).
- **Dependencies:** Imports `unknwn.idl`, `objidl.idl`, `propidl.idl`.
- **Integration role:** Search/indexing compatibility layer for document text/property extraction.
- **Risks:** `GetText`/`GetValue` buffer and allocation ownership semantics are error-prone; `BindRegion` marked `[local]` is non-RPC.
- **Study notes:** Focus on `SCODE` return conventions (`FILTER_E_*` patterns) during implementation review.

## `sources/gaming/wine/include/fltdefs.h`
- **Purpose:** Packet filtering interface definitions from mingw runtime style header.
- **Important symbols/config:** Filter/global enums, `PF_FILTER_DESCRIPTOR`, `PF_INTERFACE_STATS`, late-bind/log structs, `Pf*` API prototypes, protocol macros.
- **Dependencies:** Windows types/macros (`PVOID`, `DWORD`, `WINAPI`, `LARGE_INTEGER`, `MAKELONG`).
- **Integration role:** Legacy packet filter API compatibility for networking tools.
- **Risks:** Old API with likely limited runtime support; pointer/size math macro `FILTERSIZE` and variable-tail structs can be misuse hotspots.
- **Study notes:** Determine which `Pf*` functions are actually implemented in Wine vs header-only compatibility.

## `sources/gaming/wine/include/fontsub.h`
- **Purpose:** Declares font subsetting/packaging API (`CreateFontPackage`) and allocator callbacks.
- **Important symbols/config:** `CFP_ALLOCPROC`, `CFP_REALLOCPROC`, `CFP_FREEPROC`, `TTFCFP_*` constants, `ERR_GENERIC/ERR_MEM`.
- **Dependencies:** CRT types (`size_t`), Windows integer types and calling convention.
- **Integration role:** Supports apps/tools that subset/compress TrueType collections.
- **Risks:** Single large API with many parameters; high chance of caller misuse (flags/encoding/platform/keep-list combinations).
- **Study notes:** Document valid flag combinations and memory ownership for `dest` buffer in implementation notes.

## `sources/gaming/wine/include/fusion.idl`
- **Purpose:** Defines .NET Fusion/GAC COM interfaces and helper exports for assembly cache/name/enumeration operations.
- **Important symbols/config:** `IAssemblyCache`, `IAssemblyCacheItem`, `IAssemblyName`, `IAssemblyEnum`, enums (`ASM_CACHE_FLAGS`, `PEKIND`, `ASM_NAME`, `ASM_CMP_FLAGS`, etc.), `CreateAssembly*`/`GetCachePath` exports.
- **Dependencies:** Imports `objidl.idl`; heavy COM + `IStream` + string-based identity APIs.
- **Integration role:** Critical for managed app compatibility around assembly binding, GAC operations, identity parsing/comparison.
- **Risks:** Behavior-sensitive API; subtle differences in assembly identity parsing/comparison can break installers/runtime binding.
- **Study notes:** Prioritize parity for `GetDisplayName`/`IsEqual`/`CreateAssemblyNameObject` semantics and uninstall/install disposition codes.

## `sources/gaming/wine/include/gameinput.idl`
- **Purpose:** Major GameInput API contract with versioned v0/v1/v2 structs, enums, callbacks, COM interfaces, and creation entry points.
- **Important symbols/config:** `GAMEINPUT_API_VERSION`, `GAMEINPUT_NAME` macro indirection, large enum/type catalog, `v0_/v1_/v2_IGameInput*` interfaces, `GameInputCreate`, HRESULT constants.
- **Dependencies:** `unknwn.idl`, C runtime integer/bool headers via `cpp_quote`, COM/IUnknown, GUID definitions.
- **Integration role:** Modern game input compatibility layer spanning controllers, sensors, raw HID reports, force feedback, haptics, callback dispatch.
- **Risks:** Very high ABI complexity; versioned type aliases and macro-renamed symbols can easily desynchronize C/C++ consumers or Wine-internal builds.
- **Study notes:** Track per-version deltas (especially device info and callbacks), and validate `__WINESRC__` guard behavior preventing unsuffixed internal usage.

## `sources/gaming/wine/include/gameux.idl`
- **Purpose:** COM type library for Game Explorer/Game Statistics APIs.
- **Important symbols/config:** `IGameExplorer`, `IGameExplorer2`, `IGameStatistics`, `IGameStatisticsMgr`, enums for install scope and stats open modes/results, `GameExplorer`/`GameStatistics` coclasses.
- **Dependencies:** Imports `oaidl.idl`, `ocidl.idl`, `shobjidl.idl`; uses automation and COM class registration metadata.
- **Integration role:** Compatibility for legacy Windows game shell integration and per-game statistics storage.
- **Risks:** Mostly legacy; behavior around GUID instance IDs and stats persistence can still affect older titles/installers.
- **Study notes:** Check `IGameExplorer` vs `IGameExplorer2` method overlap and migration path expectations.

## `sources/gaming/wine/include/gamingtcui.h`
- **Purpose:** Declares Gaming TCUI async-like UI APIs (player picker/profile card) and pending UI processing pump.
- **Important symbols/config:** `GameUICompletionRoutine`, `PlayerPickerUICompletionRoutine`, `ProcessPendingGameUI`, `ShowPlayerPickerUI`, `ShowProfileCardUI`.
- **Dependencies:** `windows.h`, `hstring.h`, `HSTRING`.
- **Integration role:** Xbox/Gaming UX integration compatibility for titles invoking these UX flows.
- **Risks:** Callback-driven lifecycle and `ProcessPendingGameUI` pumping model can deadlock/misorder if host integration is incomplete.
- **Study notes:** Verify threading expectations and callback invocation guarantees.

## `sources/gaming/wine/include/gdiplus.h`
- **Purpose:** Top-level GDI+ umbrella header; routes C++ and C consumers to consistent subheaders.
- **Important symbols/config:** C++ namespace wrapping (`Gdiplus`, `DllExports`), inclusion ordering of base/enums/types/init/imaging/effects/flat APIs.
- **Dependencies:** Multiple internal GDI+ headers (`gdiplus*` family).
- **Integration role:** Primary public include used by apps; enforces declaration cohesion.
- **Risks:** Include-order sensitivity; C++ namespace wrapping must match expected Microsoft header behavior.
- **Study notes:** Ensure parity between C++ and C include sets (same API availability, different wrappers).

## `sources/gaming/wine/include/gdiplusbase.h`
- **Purpose:** Defines C++ `GdiplusBase` allocator overrides routing `new/delete` through GDI+ allocators.
- **Important symbols/config:** `GdiplusBase` operators call `DllExports::GdipAlloc/GdipFree`.
- **Dependencies:** Requires C++ mode and `DllExports` namespace from `gdiplusmem.h` include path.
- **Integration role:** Common base class for GDI+ C++ wrappers to centralize memory ownership.
- **Risks:** If allocator functions differ from runtime allocation domain, cross-boundary frees can fail.
- **Study notes:** Confirm all wrapper classes that own memory inherit/adhere to this allocation strategy.

## `sources/gaming/wine/include/gdipluscolor.h`
- **Purpose:** Defines color channel flags and minimal `Color` type for C++/C.
- **Important symbols/config:** `ColorChannelFlags`, C++ `class Color` (`GetValue`/`SetValue` only), C `struct Color`.
- **Dependencies:** `ARGB` typedef from other GDI+ type headers.
- **Integration role:** Basic color primitive used across image/brush/effect APIs.
- **Risks:** C++ class is intentionally incomplete (“missing methods” comment), so API surface may lag native expectations.
- **Study notes:** Noted obvious typo in copyright year (`2808`), likely harmless but signals file needs cleanup review.

## `sources/gaming/wine/include/gdipluscolormatrix.h`
- **Purpose:** Color transform data structures/enums for image attribute manipulation and histograms.
- **Important symbols/config:** `ColorMatrix`, `ColorMatrixFlags`, `ColorAdjustType`, `ColorMap`, `HistogramFormat`, `ColorChannelLUT`.
- **Dependencies:** Uses `REAL`, `BYTE`, and `Color` type from other GDI+ headers.
- **Integration role:** Backing types for APIs like `GdipSetImageAttributesColorMatrix`/LUT operations.
- **Risks:** Binary layout of `ColorMatrix` and LUT arrays must stay exact for interop.
- **Study notes:** Verify enum numeric values match Windows when troubleshooting rendering differences.

## `sources/gaming/wine/include/gdipluseffects.h`
- **Purpose:** Declares effect GUIDs, parameter structs, and basic effect create/delete flat APIs.
- **Important symbols/config:** `*EffectGuid` constants (blur/sharpen/colorcurve/etc.), params structs (`BlurParams`, `ColorLUTParams`, etc.), `GdipCreateEffect`, `GdipDeleteEffect`.
- **Dependencies:** Depends on types from `gdiplusgpstubs.h`/`gdipluscolormatrix.h` (`CGpEffect`, `ColorChannelLUT`, `RECT`, `INT`).
- **Integration role:** Effect metadata and minimal API surface used by newer GDI+ effect workflows.
- **Risks:** Parameter struct packing and expected ranges are not enforced here; runtime validation must be strict.
- **Study notes:** Check consistency with corresponding flat API functions in `gdiplusflat.h` (`GdipSetEffectParameters`).

## `sources/gaming/wine/include/gdiplusenums.h`
- **Purpose:** Central enumeration catalog for GDI+ (drawing, text, codecs, metafile records, quality modes, etc.).
- **Important symbols/config:** Large set of enums (`Unit`, `SmoothingMode`, `StringFormatFlags`, `HatchStyle`, `EmfPlusRecordType`, etc.), record mapping macros.
- **Dependencies:** Requires many GDI/EMF/WMF constants (`META_*`, `EMR_*`).
- **Integration role:** Shared numeric contract for all GDI+ C/C++ API layers.
- **Risks:** Numeric mismatch is high-impact; especially `EmfPlusRecordType` mapping and alias semantics.
- **Study notes:** Use this file as canonical enum values when debugging cross-platform rendering behavior.

## `sources/gaming/wine/include/gdiplusflat.h`
- **Purpose:** Huge flat C API declaration surface for GDI+ operations (bitmap, graphics, paths, image codecs, brushes, pens, regions, metafiles, etc.).
- **Important symbols/config:** `WINGDIPAPI`, `GDIPCONST`, hundreds of `Gdip*` prototypes mirroring native GDI+ exports.
- **Dependencies:** Relies on virtually all GDI+ type headers and stub types (`Gp*`, enums, structs, callbacks).
- **Integration role:** ABI-defining header for linking against GDI+ implementation; foundation for C++ wrapper methods.
- **Risks:** Breadth makes drift likely; duplicate/typo declarations or missing functions can cause subtle compile/link/runtime incompatibilities.
- **Study notes:** Keep function signatures synchronized with native SDK; prioritize automated signature diff checks.

## `sources/gaming/wine/include/gdiplusgpstubs.h`
- **Purpose:** Declares forward/stub `Gp*` types and typedef aliases bridging flat API and higher-level wrappers.
- **Important symbols/config:** C++ empty/stub classes (`GpGraphics`, `GpImage`, etc.), C `typedef struct` forward declarations, alias typedefs (`GpStatus`, `GpUnit`, etc.).
- **Dependencies:** Requires prior enums/types (`Status`, `Unit`, `PointF`, etc.).
- **Integration role:** Type glue enabling compilation without full class definitions while preserving signatures.
- **Risks:** Alias/type mismatches ripple across all flat API declarations; C++ stub inheritance relationships must stay compatible.
- **Study notes:** Validate that every `Gp*` type used in `gdiplusflat.h` has a corresponding stub/forward declaration here.

