# Research: sources/gaming/wine/include/xpsobjectmodel_1.idl

Source group: `group-019971-fbea3c2a3d99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/wtypesbase.idl`
- **Purpose:** Foundational Win32/COM IDL type layer used by many higher-level IDLs; defines core scalar aliases, security structs, COM auth structs, HRESULT/SCODE, CLSCTX/MSH enums, and blob helpers.
- **Important symbols/config:** `OLECHAR/OLESTR` switch on `OLE2ANSI`; `_STRICT_HRESULT` branch; guards like `_FILETIME_`, `_SYSTEMTIME_`, `_HRESULT_DEFINED`; `CLSCTX_VALID_MASK`; many `[size_is]` annotations for NDR marshaling.
- **Dependencies:** `basetsd.h`, `guiddef.h`; expects common Win32 macros/types (`DWORD`, `GUID`, etc.) to be available/compatible.
- **Integration role:** Acts as ABI contract glue so Wine-generated headers match Windows SDK expectations across COM/RPC-facing components.
- **Risks:** Conditional typedef paths (`__WIDL__`, `_MSC_VER`, `WINE_UNICODE_NATIVE`) can cause ABI drift; packed/flexible-array style structs (`SID`, blob types) are sensitive to marshaling correctness.
- **Study notes:** Track which parts are intentionally disabled under `#if 0` (documentation-only compatibility placeholders).

## `sources/gaming/wine/include/wuapi.idl`
- **Purpose:** COM type library for Windows Update Agent automation API (search, download, install, history, AU settings).
- **Important symbols/config:** `WUApiLib` v2.0; major enums (`ServerSelection`, `OperationResultCode`, `UpdateType`); core interfaces `IUpdateSession`, `IUpdateSearcher`, `IUpdateDownloader`, `IUpdateInstaller`; coclasses with Microsoft ProgIDs.
- **Dependencies:** `oaidl.idl`, `stdole2.tlb`; relies on Automation types (`BSTR`, `VARIANT`, `IDispatch`), HWND/IUnknown interop.
- **Integration role:** Lets Wine expose/update-compatible COM automation surface used by enterprise scripts and legacy updater clients.
- **Risks:** Large dual-interface surface with many async begin/end patterns and collection semantics; easy to break script compatibility via DISPID/signature mismatch.
- **Study notes:** Hidden interfaces (`IStringCollection`, `IUpdateCollection`) are still behavior-critical for automation workflows.

## `sources/gaming/wine/include/x3daudio.h`
- **Purpose:** C header for X3DAudio 3D spatial audio math API.
- **Important symbols/config:** Listener/emitter/DSP structs; calculation flags (`X3DAUDIO_CALCULATE_*`); speaker mask constants; `X3DAUDIO_HANDLE` fixed size; `X3DAudioInitialize`, `X3DAudioCalculate`.
- **Dependencies:** Assumes Win types (`UINT32`, `BYTE`, `HRESULT`, `CDECL`) from upstream Windows headers.
- **Integration role:** Consumed by XAudio/XACT stacks and game engines for positional audio coefficient generation.
- **Risks:** Caller-owned buffers (`pMatrixCoefficients`, optional curves) must be sized correctly; wrong speaker masks or channel counts yield invalid output mapping.
- **Study notes:** `X3DAUDIO_HANDLE_BYTESIZE` is ABI-critical; do not alter.

## `sources/gaming/wine/include/xact.h`
- **Purpose:** XACT 2-era engine API definition (COM-like C interfaces + constants) with version-dependent GUIDs.
- **Important symbols/config:** `XACT3_VER` drives CLSID/IID selection and interface shape; many `XACTENGINE_E_*` HRESULTs; runtime structs (`XACT_RUNTIME_PARAMETERS`, notifications, cue/wave/soundbank properties); C/C++ call macros.
- **Dependencies:** `windows.h`, `objbase.h`, `xact2wb.h`, core CRT limits/float headers.
- **Integration role:** Compatibility layer for games built against older XACT runtime variants.
- **Risks:** Version macro mismatch (`XACT3_VER`) can silently select wrong GUID ABI; packed notification structs and variable-length property blobs are fragile.
- **Study notes:** Some methods/fields gated at `>=0x0205`; behavior differs materially between early and later 2.x profiles.

