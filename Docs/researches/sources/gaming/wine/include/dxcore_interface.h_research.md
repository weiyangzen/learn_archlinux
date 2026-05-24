# Research: sources/gaming/wine/include/dxcore_interface.h

Source group: `group-019932-eefaec0dacb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/dwrite_3.idl`
- **Purpose:** DirectWrite v3+ contract surface for Wine/WIDL: variable fonts, downloadable/remote fonts, color glyph paint trees (COLR v0/v1), newer text layout/format APIs, and factory/interface version ladder up to `IDWriteFactory8` / `IDWriteFontFace7`.
- **Important symbols/config:**
  - Enums/structs for variable fonts: `DWRITE_FONT_AXIS_*`, `DWRITE_FONT_PROPERTY*`, `DWRITE_FONT_FAMILY_MODEL`.
  - Remote/download flow: `DWRITE_LOCALITY`, `IDWriteFontDownloadQueue`, `IDWriteRemoteFontFileLoader/Stream`, `IDWriteAsyncResult`.
  - Color glyph painting: `DWRITE_PAINT_TYPE`, `DWRITE_PAINT_ELEMENT`, `IDWritePaintReader`, `DWRITE_PAINT_FEATURE_LEVEL`.
  - API evolution chain: `IDWriteFontSet{,1,2,3,4}`, `IDWriteFactory{3..8}`, `IDWriteTextFormat{2,3}`, `IDWriteTextLayout{3,4}`.
  - WIDL compatibility shims via `cpp_quote` and guarded typedefs (`FONTSIGNATURE`, `D2D1_GRADIENT_STOP`, macro helpers).
- **Dependencies:** Imports `dwrite_2.idl`; references many prior DirectWrite/Direct2D/Win32 types (`IDWrite*` base interfaces, `D2D_RECT_F`, `DWRITE_MATRIX`, `FILETIME`, `HANDLE`).
- **Integration role:** Core ABI-definition file consumed by Wine headers/generated stubs so apps expecting newer Windows DirectWrite COM vtables can compile/run.
- **Risks:** Very high ABI sensitivity (method order comments explicitly preserve vtable compatibility); duplicated GUID/typedef guards can drift; union-heavy paint structs are layout-critical.
- **Study notes:** Track interface inheritance carefully (which version adds which method); verify local/remote font methods against runtime support; treat “reversed order for compatibility” comments as non-negotiable.

### `sources/gaming/wine/include/dxcore.h`
- **Purpose:** Thin public entry header for DXCore factory creation.
- **Important symbols/config:** `DXCoreCreateAdapterFactory(REFIID, void**)` + C++ template overload using `IID_PPV_ARGS`.
- **Dependencies:** Includes `dxcore_interface.h`.
- **Integration role:** Convenience API parity with Windows SDK for obtaining `IDXCoreAdapterFactory`.
- **Risks:** Minimal; wrong include order or missing COM macros can break template overload.
- **Study notes:** Real contract lives in `dxcore_interface.h`.

### `sources/gaming/wine/include/dxcore_interface.h`
- **Purpose:** Full DXCore COM interface/type definitions (adapter enumeration, properties/state, notifications).
- **Important symbols/config:**
  - Enums: `DXCoreAdapterProperty`, `DXCoreAdapterState`, `DXCoreAdapterPreference`, `DXCoreNotificationType`.
  - Interfaces: `IDXCoreAdapter`, `IDXCoreAdapterList`, `IDXCoreAdapterFactory`.
  - GUIDs for interfaces + adapter attribute filters (`D3D11_GRAPHICS`, `D3D12_GRAPHICS`, `D3D12_CORE_COMPUTE`).
  - C/C++ dual-mode helpers (`DECLARE_ENUM_CLASS`, `REFLUID`, method templates, CINTERFACE macros).
