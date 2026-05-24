# Research: sources/gaming/wine/include/audiosessiontypes.h

Source group: `group-019913-336bef050279`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/Makefile.in`
- **Purpose:** Build manifest for Wine `include/`; enumerates installed headers/IDLs and selected WinMD metadata outputs.
- **Important symbols/config:** `SOURCES` (massive canonical header/IDL list), `INSTALL_LIB` (WinRT `.winmd` artifacts).
- **Dependencies:** Wine build system + WIDL/header install pipeline; content spans Win32, COM, D3D, multimedia, networking, ATL, etc.
- **Integration role:** Central contract for what SDK surface Wine exposes to internal/external consumers.
- **Risks:** Any missing/extra entry causes install/API drift; ordering/coverage mistakes can silently break downstream builds.
- **Study notes:** Treat this as API inventory and change-detection point; diff it first when investigating missing declarations.

### `sources/gaming/wine/include/accctrl.h`
- **Purpose:** Access-control model types/constants (trustees, explicit entries, inheritance, ACTRL rights).
- **Important symbols/config:** `SE_OBJECT_TYPE`, `TRUSTEE_*`, `EXPLICIT_ACCESS_*`, `ACTRL_*` right masks, `AccFree`.
- **Dependencies:** `wtypes.h`; consumed heavily by ACL APIs (`aclapi.h`).
- **Integration role:** Data contract for ACL construction/query APIs across files/services/registry/etc.
- **Risks:** A/W struct pairing and field typing must remain ABI-accurate; rights-mask misuse is easy.
- **Study notes:** Map `TRUSTEE_FORM` + `ptstrName` expectations before implementing setters/getters.

### `sources/gaming/wine/include/access.idl`
- **Purpose:** OLE DB `IAccessor` interface and accessor/binding status enums.
- **Important symbols/config:** `DBACCESSORFLAGSENUM`, `DBBINDSTATUSENUM`, `CreateAccessor/GetBindings/ReleaseAccessor`; `[local]` + `Remote*` via `[call_as]`.
- **Dependencies:** OLE DB base typedefs (`HACCESSOR`, `DBBINDING`, `DBCOUNTITEM`, `IErrorInfo`) from other IDLs.
- **Integration role:** Defines how providers/consumers describe row/parameter bindings.
- **Risks:** Local/remote signature divergence can break marshaling; `size_is` correctness is critical.
- **Study notes:** Validate wire methods (`Remote*`) when debugging cross-apartment OLE DB issues.

### `sources/gaming/wine/include/aclapi.h`
- **Purpose:** ACL/security descriptor function prototypes.
- **Important symbols/config:** `Get/SetNamedSecurityInfo*`, `SetEntriesInAcl*`, trustee builders, effective-rights APIs.
- **Dependencies:** `windows.h`, `accctrl.h`.
- **Integration role:** Public API surface mapping Windows ACL management behavior.
- **Risks:** Ownership/allocation semantics (`PSECURITY_DESCRIPTOR*`, ACL arrays) are error-prone.
- **Study notes:** Pair with `accctrl.h` to understand expected struct initialization patterns.

### `sources/gaming/wine/include/aclui.h`
- **Purpose:** Security property-sheet UI contracts and COM interfaces.
- **Important symbols/config:** `SI_OBJECT_INFO`, `SI_*` flags, `ISecurityInformation(1/2/3)`, `IEffectivePermission`, `CreateSecurityPage/EditSecurity*`.
- **Dependencies:** `objbase.h`, `commctrl.h`, `accctrl.h`.
- **Integration role:** Host-extension interface layer for ACL editor UI behavior.
- **Risks:** Interface completeness and GUID fidelity are mandatory for COM interop.
- **Study notes:** Start with `ISecurityInformation::GetSecurity/SetSecurity` lifecycle and page-type callbacks.

### `sources/gaming/wine/include/activation.idl`
- **Purpose:** WinRT activation contract.
- **Important symbols/config:** `IActivationFactory` (`ActivateInstance`), IID `00000035-...`.
- **Dependencies:** `inspectable.idl` (`IInspectable`).
- **Integration role:** Fundamental WinRT class activation entry point.
- **Risks:** Wrong inheritance/vtable order breaks all WinRT activations.
- **Study notes:** Cross-check with WinMD generation and class factory plumbing.

### `sources/gaming/wine/include/activaut.idl`
- **Purpose:** Active Script Author category GUID declarations.
- **Important symbols/config:** `CATID_ActiveScriptAuthor` via `cpp_quote` and `_NO_AUTHOR_GUIDS` guard.
- **Dependencies:** imports `ocidl.idl`, `oleidl.idl`, `oaidl.idl` unless `DO_NO_IMPORTS`.
- **Integration role:** Minimal compatibility shim for category-based script authoring discovery.
- **Risks:** Mostly compile-time include/guard behavior.
- **Study notes:** Tiny file; mainly GUID availability.

### `sources/gaming/wine/include/activdbg.idl`
- **Purpose:** Active Script debugging COM interfaces (32/64 variants).
- **Important symbols/config:** `IActiveScriptDebug32/64`, `IDebugApplication32/64`, many debug-document/thread interfaces; wrapper macros choosing 32 vs 64.
- **Dependencies:** `ocidl.idl`, `activscp.idl`; many forward declarations.
- **Integration role:** Script engine-host-debugger interoperability contract.
- **Risks:** 32/64 context-cookie width mismatches; many placeholder forward-declared interfaces imply partial coverage risk.
- **Study notes:** Track wrapper macros (`IActiveScriptDebug`, `IDebugApplication`) when diagnosing architecture-specific bugs.

### `sources/gaming/wine/include/activeds.h`
- **Purpose:** Aggregator include for ADSI-related headers.
- **Important symbols/config:** Includes `iads.h`, `adshlp.h`, `adserr.h`.
- **Dependencies:** Those three headers provide interfaces/helpers/errors.
- **Integration role:** Convenience umbrella matching Windows `activeds.h`.
- **Risks:** None beyond transitive include expectations.
- **Study notes:** Use as entry header for ADSI APIs in consumer code.

### `sources/gaming/wine/include/activscp.idl`
- **Purpose:** Core Active Scripting interfaces and constants.
- **Important symbols/config:** `IActiveScript`, `IActiveScriptSite`, parse interfaces (`IActiveScriptParse*`), script state/enums, CATID GUIDs, many `SCRIPTPROP_*`/flag macros.
- **Dependencies:** OLE automation IDLs (`ocidl/oleidl/oaidl`).
- **Integration role:** Primary scripting engine host contract (VBScript/JScript style).
- **Risks:** Extensive 32/64 dual-interface macros; typo-sensitive constants and flag compatibility.
- **Study notes:** Focus on host-engine lifecycle: `SetScriptSite` -> `SetScriptState` -> parse -> callbacks.

### `sources/gaming/wine/include/adserr.h`
- **Purpose:** ADSI HRESULT definitions.
- **Important symbols/config:** `E_ADS_*`, `S_ADS_*`, `_HRESULT_TYPEDEF_` handling for RC/non-RC.
- **Dependencies:** `HRESULT` type context.
- **Integration role:** Standardized ADSI error/status reporting.
- **Risks:** Numeric code mismatches would break app error handling.
- **Study notes:** Keep as lookup table; no behavior logic here.

### `sources/gaming/wine/include/adshlp.h`
- **Purpose:** ADSI helper memory/object utility APIs.
- **Important symbols/config:** `AllocADsMem/FreeADsMem`, `AllocADsStr/FreeADsStr`, `ADsGetObject`, `ADsOpenObject`, enumeration helpers.
- **Dependencies:** ADSI interfaces/types (`IADsContainer`, `IEnumVARIANT`, `VARIANT`, `REFIID`).
- **Integration role:** Utility layer around ADSI COM object retrieval and data conversion.
- **Risks:** Memory ownership conventions are critical.
- **Study notes:** Track which APIs return caller-freed buffers vs COM-managed objects.

### `sources/gaming/wine/include/advpub.h`
- **Purpose:** Advanced setup/INF/backup/restore API declarations (`advpack`-style).
- **Important symbols/config:** `CABINFO*`, `PERUSERSECTION*`, `STRTABLE*`, many `AIF_*`, `RSC_*`, `IE4_*` flags and function prototypes.
- **Dependencies:** `setupapi.h`, `cfgmgr32.h`.
- **Integration role:** Installer/runtime compatibility surface for INF and setup workflows.
- **Risks:** Large API surface with many flags; A/W macro routing and legacy semantics are easy regression points.
- **Study notes:** Group functions by domain (INF open/run, file backup/restore, registry backup/restore) when testing.

### `sources/gaming/wine/include/af_irda.h`
- **Purpose:** IrDA socket address/device structures and socket option constants.
- **Important symbols/config:** `IRDA_DEVICE_INFO`, `SOCKADDR_IRDA`, `IRLMP_*` options, `USE_WS_PREFIX` dual naming.
- **Dependencies:** WinSock integer/address types expected from including context.
- **Integration role:** Legacy infrared networking compatibility.
- **Risks:** Prefix-dependent macro names can confuse callers; fixed-size name buffers are strict.
- **Study notes:** Check compile path with/without `USE_WS_PREFIX`.

### `sources/gaming/wine/include/afunix.h`
- **Purpose:** AF_UNIX socket address definition for Winsock compatibility.
- **Important symbols/config:** `SOCKADDR_UN` with `sun_family`/`sun_path[108]`; `WS(x)` macro for prefixing.
- **Dependencies:** `ADDRESS_FAMILY` type from socket headers.
- **Integration role:** Unix-domain socket support in Windows socket API surface.
- **Risks:** Path length (`UNIX_PATH_MAX`) and struct layout must match expectations.
- **Study notes:** Validate interop with native `sockaddr_un` expectations in runtime code.

### `sources/gaming/wine/include/amaudio.h`
- **Purpose:** DirectShow audio interface extension (`IAMDirectSound`).
- **Important symbols/config:** Methods to get/release DS interfaces and manage focus window.
- **Dependencies:** `mmsystem.h`, `dsound.h`, COM `IUnknown`.
- **Integration role:** Bridge between filter graph components and DirectSound buffers/devices.
- **Risks:** Interface refcount ownership around Get*/Release* pairs.
- **Study notes:** Confirm who owns returned DS interfaces in each call pattern.

### `sources/gaming/wine/include/amsi.idl`
- **Purpose:** AMSI API declarations and result enum.
- **Important symbols/config:** `HAMSICONTEXT/HAMSISESSION`, `AMSI_RESULT`, `AmsiInitialize/Scan*/Uninitialize`.
- **Dependencies:** Exported as `cpp_quote` C prototypes.
- **Integration role:** Anti-malware scanning API compatibility surface.
- **Risks:** Handle lifecycle and result threshold interpretation (`DETECTED` vs admin-block ranges).
- **Study notes:** Treat as procedural API, not COM; ensure headers include needed base types.

### `sources/gaming/wine/include/amstream.idl`
- **Purpose:** DirectShow multimedia stream interfaces/coclass definitions.
- **Important symbols/config:** `IAMMultiMediaStream`, `IAMMediaStream`, `IMediaStreamFilter`, media type sample interfaces, `AMMultiMediaStream` coclass, CLSID constants.
- **Dependencies:** `unknwn.idl`, `mmstream.idl`, `strmif.idl`, plus ddraw/mm headers via `cpp_quote`.
- **Integration role:** COM contracts for stream graph composition across media types.
- **Risks:** Mixed `local` vs non-local interfaces and DirectDraw type assumptions.
- **Study notes:** Map object model first: multimedia stream -> media stream -> samples/allocators.

### `sources/gaming/wine/include/amva.h`
- **Purpose:** AMVA (video acceleration) data structure definitions.
- **Important symbols/config:** Frame/buffer info structs (`AMVABeginFrameInfo`, `AMVACompBufferInfo`, etc.).
- **Dependencies:** DirectDraw types (`DDSCAPS2`, `DDPIXELFORMAT`) expected from include context.
- **Integration role:** Data contract for legacy DXVA-like accelerator communication.
- **Risks:** Binary struct layout compatibility.
- **Study notes:** Verify all dependent DD types are included before consuming this header.

### `sources/gaming/wine/include/amvideo.idl`
- **Purpose:** DirectShow video-related interfaces and media structs/constants.
- **Important symbols/config:** `IDirectDrawVideo`, `IQualProp`, `IFullScreenVideo*`, `VIDEOINFOHEADER`, MPEG/timecode/index-related structs/macros.
- **Dependencies:** `objidl.idl`, `ddraw.h` via `cpp_quote`; several GUID comments indicate conflicts.
- **Integration role:** Video renderer/control and media format metadata surface.
- **Risks:** UUID conflict comments imply GUID definition care; structure packing/fields must match legacy expectations.
- **Study notes:** Separate interface contracts from on-wire/video-format structs when validating.

### `sources/gaming/wine/include/apisetcconv.h`
- **Purpose:** Import/export macro mapping for API-set style headers.
- **Important symbols/config:** `WINBASEAPI`, `WINADVAPI`, `WINUSERAPI`, etc., conditional on module define guards.
- **Dependencies:** Compile-time module macros (`_KERNEL32_`, `_ADVAPI32_`, etc.).
- **Integration role:** Controls symbol linkage decoration consistency across builds.
- **Risks:** Wrong guard leads to incorrect import/export semantics.
- **Study notes:** Check this when seeing duplicate/undefined symbol linkage issues.

### `sources/gaming/wine/include/appcompatapi.h`
- **Purpose:** Minimal app-compat API declaration.
- **Important symbols/config:** `ApphelpCheckShellObject`.
- **Dependencies:** Basic Windows types (`REFCLSID`, `ULONGLONG`).
- **Integration role:** Compatibility shim for shell object checks.
- **Risks:** Sparse header; behavior depends entirely on implementation elsewhere.
- **Study notes:** Useful as declaration anchor only.

### `sources/gaming/wine/include/appmgmt.h`
- **Purpose:** Managed application metadata struct and query APIs.
- **Important symbols/config:** `MANAGEDAPPLICATION`, `GetManagedApplications`, `CommandLineFromMsiDescriptor`.
- **Dependencies:** GUID/LANGID/windows base types.
- **Integration role:** Group policy/software management compatibility APIs.
- **Risks:** Struct field ownership/lifetime for many string pointers.
- **Study notes:** Document allocator/free convention before consuming returned arrays.

### `sources/gaming/wine/include/appmodel.h`
- **Purpose:** App model/package identity limits, policy enums, package structs/APIs.
- **Important symbols/config:** `PACKAGE_*_MIN/MAX_LENGTH`, `PACKAGE_VERSION`, `PACKAGE_ID`, `AppPolicyGet*`, `PackageIdFromFullName`.
- **Dependencies:** Basic Win32 types and tokens/handles.
- **Integration role:** UWP/packaged-app identity and policy query compatibility.
- **Risks:** Length constants are contract-critical; union layout in `PACKAGE_VERSION` must match Windows ABI.
- **Study notes:** Validate encoding/length handling around package-name transformations.

### `sources/gaming/wine/include/appnotify.h`
- **Purpose:** App state/constrained-state notification registration API.
- **Important symbols/config:** callback typedefs, opaque registration handles, `Register*/Unregister*` functions, `APICONTRACT` import control.
- **Dependencies:** `windows.h`; `NTAPI` calling convention.
- **Integration role:** Process state change callback surface.
- **Risks:** Callback threading/context assumptions are external; contract is async/event-driven.
- **Study notes:** Confirm callback lifetime and unregister safety in implementation tests.

### `sources/gaming/wine/include/asferr.h`
- **Purpose:** ASF-specific HRESULT code definitions.
- **Important symbols/config:** `_ASF_HRESULT_TYPEDEF_`, many `ASF_E_*` and `ASF_S_*`.
- **Dependencies:** `HRESULT` availability.
- **Integration role:** Media/ASF parser and writer error compatibility.
- **Risks:** Numeric mismatch breaks app-side error branching.
- **Study notes:** Keep as reference mapping; no operational code.

### `sources/gaming/wine/include/asptlb.idl`
- **Purpose:** ASP typelibrary COM automation interfaces (partial).
- **Important symbols/config:** `IRequestDictionary`, `IResponse` properties/methods.
- **Dependencies:** `unknwn.idl`, `objidl.idl`, `oaidl.idl`.
- **Integration role:** ASP classic automation compatibility surface.
- **Risks:** Interface IDs and dispatch signatures must align with script hosts.
- **Study notes:** This snippet is incomplete; expect additional ASP interfaces elsewhere.

### `sources/gaming/wine/include/asyncinfo.idl`
- **Purpose:** WinRT async base contract.
- **Important symbols/config:** `AsyncStatus`, `IAsyncInfo` (`Id/Status/ErrorCode`, `Cancel`, `Close`).
- **Dependencies:** `inspectable.idl`; WinRT namespace behavior (`#pragma winrt ns_prefix` for WIDL).
- **Integration role:** Base interface for async WinRT operations.
- **Risks:** Status/error transitions must match WinRT behavior.
- **Study notes:** Foundational for all `IAsyncOperation*` patterns.

