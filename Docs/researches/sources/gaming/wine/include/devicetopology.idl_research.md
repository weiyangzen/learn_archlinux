# Research: sources/gaming/wine/include/devicetopology.idl

Source group: `group-019927-7e2966630df3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/ddraw.h`
- **Purpose:** Primary Wine DirectDraw public header: COM class/interface GUIDs, interface vtables (`IDirectDraw*`, `IDirectDrawSurface*`, palette/clipper/color/gamma), capability structs, pixel/surface descriptors, and API entry points (`DirectDrawCreate*`, enumerate APIs).
- **Important symbols/config:** `DIRECTDRAW_VERSION` (default `0x0700`) controls type aliasing (notably `DDCAPS` maps to DX3/DX5/DX6/DX7 variants); huge flag/error namespaces (`DDERR_*`, `DDSCAPS*`, `DDBLT*`, `DDLOCK*`, etc.) define behavioral contracts.
- **Dependencies:** COM base (`objbase.h`) plus Windows scalar/graphics types and Wine helper macros (`WINELIB_NAME_AW`, `DECL_WINELIB_TYPE_AW`, `__MSABI_LONG`).
- **Integration role:** ABI contract between apps and Wine’s DirectDraw implementation; also a compatibility bridge across DirectX generations via separate interfaces instead of strict inheritance when signatures changed.
- **Risks:** Extremely ABI-sensitive (field order/union layout/bit flags). Version-mismatched `DIRECTDRAW_VERSION` changes struct shape at compile time. Macro wrappers can hide mistakes (there are visible typo-prone areas in C++ helper macros/parameter names).
- **Study notes:** Track evolution by interface generation (`IDirectDraw`→`2/3/4/7`, same for surfaces). For debugging behavior, start from flag families (`DDSD_*`, `DDSCAPS*`, `DDBLT*`) and surface descriptors (`DDSURFACEDESC`, `DDSURFACEDESC2`).

## `sources/gaming/wine/include/ddrawgdi.h`
- **Purpose:** Minimal bridge header exposing a GDI entrypoint alias for DirectDraw-related display-settings uniqueness.
- **Important symbols/config:** `#define DdQueryDisplaySettingsUniqueness GdiEntry13` and `ULONG APIENTRY DdQueryDisplaySettingsUniqueness(void);`.
- **Dependencies:** GDI export naming convention; C linkage wrapper.
- **Integration role:** Lets components call the expected DD/GDI thunk symbol without importing a larger DirectDraw API surface.
- **Risks:** Hard-coded ordinal-style aliasing (`GdiEntry13`) is brittle if upstream mapping differs.
- **Study notes:** Treat as a thin compatibility shim, not a functional module.

## `sources/gaming/wine/include/ddrawi.h`
- **Purpose:** Internal DirectDraw HAL/DDI contract (DX7-era) between high-level DirectDraw runtime and display driver backends.
- **Important symbols/config:** Version constants (`DD_VERSION`, `DD_RUNTIME_VERSION`, `DD_HAL_VERSION`), HAL callback tables (`DDHAL_DDCALLBACKS`, `DDHAL_DDSURFACECALLBACKS`, etc.), core state structs (`DDRAWI_DIRECTDRAW_*`, `DDRAWI_DDRAWSURFACE_*`, palette structs), memory abstractions (`FLATPTR`, `VIDMEMINFO`).
- **Dependencies:** `ddraw.h` plus `dciddi.h`; extensive reliance on Windows driver-era types and callback calling conventions.
- **Integration role:** Central driver plumbing layer: runtime fills/calls callback tables, drivers return caps/mode/memory info, runtime stores global/local/interface state in DDRAWI structs.
- **Risks:** Very high structural coupling; many reserved/legacy fields and unions imply strict binary layout requirements. Misinterpreting ownership/lifetime of linked lists and callback pointers can cause hard-to-debug corruption.
- **Study notes:** Read in flows: initialization (`DDHALINFO`) → callback registration → per-operation parameter structs (`DDHAL_*DATA`) → global/local/surface state transitions.

## `sources/gaming/wine/include/ddstream.idl`
- **Purpose:** IDL for DirectDraw-based multimedia streaming interfaces (`IDirectDrawMediaStream`, `IDirectDrawStreamSample`) layered on `IMediaStream` / `IStreamSample`.
- **Important symbols/config:** `DDSFF_PROGRESSIVERENDER`; methods for format negotiation, `IDirectDraw` attachment, surface-backed sample creation, and frame timing.
- **Dependencies:** `unknwn.idl`, `mmstream.idl`, and DirectDraw types (`ddraw.h`) with forward declarations guard.
- **Integration role:** COM contract for legacy DirectShow/MMStream pipelines using DirectDraw surfaces as stream samples.
- **Risks:** Surface/palette lifetime and rectangle validity are caller-sensitive; API is `local` interface style, so marshaling assumptions are limited.
- **Study notes:** Follow object graph: stream owns format/DDraw context; samples reference surfaces and mutable rects.