- **Dependencies:** `ole2.h`, standard integer headers, COM macros/types.
- **Integration role:** DXCore adapter-selection path for modern GPU discovery outside classic DXGI flow.
- **Risks:** ABI/macros differ between C and C++; buffer-size based property/state calls are error-prone.
- **Study notes:** Validate size/type passed to `GetProperty`/`QueryState`; notification cookie lifecycle is important.

### `sources/gaming/wine/include/dxdiag.h`
- **Purpose:** DXDiag COM API definitions.
- **Important symbols/config:** `DXDIAG_INIT_PARAMS`, `IDxDiagProvider`, `IDxDiagContainer`, `DXDIAG_DX9_SDK_VERSION`, `DXDIAG_E_INSUFFICIENT_BUFFER`.
- **Dependencies:** `ole2.h`, `VARIANT`, COM GUID machinery.
- **Integration role:** Exposes system diagnostics tree used by legacy DirectX diagnostics tooling/apps.
- **Risks:** String buffer APIs (`Enum*Names`) require correct sizing; COM tree traversal can fail silently on partial impls.
- **Study notes:** Typical flow is provider initialize -> root container -> enumerate child containers/properties.

### `sources/gaming/wine/include/dxerr8.h`
- **Purpose:** DirectX 8 error-string/trace helper declarations.
- **Important symbols/config:** `DXGetErrorString8[A/W]`, `DXGetErrorDescription8[A/W]`, `DXTrace[A/W]`, debug-only `DXTRACE_*` macros.
- **Dependencies:** Win32 types/macros (`HRESULT`, `DWORD`, `WCHAR`, `WINELIB_NAME_AW`).
- **Integration role:** Compatibility shim for legacy debug/error-reporting code.
- **Risks:** Macro behavior changes between debug/release; some macros evaluate to constants/`hr`.
- **Study notes:** Prefer explicit `A/W` in mixed-charset builds.

### `sources/gaming/wine/include/dxerr9.h`
- **Purpose:** Same pattern as `dxerr8.h` for DirectX 9 naming.
- **Important symbols/config:** `DXGetErrorString9*`, `DXGetErrorDescription9*`, `DXTrace*`, `DXTRACE_*`.
- **Dependencies/Integration/Risks/Study notes:** Same as DXErr8, with DX9 symbol names.

### `sources/gaming/wine/include/dxfile.h`
- **Purpose:** Legacy DirectX `.x` file COM API (load/save/enumerate data/templates/binaries).
- **Important symbols/config:**
  - Load options/formats: `DXFILEFORMAT_*`, `DXFILELOAD_*`, `DXFILELOADRESOURCE`, `DXFILELOADMEMORY`.
  - Interfaces: `IDirectXFile*` family (enum/save/object/data/reference/binary).
  - Factory: `DirectXFileCreate`.
  - Error facility/codes: `MAKE_DDHRESULT`, `DXFILEERR_*`.
- **Dependencies:** `objbase.h`, `winnt.h`, COM types, GUID definitions.
- **Integration role:** Supports old D3D asset pipelines/tools expecting DirectXFile COM.
- **Risks:** Deprecated API with many edge cases; textual/binary/compressed parsing and template registration are fragile.
- **Study notes:** Pay attention to ownership and traversal (`GetNextObject`, `Resolve`, `Read`) semantics.

### `sources/gaming/wine/include/dxgi.idl`
- **Purpose:** Base DXGI ABI definitions: adapters/outputs/surfaces/resources/swapchains/factories/devices.
- **Important symbols/config:**
  - Foundational enums/flags: `DXGI_SWAP_EFFECT`, `DXGI_SWAP_CHAIN_FLAG`, `DXGI_USAGE`, `DXGI_PRESENT_*`.
  - Core structs: `DXGI_*_DESC`, `DXGI_FRAME_STATISTICS`, `DXGI_MAPPED_RECT`.
  - Interfaces: `IDXGIObject`, `IDXGIAdapter`, `IDXGIOutput`, `IDXGISwapChain`, `IDXGIFactory`, `IDXGIDevice` + v1 (`IDXGIAdapter1`, `IDXGIFactory1`, `IDXGIDevice1`).
  - Entry points: `CreateDXGIFactory`, `CreateDXGIFactory1`.