### `sources/gaming/wine/include/asynot.idl`
- **Purpose:** OLE DB asynchronous progress notification interface.
- **Important symbols/config:** `IDBAsynchNotify`, `OnLowResource/OnProgress/OnStop`, local vs remote methods.
- **Dependencies:** OLE DB types (`HCHAPTER`, `DBASYNCHOP`, etc.).
- **Integration role:** Callback channel for async database operations.
- **Risks:** `string`/`unique` marshaling on status text can cause proxy/stub incompatibility if wrong.
- **Study notes:** Compare with `asysta.idl` for control/status counterpart.

### `sources/gaming/wine/include/asysta.idl`
- **Purpose:** OLE DB asynchronous operation status/control interface.
- **Important symbols/config:** `IDBAsynchStatus`, `Abort`, `GetStatus`, remote variants with `IErrorInfo`.
- **Dependencies:** OLE DB async enums/types.
- **Integration role:** Query/abort side of async OLE DB operations.
- **Risks:** In/out pointer semantics (`unique`, optional progress fields) are easy to mishandle.
- **Study notes:** Validate that local and remote signatures are functionally equivalent.

### `sources/gaming/wine/include/atlbase.h`
- **Purpose:** Core ATL runtime declarations and module/object-map structures.
- **Important symbols/config:** `_ATL_VER*` handling, `_ATL_MODULE*` and `_ATL_OBJMAP_ENTRY*` variants, ATL helper APIs (`AtlModule*`, `AtlComModule*`, `AtlAdvise`, etc.).
- **Dependencies:** `atliface.h`, `comcat.h`, Win32/COM types.
- **Integration role:** Backbone for ATL-based COM server initialization/registration/object creation.
- **Risks:** Version-dependent struct layouts are high ABI risk; Wine-specific `_ATL_VER` behavior is deliberate and sensitive.
- **Study notes:** When debugging ATL class factory issues, inspect `_ATL_OBJMAP_ENTRY` flavor selected by `_ATL_VER`.