## `sources/gaming/wine/include/xact2wb.h`
- **Purpose:** Binary layout contract for XACT 2 wave bank files.
- **Important symbols/config:** `WAVEBANK_HEADER_SIGNATURE` (`DNBW`), segment index enum, compact/normal entry structs, bitfield mini-format, per-version loop-region layout (`XACT3_VER` conditional).
- **Dependencies:** Win base types (`DWORD`, `FILETIME`); packed layout via `#pragma pack(push,1)`.
- **Integration role:** Parsed/produced by XACT engine code for wave metadata/streaming.
- **Risks:** Bitfields + packing + version-conditioned union layout are portability hazards; any alignment drift corrupts parsing.
- **Study notes:** `WAVEBANKENTRY_FLAGS_MASK` only covers low flag bits; validate assumptions in parser logic.

## `sources/gaming/wine/include/xact3.h`
- **Purpose:** XACT 3 API definition, aligned with newer runtime and XAudio2 integration.
- **Important symbols/config:** `CLSID_XACTEngine` and `IID_IXACT3Engine` vary by `XACT3_VER`; `XACT_CONTENT_VERSION 46`; runtime params include optional `IXAudio2`/`IXAudio2MasteringVoice`; output routing methods added in newer versions.
- **Dependencies:** `xact3wb.h`, `xaudio2.h`, Win/COM base headers.
- **Integration role:** Primary middleware API for many Xbox 360/PC era titles using XACT 3 content pipelines.
- **Risks:** Interface differences by `XACT3_VER` (e.g., `SetOutputVoices`) can break binaries if compile/runtime expectations diverge.
- **Study notes:** Compare with `xact.h` to understand 2.x→3.x migration and shared symbol families.

## `sources/gaming/wine/include/xact3wb.h`
- **Purpose:** XACT 3 wave bank on-disk structures.
- **Important symbols/config:** Header version constants (`44`), WMA mini-format tag, packed structs with bitfields, global flags masks.
- **Dependencies:** Win integer/time types; packed ABI requirement.
- **Integration role:** Backing format for `IXACT3Engine` wave bank creation/streaming.
- **Risks:** Compatibility hinges on exact struct bit layout; compiler bitfield rules and endianness assumptions are implicit.
- **Study notes:** Close to `xact2wb.h` but with stricter header fields and always-present `dwHeaderVersion`.

## `sources/gaming/wine/include/xamlom.idl`
- **Purpose:** XAML diagnostics/object-model inspection interfaces for visual tree introspection and mutation tooling.
- **Important symbols/config:** `InitializeXamlDiagnostic*` entry points; handle-based APIs (`InstanceHandle`); interfaces `IVisualTreeService(1/2/3)`, callbacks, `IXamlDiagnostics`, bitmap capture (`IBitmapData`).
- **Dependencies:** `oaidl.idl`, `ocidl.idl`, `inspectable.idl`, `dxgi1_2.idl`; uses WinRT-style `IInspectable` and DXGI pixel metadata.
- **Integration role:** Enables debugger/designer tooling to inspect live XAML trees and resources.
- **Risks:** Heavy use of out-allocated arrays (`size_is`) and opaque handles; lifetime/memory ownership mistakes can crash tooling paths.
- **Study notes:** `VisualElementState`/resource APIs indicate support for live resource resolution diagnostics, not just tree traversal.

## `sources/gaming/wine/include/xapo.idl`
- **Purpose:** Defines XAPO effect plugin interfaces used by XAudio2 processing graph.
- **Important symbols/config:** `IXAPO`, `IXAPOParameters`; registration property structs; format support probing; process/lock lifecycle; XAudio 2.7 compatibility GUID aliases.
- **Dependencies:** `unknwn.idl`; includes `mmreg.h` for `WAVEFORMATEX`.
- **Integration role:** Standard contract for built-in/custom DSP effects in audio pipeline.
- **Risks:** Real-time `Process` path is performance/RT-sensitive; incorrect `LockForProcess` assumptions or buffer flags handling leads to glitches.
- **Study notes:** Interface marked `local`, so marshaling is not expected; this is in-proc DSP contract.

## `sources/gaming/wine/include/xapofx.h`
- **Purpose:** Declares CLSIDs for stock XAPOFX effects used by `CreateFX`.
- **Important symbols/config:** Version-split CLSIDs (`*27` for <=2.7 style, non-27 for >=2.8) for EQ, limiter, reverb, echo.
- **Dependencies:** Requires GUID macros/types from base headers.
- **Integration role:** Symbol-level compatibility for effect creation without COM registration.
- **Risks:** Wrong CLSID choice vs runtime version prevents effect creation.
- **Study notes:** Explicit comment: these CLSIDs are used but not COM-registered.

