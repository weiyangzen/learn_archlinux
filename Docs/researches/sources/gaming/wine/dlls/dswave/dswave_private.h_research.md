# Research: sources/gaming/wine/dlls/dswave/dswave_private.h

Source group: `group-018797-40b34851fb3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/dswave/Makefile.in`
- **Purpose**: Build definition for `dswave.dll` (Wine’s DirectMusic Wave COM module).
- **Important config/symbols**:
  - `MODULE = dswave.dll`
  - `IMPORTS = dxguid uuid ole32 advapi32`
  - `PARENTSRC = ../dmusic` (shares DirectMusic build context)
  - Version metadata and `VER_OLESELFREGISTER = 1` (self-registration support expected).
  - `SOURCES`: `dmobject.c`, `dswave.idl`, `dswave_main.c`, `wave.c`.
- **Dependencies**:
  - COM/registration stack (`ole32`, `advapi32`), GUID definitions (`dxguid`, `uuid`).
- **Integration role**:
  - Connects class registration (`dmobject.c`), COM metadata (`.idl`), class factory entry (`dswave_main.c`), and object implementation (`wave.c`) into one DLL.
- **Risks**:
  - Behavior depends heavily on `wave.c` + `dmobject.c`; this file alone cannot validate functional completeness.
- **Study notes**:
  - Cross-check `dmobject.c` for `DllRegisterServer`/`DllUnregisterServer` path and registry contract.

## FILE: `sources/gaming/wine/dlls/dswave/dswave.idl`
- **Purpose**: Declares COM coclass for DirectSound Wave object.
- **Important symbols/configuration**:
  - `coclass DirectSoundWave { interface IDirectSoundWave; }`
  - UUID: `8a667154-f9cb-11d2-ad8a-0060b0575abc`
  - `threading(both)`, `progid("Microsoft.DirectSoundWave.1")`, version-independent progid.
  - `#pragma makedep register` ties into registration generation.
- **Dependencies**:
  - Requires `IDirectSoundWave` interface definition from imported DirectMusic headers.
- **Integration role**:
  - Source of COM registration/type metadata consumed by build/registration tooling.
- **Risks**:
  - Any GUID/progid mismatch against Windows behavior would break COM activation compatibility.
- **Study notes**:
  - Verify CLSID/progid values against upstream DirectMusic expectations in related Wine modules.

## FILE: `sources/gaming/wine/dlls/dswave/dswave.spec`
- **Purpose**: Defines exported DLL entry points.
- **Important symbols**:
  - Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies**:
  - Implementations are split across module sources (not all in `dswave_main.c`).
- **Integration role**:
  - Makes DLL consumable via COM loader and Wine registration flow.
- **Risks**:
  - Missing/inconsistent implementations behind these exports would cause load/registration failures.
- **Study notes**:
  - Map each export to concrete function definitions in `dmobject.c`/`dswave_main.c`.

## FILE: `sources/gaming/wine/dlls/dswave/dswave_main.c`
- **Purpose**: Implements COM class factory and `DllGetClassObject` for `CLSID_DirectSoundWave`.
- **Important symbols/logic**:
  - `IClassFactoryImpl` + static singleton `Wave_CF`.
  - `WaveCF_QueryInterface`: supports only `IID_IUnknown` and `IID_IClassFactory`.
  - `WaveCF_CreateInstance`: rejects aggregation, calls `wave_create(&object)`, then `QueryInterface` on requested IID.
  - `WaveCF_AddRef/Release`: constant return values (non-heap static factory pattern).
  - `DllGetClassObject`: returns factory only when CLSID is `CLSID_DirectSoundWave` and IID is `IID_IClassFactory`.
- **Dependencies**:
  - `wave_create` from `wave.c`.
  - DirectMusic GUIDs/interfaces via `dmusici.h`, `dmusic_wave.h`.
  - Debug helpers from Wine (`WINE_DEFAULT_DEBUG_CHANNEL`, `debugstr_dmguid`).
- **Integration role**:
  - COM activation bridge from system loader to actual wave object implementation.
- **Risks**:
  - `WaveCF_CreateInstance` dereferences `ret_iface` without null check.
  - `DllGetClassObject` does not check `ppv` for null before write.
  - Strict `IID_IClassFactory` gate in `DllGetClassObject` may reject callers expecting `IUnknown` fallback.
  - `LockServer` is a stub (`S_OK` only), so unload/lock semantics rely elsewhere.
- **Study notes**:
  - Inspect `wave.c` for supported interfaces and object lifetime.
  - Inspect `DllCanUnloadNow` path to confirm static factory + object ref tracking coherence.

## FILE: `sources/gaming/wine/dlls/dswave/dswave_private.h`
- **Purpose**: Internal umbrella header for dswave sources.
- **Important symbols/configuration**:
  - Include guard `__WINE_DSWAVE_PRIVATE_H`.
  - `#define COBJMACROS` for COM macro-style calls.
  - Pulls in Win32 base headers, Wine debug/list, and DirectMusic headers (`dmusici.h`, `dmusicf.h`, `dmusics.h`).
- **Dependencies**:
  - Centralizes compile-time dependencies for module internals.
- **Integration role**:
  - Keeps source files consistent on COM/DirectMusic/Wine types and macros.
- **Risks**:
  - Broad include surface can hide unnecessary coupling and increase rebuild churn.
- **Study notes**:
  - Good checkpoint for identifying module-wide API surface before deeper per-file tracing.