### `sources/gaming/wine/include/atlcom.h`
- **Purpose:** ATL COM persistence helper declarations.
- **Important symbols/config:** `ATL_PROPMAP_ENTRY`, `AtlIPersist*` load/save helpers.
- **Dependencies:** Requires `atlbase.h` first (`#error` guard).
- **Integration role:** Shared serialization helpers for ATL components.
- **Risks:** `_ATL_VER` changes field order in `ATL_PROPMAP_ENTRY`.
- **Study notes:** Ensure property-map definition matches target ATL version before serializing.

### `sources/gaming/wine/include/atldef.h`
- **Purpose:** ATL utility macros, assertions, resource helpers, throw declarations.
- **Important symbols/config:** `ATLAPI`, `ATLTRACE`, `ATL_MAKEINTRESOURCE*`, many no-op/assert macros, `AtlThrow` mapping.
- **Dependencies:** `sal.h`; C++ namespace helpers for `ATL::AtlThrowImpl`.
- **Integration role:** Baseline ATL portability/config header.
- **Risks:** Many macros are stubs/no-ops in Wine; behavior may differ from MS ATL diagnostics.
- **Study notes:** Good place to inspect when ATL code compiles but lacks expected debug/assert behavior.

### `sources/gaming/wine/include/atliface.idl`
- **Purpose:** ATL COM interface definitions and ATL AX helper exports.
- **Important symbols/config:** `IRegistrarBase`, `IRegistrar`, `IDocHostUIHandlerDispatch`, `IAxWinAmbientDispatch(Ex)`, `CLSID_Registrar`, `AtlAx*` function declarations.
- **Dependencies:** `ocidl.idl`; optional `initguid.h` via `ATL_INITGUID`.
- **Integration role:** Registration and ATL-hosted ActiveX embedding interop surface.
- **Risks:** Dual/automation dispatch signatures must stay exact for scripting hosts.
- **Study notes:** Distinguish registrar APIs from AxHost/UI ambient-dispatch APIs when tracing failures.