## `sources/gaming/wine/include/xaudio2.idl`
- **Purpose:** Main XAudio2 API IDL across versions 0..9 with version-conditional classes, interfaces, constants, helper APIs.
- **Important symbols/config:** `XAUDIO2_VER` controls UUIDs, signatures, available methods/struct fields; voice hierarchy (`IXAudio2Voice`, source/submix/mastering); callback interfaces; helper error macros and math helper inline block.
- **Dependencies:** `unknwn.idl`, `mmdeviceapi.idl`, `audiosessiontypes.h`, `mmreg.h`.
- **Integration role:** Core low-latency audio engine contract for games and middleware; foundation for XACT 3 interop.
- **Risks:** Extensive conditional compilation means subtle ABI/API differences by version; misuse of operation sets and callbacks can introduce race/glitch bugs.
- **Study notes:** `XAudio2Create*` only declared for `XAUDIO2_VER >= 8`; older versions rely more on COM coclasses.

## `sources/gaming/wine/include/xaudio2fx.idl`
- **Purpose:** XAudio2 effect factory exposure, split between old COM coclasses and modern factory functions.
- **Important symbols/config:** For `<8`, coclasses `AudioVolumeMeter`/`AudioReverb` with versioned UUIDs; for `>=8`, function-based `CreateAudioReverb`/`CreateAudioVolumeMeter`.
- **Dependencies:** `unknwn.idl`; keyed by `XAUDIO2_VER`.
- **Integration role:** Bridges version-specific effect instantiation patterns expected by games.
- **Risks:** Build configured with wrong `XAUDIO2_VER` can expose wrong activation path.
- **Study notes:** This file is mostly activation plumbing; DSP parameter interfaces are elsewhere.

## `sources/gaming/wine/include/xcmc.h`
- **Purpose:** CMC (Common Messaging Calls) C API declarations and constants.
- **Important symbols/config:** Messaging/recipient/attachment structs; large return-code table (`CMC_E_*`); session/logon/send/read/list function prototypes.
- **Dependencies:** Win scalar types (`LONG`, `ULONG`, `WINAPI`).
- **Integration role:** Legacy messaging API compatibility (often MAPI-adjacent historical clients).
- **Risks:** Many pointer-based aggregate structures with sentinel flags (`*_LAST_ELEMENT`) are easy to misuse; counted-string handling varies by provider support.
- **Study notes:** Character set OID constants and configuration query enums are key for interoperability testing.

## `sources/gaming/wine/include/xinput.h`
- **Purpose:** XInput gamepad API header and constants.
- **Important symbols/config:** Button masks, deadzones, keystroke VK codes, capability/battery constants; structs (`XINPUT_STATE`, `XINPUT_CAPABILITIES[_EX]`, etc.); function exports (`XInputGetState`, `XInputSetState`, `XInputGetKeystroke`, etc.).
- **Dependencies:** `windef.h` for base Win types.
- **Integration role:** Game controller input/vibration compatibility for XInput-targeting titles.
- **Risks:** Nonstandard `XInputGetCapabilitiesEx`/`XInputGetStateEx` are compatibility extensions; behavior may diverge from Microsoft DLL variants.
- **Study notes:** `XUSER_MAX_COUNT` fixed at 4 drives multi-controller assumptions in game code.

## `sources/gaming/wine/include/xmldom.h`
- **Purpose:** Thin include shim; points consumers to `msxml.h` instead of standalone DOM header generation.
- **Important symbols/config:** Single include directive and comment explaining inclusion model.
- **Dependencies:** `msxml.h`.
- **Integration role:** Maintains compatibility include path for code expecting `xmldom.h`.
- **Risks:** Minimal; risk is only transitive dependency expectations.
- **Study notes:** Useful marker that `xmldom.idl` interfaces are surfaced via broader MSXML headers.

## `sources/gaming/wine/include/xmldom.idl`
- **Purpose:** MSXML DOM and XMLHTTP COM automation interface definitions (classic DOMDocument model).
- **Important symbols/config:** Core interfaces `IXMLDOMNode`, `IXMLDOMDocument`, collections/maps, parse errors, events, `IXMLHttpRequest`; coclasses `DOMDocument`, `DOMFreeThreadedDocument`, `XMLHTTPRequest`; many `DISPID_*`-bound members.
- **Dependencies:** `xmldomdid.h`, `idispids.h`; relies on COM automation stack.
- **Integration role:** Major compatibility surface for script hosts (VBScript/JScript), Office automation, legacy web/XML clients.
- **Risks:** DISPID and method signature stability is crucial; asynchronous/event behavior differences can break script timing semantics.
- **Study notes:** Includes both DOM and early XMLHTTP in one IDL, matching historical MSXML packaging.

