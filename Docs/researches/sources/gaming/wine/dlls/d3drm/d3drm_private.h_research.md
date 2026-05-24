# Research: sources/gaming/wine/dlls/d3drm/d3drm_private.h

Source group: `group-018642-9d50b150cbfa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/d3drm/Makefile.in`
- **Purpose:** Build definition for `d3drm.dll` (Wine Direct3D Retained Mode module).
- **Important configuration:**
  - `MODULE = d3drm.dll`, `IMPORTLIB = d3drm`.
  - `IMPORTS = d3dxof ddraw` ties runtime to DirectX file parsing and DirectDraw.
  - `EXTRADLLFLAGS = -Wb,--prefer-native` indicates preference behavior toward native DLL.
  - Version metadata identifies this as Direct3D Retained Mode utility implementation.
  - `SOURCES` lists core object implementations (`device`, `face`, `frame`, `meshbuilder`, etc.).
- **Dependencies:** Wine build system + imported DLLs (`d3dxof`, `ddraw`).
- **Integration role:** Declares compilation unit boundaries; determines which object implementations are shipped in this DLL.
- **Risks:** Any missing/incorrect source list or import mismatch can cause unresolved symbols or runtime behavior drift vs native.
- **Study notes:** Use this file to map subsystem coverage quickly before diving into implementation files.

## FILE: `sources/gaming/wine/dlls/d3drm/d3drm.c`
- **Purpose:** Main COM factory/runtime for `IDirect3DRM`, `IDirect3DRM2`, `IDirect3DRM3`; object creation, version bridging, and `.x` load pipeline.
- **Important symbols/configuration:**
  - `struct d3drm` holds three interface vtables and separate refcounts (`ref1/ref2/ref3`, `iface_count`).
  - `Direct3DRMCreate()` allocates and initializes the root object.
  - `d3drm3_CreateObject()` uses CLSID→creator dispatch table (`texture`, `device`, `viewport`, `face`, `meshbuilder`, `frame`, `light`, `material`, `mesh`, `animation`, `wrap`).
  - `d3drm3_Load()` + `load_data()` implement DirectX file template loading with GUID filtering and callback dispatch.
  - Many methods are explicit stubs (`E_NOTIMPL`/`FIXME`) across all interface versions.
- **Dependencies:**
  - Internal creators from other module files (`d3drm_device_create`, `d3drm_mesh_builder_create`, etc.).
  - `dxfile` APIs (`DirectXFileCreate`, enum/data interfaces) and templates string from private header.
  - DirectDraw/Direct3D interfaces for device and texture creation paths.
- **Integration role:** Central hub that routes legacy API versions to v3 behavior and wires higher-level object graph construction/loading.
- **Risks:**
  - Large stub surface means incomplete API parity.
  - Mixed return conventions (`D3DRM_OK`, `S_OK`, various D3DRMERR codes) can cause caller-compat edge cases.
  - Potential fragility in load parsing and callback sequencing.
  - `DllGetClassObject()` is nonfunctional (`CLASS_E_CLASSNOTAVAILABLE`), so activation depends on `Direct3DRMCreate`.
- **Study notes:** Prioritize `d3drm3_CreateObject`, `d3drm3_Load`, and version-forwarding functions to understand real vs stubbed behavior.

## FILE: `sources/gaming/wine/dlls/d3drm/d3drm.spec`
- **Purpose:** Export table for DLL entry points and helper math/color/vector APIs.
- **Important symbols/configuration:**
  - Exports utility functions (`D3DRMColorGet*`, quaternion/vector ops, color creators, matrix/quaternion conversions).
  - Exports `Direct3DRMCreate`.
  - `DllCanUnloadNow` and `DllGetClassObject` marked `-private`.
- **Dependencies:** Must match implemented symbols across compilation units.
- **Integration role:** ABI contract for consumers loading `d3drm.dll`.
- **Risks:** Exported symbols that are stubbed or partially implemented may satisfy linking but fail functionally.
- **Study notes:** Use together with implementation files to spot ABI-vs-feature gaps.

## FILE: `sources/gaming/wine/dlls/d3drm/d3drm_main.c`
- **Purpose:** Shared base-object lifecycle utilities for D3DRM objects.
- **Important symbols/configuration:**
  - `d3drm_object_init`, `d3drm_object_cleanup`.
  - Destroy callback management via internal `struct destroy_callback` list.
  - Name/class/appdata helpers: `d3drm_object_set_name`, `get_name`, `get_class_name`.