- **Dependencies:** `oaidl.idl`, `ocidl.idl`, `dxgitype.idl`.
- **Integration role:** Central graphics interop contract for D3D runtimes and window presentation.
- **Risks:** COM/vtable stability and flag semantics directly impact rendering/present behavior.
- **Study notes:** This is the baseline imported by later `dxgi1_x.idl` extensions.

### `sources/gaming/wine/include/dxgi1_2.idl`
- **Purpose:** DXGI 1.2 extensions (desktop duplication, newer swapchain model, offer/reclaim resources).
- **Important symbols/config:** `IDXGIOutputDuplication`, `IDXGISwapChain1`, `IDXGIFactory2`, `IDXGIDevice2`, `IDXGIResource1`, `DXGI_SWAP_CHAIN_DESC1`, `Present1` params, stereo/occlusion registration APIs.
- **Dependencies:** Imports `dxgi.idl`.
- **Integration role:** Enables modern composition path and screen capture APIs used by many apps.
- **Risks:** Duplication APIs have strict frame acquire/release sequencing; present dirty-rect parameters easy to misuse.
- **Study notes:** Distinguish legacy `CreateSwapChain` from `CreateSwapChainForHwnd/CoreWindow/Composition`.

### `sources/gaming/wine/include/dxgi1_3.idl`
- **Purpose:** DXGI 1.3 additions for media/overlay and frame-latency control.
- **Important symbols/config:** `IDXGISwapChain2`, `IDXGIDevice3::Trim`, `IDXGIFactory3`, `IDXGIFactoryMedia`, `IDXGISwapChainMedia`, `CreateDXGIFactory2`, `DXGIGetDebugInterface1`.
- **Dependencies:** `dxgi1_2.idl`.
- **Integration role:** Bridges DXGI with media pipelines and UWP-era presentation capabilities.
- **Risks:** Matrix/source-size/frame-latency interactions can be subtle; overlay support is hardware-dependent.
- **Study notes:** `Trim()` is a key memory-pressure hook for apps with suspend/background flows.

### `sources/gaming/wine/include/dxgi1_4.idl`
- **Purpose:** DXGI 1.4 additions for color space and video memory budgeting.
- **Important symbols/config:** `IDXGISwapChain3`, `IDXGIAdapter3` (memory budget/query/reservation + notifications), `IDXGIFactory4` (`EnumAdapterByLuid`, `EnumWarpAdapter`), `DXGI_QUERY_VIDEO_MEMORY_INFO`.
- **Dependencies:** `dxgi1_3.idl`.
- **Integration role:** Needed by D3D12-era memory management and HDR/color-space negotiation.
- **Risks:** Budget/reservation APIs are policy-sensitive; incorrect assumptions can cause instability/perf regressions.
- **Study notes:** `ResizeBuffers1` and node masks matter for multi-adapter/multi-node scenarios.

### `sources/gaming/wine/include/dxgi1_5.idl`
- **Purpose:** DXGI 1.5 additions around HDR metadata, enhanced duplication, reclaim/offer behavior.
- **Important symbols/config:** `IDXGIOutput5::DuplicateOutput1`, `IDXGISwapChain4::SetHDRMetaData`, `IDXGIDevice4::OfferResources1/ReclaimResources1`, `IDXGIFactory5::CheckFeatureSupport`, `DXGI_FEATURE_PRESENT_ALLOW_TEARING`.
- **Dependencies:** `dxgi1_4.idl`.
- **Integration role:** Introduces app-visible HDR and tearing feature query path.
- **Risks:** HDR metadata struct/type mismatches can break output behavior; reclaim result handling must branch correctly.
- **Study notes:** Feature probing via `CheckFeatureSupport` should gate runtime behavior.