## `sources/gaming/wine/include/xmldomdid.h`
- **Purpose:** Central DISPID constant map for XMlDOM automation interfaces/events.
- **Important symbols/config:** Dense `DISPID_DOM_*`, `DISPID_XMLDOM_*`, error/event ranges and tops.
- **Dependencies:** None beyond preprocessor usage.
- **Integration role:** Ensures dispatch invocation compatibility for late-bound COM clients.
- **Risks:** Any numeric mismatch causes hard-to-debug automation breakage despite compiling cleanly.
- **Study notes:** Treat as ABI data table, not logic; regression tests should validate key DISPIDs.

## `sources/gaming/wine/include/xmldso.idl`
- **Purpose:** XML Data Source Object automation control interface/coclass.
- **Important symbols/config:** `IXMLDSOControl` (`XMLDocument`, `JavaDSOCompatible`, `readyState`), coclass `XMLDSOControl` with ProgIDs.
- **Dependencies:** `idispids.h`, `xmldsodid.h`, `IXMLDOMDocument` forward reference.
- **Integration role:** Supports old data-binding scenarios in IE/ActiveX ecosystems.
- **Risks:** Apartment threading and data-binding behavior are legacy-sensitive; interop bugs tend to appear in old web apps.
- **Study notes:** Small API surface but heavily dependent on correct COM registration metadata.

## `sources/gaming/wine/include/xmldsodid.h`
- **Purpose:** DISPID assignments for XMLDSO automation object.
- **Important symbols/config:** `DISPID_XMLDSO_DOCUMENT`, `DISPID_XMLDSO_JAVADSOCOMPATIBLE`, range base macros.
- **Dependencies:** None.
- **Integration role:** Late-binding contract for XMLDSO control.
- **Risks:** Numeric constant drift breaks scripting consumers.
- **Study notes:** Companion data file to `xmldso.idl`; should be version-locked.

## `sources/gaming/wine/include/xmllite.idl`
- **Purpose:** XmlLite pull parser/writer COM API definitions plus constructors and error codes.
- **Important symbols/config:** `IXmlReader`, `IXmlWriter`, resolver, node/enums (`XmlNodeType`, `XmlReaderProperty`, `XmlError`), factory functions (`CreateXmlReader`, `CreateXmlWriter`, input/output helpers).
- **Dependencies:** `unknwn.idl`, `objidl.idl`, `oaidl.idl`; stream/memory allocator interfaces.
- **Integration role:** Lightweight XML processing API for native apps needing lower overhead than MSXML DOM.
- **Risks:** API uses raw pointers to internal strings/chunks; caller must respect lifetime and chunk semantics. Property values via `LONG_PTR` can be misused across 32/64-bit boundaries.
- **Study notes:** Reader/writer properties encode conformance/security controls (`DtdProcessing`, max depth/entity expansion).

## `sources/gaming/wine/include/xpsobjectmodel.idl`
- **Purpose:** XPS Object Model COM API definitions for reading/writing XPS package structures/resources/pages.
- **Important symbols/config:** Core enums (color/image/font/interleaving), geometry/color structs and discriminated `XPS_COLOR` union; interfaces for package/object factory/writer/document sequence.
- **Dependencies:** `msopc.idl` (OPC package primitives), COM/stream interfaces.
- **Integration role:** Enables programmatic XPS creation, manipulation, and serialization in Wine-compatible apps.
- **Risks:** Large graph API with many cross-object references; ownership/lifetime and part-URI consistency errors can corrupt package output.
- **Study notes:** `IXpsOMObjectFactory` is the central entry point; many resources are stream-backed and URI-addressed.

## `sources/gaming/wine/include/xpsobjectmodel_1.idl`
- **Purpose:** Extension layer on top of base XPS OM for document-package targeting and type discrimination.
- **Important symbols/config:** `XPS_DOCUMENT_TYPE` enum (`XPS` vs `OPENXPS`), `IXpsDocumentPackageTarget` methods to fetch writer/factory/type.
- **Dependencies:** Imports `xpsobjectmodel.idl`.
- **Integration role:** Bridges print pipeline/document target abstractions with OM writer/factory.
- **Risks:** Caller must supply compatible part URIs when requesting writer; document type mismatches can produce invalid output expectations.
- **Study notes:** Small but strategic extension for pipeline integration rather than core page object modeling.