- **Dependencies:** `wine/list.h` intrusive list primitives; memory allocation/free.
- **Integration role:** Common ownership/metadata behavior reused by concrete object types (`device`, `face`, etc.).
- **Risks:**
  - Callback execution during cleanup can re-enter client code; lifecycle ordering matters.
  - API returns `D3DRM_OK` even if delete callback target not found (silent no-op).
- **Study notes:** This file defines consistent object semantics; compare each object’s AddRef/Release with these helpers for leak/lifetime analysis.

## FILE: `sources/gaming/wine/dlls/d3drm/d3drm_private.h`
- **Purpose:** Internal type system and shared declarations for the whole `d3drm` module.
- **Important symbols/configuration:**
  - Core structs: `d3drm_texture`, `d3drm_frame`, `d3drm_viewport`, `d3drm_device`, `d3drm_face`, `d3drm_mesh_builder`, `d3drm_mesh`, `d3drm_light`, `d3drm_material`, `d3drm_animation`, `d3drm_wrap`.
  - Shared base `struct d3drm_object` with ref/appdata/destroy callbacks/name/classname.
  - Factory and helper declarations (`*_create`, device init/destroy, mesh loader).
  - File-load support (`struct d3drm_file_header`, `extern char templates[]`).
  - Inline color helpers (`d3drm_color_component`, `d3drm_set_color`).
- **Dependencies:** `dxfile.h`, `d3drmwin.h`, `rmxfguid.h`, Wine debug/list infrastructure.
- **Integration role:** Contract between implementation units; defines object layout used by `CONTAINING_RECORD` and vtable bindings.
- **Risks:**
  - Layout changes are high-impact across all C files.
  - Some fields imply unimplemented behavior (e.g., arrays/material mappings) that may be partially used.
- **Study notes:** Start here for mental model of retained-mode object graph and cross-file ownership links.

## FILE: `sources/gaming/wine/dlls/d3drm/device.c`
- **Purpose:** Implementation of `IDirect3DRMDevice`, `IDirect3DRMDevice2`, `IDirect3DRMDevice3`, and `IDirect3DRMWinDevice`.
- **Important symbols/configuration:**
  - Creation/lifecycle: `d3drm_device_create`, `d3drm_device_destroy`, `unsafe_impl_from_IDirect3DRMDevice3`.
  - Backend setup paths:
    - `d3drm_device_init` (surface/ddraw + optional z-buffer + device creation by version).
    - `d3drm_device_create_surfaces_from_clipper`.
    - `d3drm_device_set_ddraw_device_d3d` and `InitFromD3D2` bridge.
  - Stateful properties implemented: dither, quality, render mode, width/height, appdata/name/class.
  - Large set of methods are stubs (`Clone`, update callbacks, texture format/state changes, etc.).
- **Dependencies:** DirectDraw + Direct3D v1/v2/v3 COM interfaces; shared object helpers from `d3drm_main.c`.
- **Integration role:** Rendering-device bridge used by top-level `d3drm.c` creation APIs (`CreateDeviceFromSurface/D3D/Clipper`).
- **Risks:**
  - Reinitialization/ownership paths are complex; comments note intentional leak behavior in one path.
  - Inconsistent error handling compatibility (e.g., `GetDirect3DDevice2` v2 returns `D3DRM_OK` even on QI failure by design).
  - Many stubs mean limited runtime feature completeness.
- **Study notes:** Track ref/addref/release of `ddraw`, surfaces, and d3d devices carefully; this file is critical for leak/crash debugging.

## FILE: `sources/gaming/wine/dlls/d3drm/face.c`
- **Purpose:** Implementation of `IDirect3DRMFace` and `IDirect3DRMFace2`.
- **Important symbols/configuration:**
  - `d3drm_face_create` initializes both interface versions and class metadata (`"Face"`).
  - Implemented core object features: COM lifetime/QI, appdata/name/class, destroy callbacks, face color setters/getters.
  - Most geometry/material/texture APIs are stubs (`AddVertex`, normals, texture coords, material binding, getters).
- **Dependencies:** Shared object utilities and color helper (`d3drm_set_color`) from private/common modules.
- **Integration role:** Minimal face object support, likely used as placeholder or for compatibility when face-level APIs are called.
- **Risks:**
  - Heavy stub coverage means face editing/query APIs are mostly nonfunctional.
  - Callers relying on actual vertex/material state will not get expected behavior.
- **Study notes:** Current practical functionality is metadata + color only; full mesh/face semantics likely live elsewhere (`meshbuilder`) or remain unimplemented.