### `sources/gaming/wine/include/atlthunk.h`
- **Purpose:** ATL thunk data allocation/init/code conversion APIs.
- **Important symbols/config:** `AtlThunkData_t`, `AtlThunk_AllocateData`, `AtlThunk_DataToCode`, `AtlThunk_InitData`.
- **Dependencies:** Window proc and size types.
- **Integration role:** Runtime thunk support for message routing/callback adaptation in ATL.
- **Risks:** Security/DEP concerns if code/data transitions are mishandled in implementation.
- **Study notes:** Header is minimal; implementation details are where correctness/security live.

### `sources/gaming/wine/include/atlwin.h`
- **Purpose:** ATL window-class helper structs and utility APIs.
- **Important symbols/config:** `_ATL_WNDCLASSINFOA/W`, `AtlModuleRegisterWndClassInfo*`, pixel/himetric conversion helpers.
- **Dependencies:** ATL module structs and Win32 window/GDI types.
- **Integration role:** Supports ATL window class registration and host rendering conversions.
- **Risks:** Auto-name buffer sizing and WNDPROC handling must preserve ABI.
- **Study notes:** Pair with `atlbase.h` module init paths when diagnosing window-class registration issues.

### `sources/gaming/wine/include/audevcod.h`
- **Purpose:** Audio device error enum and event code constants.
- **Important symbols/config:** `SNDDEV_ERR`, `EC_SNDDEV_IN_ERROR`, `EC_SNDDEV_OUT_ERROR`.
- **Dependencies:** Basic Win32 constants/types.
- **Integration role:** Legacy DirectShow/event signaling for low-level audio device failures.
- **Risks:** Mostly semantic mapping of error categories.
- **Study notes:** Useful for interpreting graph/event diagnostics.

