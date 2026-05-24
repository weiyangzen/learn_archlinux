# Research: sources/gaming/wine/dlls/mfh264enc/mfh264enc.spec

Source group: `group-019012-6920998eb08c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mfh264enc/Makefile.in`
- **Purpose**: Declares a Wine DLL module `mfh264enc.dll` and its build inputs.
- **Important symbols/config**:
  - `MODULE = mfh264enc.dll`
  - `IMPORTS = combase mfplat mfuuid dmoguids strmiids wmcodecdspuuid uuid`
  - `SOURCES = mfh264enc.c mfh264enc.idl`
- **Dependencies**:
  - COM base/runtime (`combase`, `uuid`)
  - Media Foundation platform/types (`mfplat`, `mfuuid`)
  - Media/codec GUID sets (`dmoguids`, `strmiids`, `wmcodecdspuuid`)
- **Integration role**: Wires this component into Wine’s build so it exports COM server entrypoints and Media Foundation registration behavior.
- **Risks**:
  - Import set is broad; missing/changed GUID libs could break registration or COM activation.
- **Study notes**:
  - Useful as the dependency map for why `mfh264enc.c` can call `MFTRegister`, COM APIs, and GUID-based class matching.

## `sources/gaming/wine/dlls/mfh264enc/mfh264enc.c`
- **Purpose**: Implements COM class-factory forwarding and Media Foundation Transform (MFT) registration for H.264 encoder exposure.
- **Important symbols/config**:
  - `DllGetClassObject`: only serves `CLSID_MSH264EncoderMFT`.
  - `h264_encoder_factory_CreateInstance`: forwards creation to internal `CLSID_wg_h264_encoder` via `CoCreateInstance`.
  - `DllRegisterServer` / `DllUnregisterServer`: register/unregister resources and MFT.
  - Input media types registered: `IYUV`, `YV12`, `NV12`, `YUY2`; output: `H264`.
  - `MFT_ENUM_FLAG_SYNCMFT` used at registration.
  - Debug channel: `WINE_DEFAULT_DEBUG_CHANNEL(dmo)`.
- **Dependencies**:
  - COM (`IClassFactory`, `CoCreateInstance`, `IID_IUnknown`, `IID_IClassFactory`)
  - Media Foundation (`MFTRegister`, `MFTUnregister`, `MFT_REGISTER_TYPE_INFO`, `CLSID_MSH264EncoderMFT`)
  - Wine resource helpers (`__wine_register_resources`, `__wine_unregister_resources`)
- **Integration role**:
  - Acts as compatibility shim: exposes expected Microsoft CLSID while instantiating Wine/CodeWeavers encoder implementation (`CLSID_wg_h264_encoder`).
  - Registers itself as a discoverable video encoder MFT with explicit type caps.
- **Risks**:
  - Hardcoded internal CLSID must exist and be registered; otherwise activation fails.
  - Factory `AddRef/Release` are nonstandard fixed values (fine for static singleton, but atypical).
  - Registration limited to sync MFT + fixed formats; unsupported formats will not enumerate.
  - Unknown CLSIDs log `FIXME` and return `CLASS_E_CLASSNOTAVAILABLE`.
- **Study notes**:
  - This file is mostly glue/registration, not encoder logic.
  - Key behavior to trace at runtime: `DllRegisterServer` success path and downstream availability through MF transform enumeration.

## `sources/gaming/wine/dlls/mfh264enc/mfh264enc.idl`
- **Purpose**: Declares the COM coclass metadata for the H.264 encoder MFT class.
- **Important symbols/config**:
  - `#pragma makedep register` indicates build-time registration metadata generation.
  - Coclass: `CMSH264EncoderMFT`
  - `uuid(6ca50344-051a-4ded-9779-a43305165e35)` (matches expected class identity for registration).
  - `threading(both)`.
- **Dependencies**:
  - MIDL/IDL toolchain and Wine registration resource generation.
- **Integration role**:
  - Provides class registration identity consumed by `__wine_register_resources()` and used by COM lookup.
- **Risks**:
  - UUID mismatch with C-side expectations would break class resolution.
- **Study notes**:
  - Keep this in sync with any CLSID declarations used in C and registration tables.

## `sources/gaming/wine/dlls/mfh264enc/mfh264enc.spec`
- **Purpose**: Defines exported DLL entrypoints for Wine loader/ABI.
- **Important symbols/config**:
  - Private stdcall exports:
    - `DllCanUnloadNow`
    - `DllGetClassObject`
    - `DllRegisterServer`
    - `DllUnregisterServer`
- **Dependencies**:
  - Relies on matching implementations in module/object outputs (or shared stubs where applicable).
- **Integration role**:
  - Ensures COM server lifecycle and registration functions are callable by system tooling.
- **Risks**:
  - Export signature drift can cause runtime loader or COM registration failures.
- **Study notes**:
  - Cross-check with `mfh264enc.c` for implemented entrypoints and expected private exposure semantics.