## `sources/gaming/wine/include/delayloadhandler.h`
- **Purpose:** Defines delay-load failure handling data structures and callback signatures.
- **Important symbols/config:** `DELAYLOAD_GPA_FAILURE`, `DELAYLOAD_PROC_DESCRIPTOR`, `DELAYLOAD_INFO`, callback types `PDELAYLOAD_FAILURE_DLL_CALLBACK` and `PDELAYLOAD_FAILURE_SYSTEM_ROUTINE`.
- **Dependencies:** PE image delay-load types (`PCIMAGE_DELAYLOAD_DESCRIPTOR`, `PIMAGE_THUNK_DATA`) and Win32 base types.
- **Integration role:** Shared contract for custom resolution/fallback when delayed imports fail.
- **Risks:** Struct field interpretation must match loader expectations exactly; wrong `LastError`/descriptor handling can hide root-cause import failures.
- **Study notes:** Map callback decision points: DLL-load failure vs procedure-lookup failure paths.

## `sources/gaming/wine/include/devenum.idl`
- **Purpose:** IDL for `ICreateDevEnum` (device class enumerator creation), used heavily in DirectShow component discovery.
- **Important symbols/config:** `CreateClassEnumerator(REFCLSID, IEnumMoniker**, DWORD)` plus `CDEF_*` flag constants injected via `cpp_quote`.
- **Dependencies:** `oaidl.idl` (IUnknown/moniker ecosystem).
- **Integration role:** Entry COM interface for class-based filter/device enumeration.
- **Risks:** Flag misuse changes enumeration source/quality; caller must handle empty enumerations and COM lifetime correctly.
- **Study notes:** Pair with category CLSIDs and moniker binding flow when tracing filter discovery.

## `sources/gaming/wine/include/devfiltertypes.h`
- **Purpose:** Defines device-property query filter expression operators and expression element struct.
- **Important symbols/config:** `DEVPROP_OPERATOR` enum (comparison/list/logical/modifier/array masks) and `DEVPROP_FILTER_EXPRESSION { Operator, Property }`.
- **Dependencies:** Requires `DEVPROPERTY` type from device property headers (not included here directly).
- **Integration role:** Low-level expression language for device query APIs.
- **Risks:** Bitmask composition is nontrivial; logical open/close tokens must be balanced and operator masks interpreted correctly.
- **Study notes:** Treat operators as token stream grammar (predicates + logical grouping), not just simple comparisons.

## `sources/gaming/wine/include/devguid.h`
- **Purpose:** Registry of `GUID_DEVCLASS_*` constants for Windows device setup classes (plus FS filter class GUIDs).
- **Important symbols/config:** Large `DEFINE_GUID` list spanning storage, media, USB, network, sensor, printer, and filesystem filter categories.
- **Dependencies:** `DEFINE_GUID` infrastructure (`guiddef`/`initguid` inclusion model).
- **Integration role:** Canonical class IDs used across setup, enumeration, policy, and installer logic.
- **Risks:** Wrong GUID selection silently routes code to wrong class. Include-model mistakes around `DEFINE_GUID` can cause linkage/redefinition issues.
- **Study notes:** Group GUIDs by subsystem when reading; FS filter classes are a distinct taxonomy block near the end.

## `sources/gaming/wine/include/devicetopology.idl`
- **Purpose:** Core Audio DeviceTopology COM IDL: topology graph, connectors/parts/subunits, and hardware control interfaces (volume/mute/selector/jack/KS control).
- **Important symbols/config:** Foundational enums (`DataFlow`, `PartType`, `ConnectorType`), KS fallback structs (`KSPROPERTY`, `KSDATAFORMAT`, jack descriptors), major interfaces (`IPart`, `IDeviceTopology`, `IConnector`, `IKsControl`, etc.), and coclass `DeviceTopology`.
- **Dependencies:** `oaidl.idl`, `ocidl.idl`, `propidl.idl`; conditional inclusion of KS headers/types.
- **Integration role:** COM API surface for traversing and controlling audio hardware topology and node-level controls.
- **Risks:** Interface method signatures are dense and easy to misuse (allocation ownership for returned strings/interfaces, event-context GUID semantics). Some declarations appear legacy/quirk-prone; generated headers in-tree should be treated as source of truth for this codebase.
- **Study notes:** Learn by traversal path: `IDeviceTopology` → `IConnector`/`IPart` graph → `Activate()` control interfaces (mute/volume/etc.).

## `sources/gaming/wine/include/devpkey.h`
- **Purpose:** Defines large set of `DEVPKEY_*` device property keys used by SetupAPI/PnP/property stores.
- **Important symbols/config:** `DEFINE_DEVPROPKEY(...)` constants across device, driver package, class, interface, and container scopes; alias macros mapping display keys to container keys.
- **Dependencies:** `devpropdef.h` (property key/type machinery).
- **Integration role:** Shared identifier vocabulary for querying/storing device metadata across user-mode and system components.
- **Risks:** Key scope confusion (Device vs DeviceClass vs DeviceContainer) can produce incorrect queries; property type expectations must match retrieved data.
- **Study notes:** Organize keys by prefix family (`DEVPKEY_Device_*`, `DEVPKEY_DeviceClass_*`, etc.) and keep PID/GUID pair integrity when comparing against platform docs.