### `sources/gaming/wine/include/audioclient.idl`
- **Purpose:** Core Audio (WASAPI) client/render/capture/clock/volume interfaces.
- **Important symbols/config:** `IAudioClient(1/2/3)`, `IAudioRenderClient`, `IAudioCaptureClient`, `ISimpleAudioVolume`, ambisonics types, `AUDCLNT_*` flags/HRESULTs.
- **Dependencies:** `wtypes.idl`, `unknwn.idl`, `audiosessiontypes.h`, `mmreg.h`, `ks.h`, `ksmedia.h`.
- **Integration role:** Primary low-latency audio I/O contract in modern Windows apps/games.
- **Risks:** Buffer period math, event-driven modes, and HRESULT compatibility are critical for timing-sensitive apps.
- **Study notes:** Learn initialization matrix (`share mode`, `stream flags`, `format`, `periodicity`) first.

### `sources/gaming/wine/include/audiopolicy.idl`
- **Purpose:** Audio session management/policy interfaces.
- **Important symbols/config:** `IAudioSessionControl(2)`, `IAudioSessionManager(2)`, event/duck/session notification interfaces.
- **Dependencies:** `oaidl.idl`, `ocidl.idl`, `propidl.idl`, `audiosessiontypes.h`, `audioclient.idl`.
- **Integration role:** Session grouping, metadata, notifications, ducking, and per-session control.
- **Risks:** Callback registration/unregistration behavior and threading can regress app UX quickly.
- **Study notes:** Trace from manager acquisition to session events when debugging volume/ducking issues.