### `sources/gaming/wine/include/dxgi1_6.idl`
- **Purpose:** DXGI 1.6 for GPU preference enumeration and newer adapter/output descriptors.
- **Important symbols/config:** `IDXGIFactory6::EnumAdapterByGpuPreference`, `IDXGIFactory7::RegisterAdaptersChangedEvent`, `IDXGIAdapter4::GetDesc3`, `IDXGIOutput6::GetDesc1`, `DXGI_GPU_PREFERENCE`, `DXGI_ADAPTER_FLAG3`.
- **Dependencies:** `dxgi1_5.idl`.
- **Integration role:** Enables explicit low-power/high-performance adapter selection and hotplug-change signaling.
- **Risks:** Adapter preference doesn’t guarantee capability parity; dynamic adapter-change events require robust reinit.
- **Study notes:** Useful for laptop hybrid-GPU policies and modern engine adapter picking.

### `sources/gaming/wine/include/dxgicommon.idl`
- **Purpose:** Shared DXGI common primitives.
- **Important symbols/config:** `DXGI_COLOR_SPACE_TYPE`, `DXGI_SAMPLE_DESC`, `DXGI_RATIONAL`, multisample pattern constants.
- **Dependencies:** none external in file, but consumed broadly by DXGI headers.
- **Integration role:** Cross-version shared type anchor.
- **Risks:** Enum value mismatches would propagate widely.
- **Study notes:** `DXGI_COLOR_SPACE_TYPE` underpins HDR/color-space APIs in later DXGI versions.

### `sources/gaming/wine/include/dxgidebug.idl`
- **Purpose:** DXGI debugging/info-queue interfaces and constants.
- **Important symbols/config:** `IDXGIInfoQueue`, `IDXGIDebug`, `IDXGIDebug1`, `DXGIGetDebugInterface`, producer GUIDs (`DXGI_DEBUG_*`), filter/message structures.
- **Dependencies:** `oaidl.idl`.
- **Integration role:** Developer diagnostics, live object reporting, debug message filtering/break conditions.
- **Risks:** Message buffer sizing (`GetMessage`) and filter stack management can be error-prone.
- **Study notes:** Useful when validating Wine DXGI behavior against native app debug expectations.

### `sources/gaming/wine/include/dxgiformat.idl`
- **Purpose:** Canonical `DXGI_FORMAT` enum list.
- **Important symbols/config:** Full format catalog (`R8G8B8A8`, BCn, depth/stencil, YUV, HDR, etc.), sentinel `DXGI_FORMAT_FORCE_UINT`.
- **Dependencies:** none in file; consumed by DXGI/D3D APIs.
- **Integration role:** Fundamental format ABI shared across graphics/video stack.
- **Risks:** Numeric value drift is catastrophic for format negotiation.
- **Study notes:** Includes gaps/reserved ranges; consumers should not assume contiguity.

### `sources/gaming/wine/include/dxgitype.idl`
- **Purpose:** Higher-level DXGI display/mode/gamma type definitions.
- **Important symbols/config:** `DXGI_MODE_DESC`, `DXGI_MODE_ROTATION`, `DXGI_MODE_SCALING`, `DXGI_GAMMA_CONTROL(_CAPABILITIES)`, `DXGI_RGBA`.
- **Dependencies:** imports `dxgicommon.idl`, `dxgiformat.idl`.
- **Integration role:** Shared mode/display metadata for adapter/output APIs.
- **Risks:** Struct layout + array sizes (e.g., gamma curves) are ABI critical.
- **Study notes:** `D3DCOLORVALUE` guard avoids duplicate definition collisions.

### `sources/gaming/wine/include/dxva.h`
- **Purpose:** Legacy DXVA codec GUIDs and decode parameter structs (including modern HEVC/VPx/AV1 blocks).
- **Important symbols/config:**
  - Huge set of decode mode GUIDs (`DXVA_Mode*` for MPEG/H264/HEVC/VP8/VP9/AV1/etc.).
  - Packed bitfield-heavy decode structs (`DXVA_PicParams_H264/HEVC/VP9/VP8/AV1`, slices, status blocks).
  - Extended format enums (`DXVA_Video*` colorimetry/range).
  - `#pragma pack(push,1)` around critical wire structs.
- **Dependencies:** Win32 integer/GUID types.
- **Integration role:** Shared decoder contract used by video acceleration stacks and media frameworks.
- **Risks:** Bitfield packing/endianness/compiler differences are major compatibility hazards; codec struct evolution is complex.
- **Study notes:** Treat this as ABI/spec mirror, not business-logic code; verify packing assumptions in every compiler path.

### `sources/gaming/wine/include/dxva2api.idl`
- **Purpose:** DXVA2 COM APIs over D3D9 for decode/video processing services.
- **Important symbols/config:**
  - Mode GUID aliases (`DXVA2_Mode*`) and DXVA2-specific HRESULTs.
  - Core structs: `DXVA2_ConfigPictureDecode`, `DXVA2_VideoDesc`, decode execute params, processor caps/values.
  - Interfaces (under `_D3D9_H_`): `IDirect3DDeviceManager9`, `IDirectXVideoDecoderService`, `IDirectXVideoDecoder`, `IDirectXVideoProcessorService`, `IDirectXVideoProcessor`.
  - Utility inline conversions (`DXVA2_Fixed32OpaqueAlpha`, float<->fixed).
- **Dependencies:** `unknwn.idl`; D3D9-type availability gate via `_D3D9_H_`.
- **Integration role:** Legacy but still-used hardware decode and video processing path.
- **Risks:** Conditional interface exposure can confuse include order; service/device handle lifecycle mistakes are common.
- **Study notes:** Device manager reset/open/lock/unlock flow is central for stable DXVA2 usage.

### `sources/gaming/wine/include/dxvahd.idl`
- **Purpose:** DXVA-HD API definitions for high-definition video processor device/pipeline.
- **Important symbols/config:** `IDXVAHD_Device`, `IDXVAHD_VideoProcessor`, `DXVAHD_CreateDevice`, stream/blt state enums, caps structs (`DXVAHD_VPDEVCAPS`, `DXVAHD_VPCAPS`).
- **Dependencies:** `unknwn.idl`; D3D9Ex surface/device typedefs.
- **Integration role:** Advanced video post-processing path (scaling/deinterlacing/color/filter states).
- **Risks:** Many state-setting calls are loosely typed (`UINT size, void*`), making misuse easy.
- **Study notes:** Enumerate caps before assuming stream count/filter support.

### `sources/gaming/wine/include/dyngraph.idl`
- **Purpose:** DirectShow dynamic graph reconfiguration interfaces.
- **Important symbols/config:** `IPinConnection`, `IPinFlowControl`, `IGraphConfig`, `IGraphConfigCallback`, `IFilterChain`; reconnect/block flags enums.
- **Dependencies:** DirectShow core types (`IPin`, `IBaseFilter`, `AM_MEDIA_TYPE`, `REFERENCE_TIME`).
- **Integration role:** Runtime graph retuning without full stop/rebuild.
- **Risks:** Live reconnection can race with streaming; abort handles and blocking semantics are subtle.
- **Study notes:** `Reconfigure` callback contract is key for safe graph edits.