### `sources/gaming/wine/include/audiosessiontypes.h`
- **Purpose:** Shared enums/flags for WASAPI session/client behavior.
- **Important symbols/config:** `AUDCLNT_SHAREMODE`, `AUDCLNT_STREAMFLAGS_*`, session flags, `AudioSessionState`, `AUDIO_STREAM_CATEGORY`.
- **Dependencies:** None beyond basic types.
- **Integration role:** Common constants consumed by `audioclient.idl` and `audiopolicy.idl`.
- **Risks:** Flag value drift would break compatibility in subtle ways.
- **Study notes:** Keep this as canonical source of stream/session flag meanings.

### `sources/gaming/wine/include/austream.idl`
- **Purpose:** Audio media stream COM interfaces for multimedia streaming framework.
- **Important symbols/config:** `IAudioMediaStream`, `IAudioStreamSample`, `IMemoryData`, `IAudioData`.
- **Dependencies:** `unknwn.idl`, `mmstream.idl`; forward `WAVEFORMATEX`.
- **Integration role:** Audio-specific stream/sample abstraction in older DirectShow/MMStream model.
- **Risks:** `local` interfaces imply in-proc assumptions; buffer ownership must be clear.
- **Study notes:** Understand inheritance chain `IMemoryData -> IAudioData` for buffer + format handling.