### `sources/gaming/wine/include/endpointvolume.idl`
- **Purpose:** WASAPI endpoint volume/mute control and notifications.
- **Important symbols/config:** `IAudioEndpointVolume`, `IAudioEndpointVolumeEx`, `IAudioEndpointVolumeCallback`, `AUDIO_VOLUME_NOTIFICATION_DATA`, hardware support flags.
- **Dependencies:** `unknwn.idl`, `devicetopology.idl`.
- **Integration role:** Per-endpoint master/channel volume API used by multimedia apps/control panels.
- **Risks:** Callback reentrancy and event-context GUID handling can cause feedback loops.
- **Study notes:** Use event-context GUIDs to suppress self-originated notification churn.

### `sources/gaming/wine/include/errhandlingapi.h`
- **Purpose:** Declares fail-fast API.
- **Important symbols/config:** `RaiseFailFastException(EXCEPTION_RECORD*, CONTEXT*, DWORD)`.
- **Dependencies:** WinBase types/macros.
- **Integration role:** Modern crash path compatibility for apps expecting explicit fail-fast semantics.
- **Risks:** Minimal header-wise; runtime semantics are high impact.
- **Study notes:** No extra constants here; only prototype exposure.

### `sources/gaming/wine/include/errlup.idl`
- **Purpose:** COM `IErrorLookup` interface for mapping HRESULTs to descriptive/help info.
- **Important symbols/config:** `GetErrorDescription`, `GetHelpInfo`, `ReleaseErrors` plus `[call_as]` remote variants.
- **Dependencies:** OLE Automation types (`DISPPARAMS`, `BSTR`, `IErrorInfo`, `LCID`).
- **Integration role:** Error text/help resolution layer for COM/OLE automation scenarios.
- **Risks:** Local vs remote method pairing must stay consistent for marshaling.
- **Study notes:** `dwLookupID`/dynamic IDs indicate provider-specific lookup tables.

### `sources/gaming/wine/include/errorrep.h`
- **Purpose:** Fault reporting API declarations (`faultrep.dll` surface).
- **Important symbols/config:** `EFaultRepRetVal`, `ReportFault`, `AddERExcludedApplication[A/W]`.
- **Dependencies:** exception-pointer and Win32 string types.
- **Integration role:** Windows Error Reporting compatibility path.
- **Risks:** Header guard typo in comment (`ERORREP`) is harmless but notable.
- **Study notes:** Return enum includes debugger-launch and queue/headless outcomes.

### `sources/gaming/wine/include/errors.h`
- **Purpose:** Video-for-Windows / DirectShow error-text helper declarations.
- **Important symbols/config:** `AMGetErrorText[A/W]`, function pointer typedefs, `MAX_ERROR_TEXT_LEN`, includes `vfwmsgs.h`.
- **Dependencies:** Win32 types and VFW message definitions.
- **Integration role:** User-readable HRESULT translation in multimedia stack.
- **Risks:** Buffer length handling is caller responsibility.
- **Study notes:** `AMOVIEAPI` is defined empty here (compat macro placeholder).

### `sources/gaming/wine/include/errrec.idl`
- **Purpose:** COM `IErrorRecords` for structured multi-record OLE DB/COM error stacks.
- **Important symbols/config:** `ERRORINFO` struct, methods `AddErrorRecord`, `GetBasicErrorInfo`, `GetCustomErrorObject`, `GetErrorInfo`, `GetErrorParameters`, `GetRecordCount` + remote variants.
- **Dependencies:** `DISPPARAMS`, `IErrorInfo`, COM/OLE types.
- **Integration role:** Advanced error aggregation pipeline beyond single `IErrorInfo`.
- **Risks:** Marshaling/local-call dual definitions must match; record index handling correctness matters.
- **Study notes:** Includes SDK identifier masks (`IDENTIFIER_SDK_*`) via `cpp_quote`.

### `sources/gaming/wine/include/evcode.h`
- **Purpose:** DirectShow event code constants.
- **Important symbols/config:** `EC_*` event IDs (`EC_COMPLETE`, `EC_ERRORABORT`, `EC_VIDEO_SIZE_CHANGED`, etc.), base constants `EC_SYSTEMBASE`, `EC_USER`.
- **Dependencies:** none beyond basic preprocessor types.
- **Integration role:** Event notifications from filter graph managers/renderers.
- **Risks:** Some numeric overlaps/reuse across legacy contexts require careful interpretation by event source.
- **Study notes:** Handle as symbolic constants only; meaning comes from sender/filter docs.