### `sources/gaming/wine/include/authz.h`
- **Purpose:** Authorization manager API declarations and data structures.
- **Important symbols/config:** authz handles, callback typedefs, `AUTHZ_ACCESS_REQUEST/REPLY`, init/context/access-check APIs.
- **Dependencies:** Security descriptor/ACE/SID types and access-mask model.
- **Integration role:** Programmatic authorization evaluation compatible with Windows Authz.
- **Risks:** Callback contracts for dynamic groups/access checks are complex; pointer lifetime issues likely.
- **Study notes:** Model flow: init resource manager -> init context -> access check -> free context/manager.

### `sources/gaming/wine/include/aviriff.h`
- **Purpose:** Packed AVI RIFF on-disk structure definitions and helpers.
- **Important symbols/config:** `RIFFCHUNK`, `AVIMAINHEADER`, stream/index structs, `FCC`, `RIFFNEXT`, many AVI flags.
- **Dependencies:** FOURCC/DWORD and related base multimedia types.
- **Integration role:** Binary file parsing/writing contract for AVI/ODML containers.
- **Risks:** `#pragma pack(push,2)` and variable-length tail arrays are highly layout-sensitive.
- **Study notes:** Never alter packing/alignment assumptions; validate against real files when debugging parser issues.

### `sources/gaming/wine/include/avrt.h`
- **Purpose:** Multimedia thread-priority and ordering-group API declarations.
- **Important symbols/config:** `AVRT_PRIORITY`, `AvSetMmThreadCharacteristics*`, thread ordering group APIs, responsiveness query.
- **Dependencies:** Win32 handle/time/GUID types.
- **Integration role:** Real-time-ish scheduling hints used by audio/media workloads.
- **Risks:** Calling-convention and A/W variant correctness; subtle typo risk (`ExW` signature uses `LPCSTR` in snippet).
- **Study notes:** Check implementation/tests for Unicode/W variant parameter consistency.

### `sources/gaming/wine/include/axcore.idl`
- **Purpose:** Core DirectShow/ActiveMovie foundational interfaces and media structs.
- **Important symbols/config:** `AM_MEDIA_TYPE`, `IPin`, `IFilterGraph`, `IBaseFilter`, `IMediaSample(2)`, `IMemAllocator`, `IMediaSeeking`, stream-select enums/interfaces.
- **Dependencies:** COM base (`IPersist/IUnknown`), many forward interfaces; macro/type bridging for `REFERENCE_TIME`.
- **Integration role:** Central graph/pin/sample control plane used across DirectShow stack.
- **Risks:** Huge COM surface with strict ABI; media sample/time semantics and pointer ownership are frequent bug sources.
- **Study notes:** Build mental model around graph topology (`IFilterGraph` + pins) then timing (`IMediaSeeking`) then buffer lifecycle (`IMemAllocator`/`IMediaSample`).