### `sources/gaming/wine/include/eventtoken.idl`
- **Purpose:** Defines WinRT-style event registration token ABI.
- **Important symbols/config:** `struct EventRegistrationToken { __int64 value; }`.
- **Dependencies:** none.
- **Integration role:** Lightweight shared token type for add/remove event handler patterns.
- **Risks:** None significant; layout must remain 64-bit scalar.
- **Study notes:** Minimal, intentionally plain POD type.

### `sources/gaming/wine/include/evntprov.h`
- **Purpose:** ETW provider-side APIs and event descriptor/data structures.
- **Important symbols/config:** `EventRegister`, `EventWrite`, `EventWriteTransfer`, `EventEnabled`, `EVENT_DESCRIPTOR`, `EVENT_DATA_DESCRIPTOR`, `EVENT_FILTER_DESCRIPTOR`, `PENABLECALLBACK`.
- **Dependencies:** Win32 base/eventing types.
- **Integration role:** Runtime telemetry/logging provider interface compatibility.
- **Risks:** Pointer/size fields in descriptors are architecture-sensitive; provider callback logic can be tricky.
- **Study notes:** `EVENT_LEVEL_MIN/MAX` and `EVENT_INFO_CLASS` govern enable/filter behavior.

### `sources/gaming/wine/include/evntrace.h`
- **Purpose:** ETW controller/consumer/session management API declarations.
- **Important symbols/config:**
  - Session controls/flags: `StartTrace`, `ControlTrace`, `EnableTraceEx2`, mode flags (`EVENT_TRACE_*`).
  - Core structs: `EVENT_TRACE_HEADER`, `EVENT_TRACE`, `TRACE_LOGFILE_HEADER`, `EVENT_TRACE_PROPERTIES`, `ENABLE_TRACE_PARAMETERS`.
  - File/log callbacks and Unicode/ANSI dual structures/functions.
- **Dependencies:** `guiddef.h`, WMI/ETW types and calling conventions.
- **Integration role:** Full trace session orchestration and log consumption for diagnostics/perf tooling.
- **Risks:** Large flag surface and many variable-length structures; wrong buffer offsets cause hard failures.
- **Study notes:** Always size/init `EVENT_TRACE_PROPERTIES` carefully with logger/logfile name offsets.

### `sources/gaming/wine/include/evr.idl`
- **Purpose:** Enhanced Video Renderer (EVR) COM interfaces and Media Foundation video renderer creation APIs.
- **Important symbols/config:**
  - Interfaces: `IMFVideoPresenter`, `IEVRFilterConfig`, `IMFVideoRenderer`, `IMFVideoDisplayControl`, mixer/service lookup interfaces, `IMFDesiredSample`.
  - Enums: `MFVP_MESSAGE_TYPE`, `MF_SERVICE_LOOKUP_TYPE`, `MFVideoMixPrefs`, `MFVideoAspectRatioMode`.
  - Service GUIDs (`MR_VIDEO_RENDER_SERVICE`, etc.) and creation exports (`MFCreateVideoRenderer`, `MFCreateVideoMixer*`, etc.).
- **Dependencies:** `mfidl.idl`, `mftransform.idl`, `mediaobj.idl`, `strmif.idl`, COM base imports.
- **Integration role:** Key bridge between Media Foundation and renderer/mixer/presenter components.
- **Risks:** Multi-interface topology/service lookup contracts can break playback if any part is partially implemented.
- **Study notes:** Distinguish mixer vs presenter responsibilities; `IMFVideoDisplayControl` is central for app-side display manipulation.

