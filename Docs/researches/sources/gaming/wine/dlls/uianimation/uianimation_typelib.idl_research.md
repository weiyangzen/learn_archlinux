# Research: sources/gaming/wine/dlls/uianimation/uianimation_typelib.idl

Source group: `group-019523-77f36b99f085`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/uianimation/Makefile.in`
- **Purpose**: Builds `uianimation.dll` in Wine and declares generated/compiled sources.
- **Important symbols/config**:
  - `MODULE = uianimation.dll`
  - `IMPORTS = uuid` (links UUID/GUID support used by COM/IID/CLSID logic)
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native Windows DLL when available)
  - `SOURCES`: `main.c`, `uianimation_reg.idl`, `uianimation_typelib.idl`
- **Dependencies**: Wine build system (`widl`, spec handling), `uuid` import.
- **Integration role**: Wiring point connecting C implementation + COM registration IDL + typelib IDL into one COM DLL artifact.
- **Risks**: `--prefer-native` can mask Wine implementation gaps during runtime/testing because native DLL may be chosen.

### FILE: `sources/gaming/wine/dlls/uianimation/main.c`
- **Purpose**: Core COM server implementation for UI Animation classes in Wine (`DllGetClassObject` and class factories), with mostly skeletal interface implementations.
- **Important symbols/config**:
  - `struct class_factory` + shared `IClassFactoryVtbl`.
  - Implemented coclass factories:
    - `manager_cf` → `IUIAnimationManager`
    - `timer_cf` → `IUIAnimationTimer`
    - `transition_cf` → `IUIAnimationTransitionFactory`
    - `library_cf` → `IUIAnimationTransitionLibrary`
  - `DllGetClassObject` maps CLSIDs to those factories.
  - Object structs with COM refcounting: `manager`, `timer`, `animation_var`, `animation_storyboard`, `tr_factory`, `tr_library`.
- **Dependencies**:
  - Win32/COM headers: `objbase.h`, `oaidl.h`, `ocidl.h`, `rpcproxy.h`, `uianimation.h`.
  - Wine diagnostics: `WINE_DEFAULT_DEBUG_CHANNEL(uianimation)`, `TRACE`, `FIXME`.
- **Integration role**:
  - Exposes creatable COM classes declared in `uianimation_reg.idl`.
  - Provides minimal object construction so apps can instantiate key UIAnimation interfaces.
- **Risks**:
  - Most methods are stubs (`E_NOTIMPL`, some `S_OK` without behavior), so call success may not imply real functionality.
  - Inconsistent HRESULT semantics (some operations return `S_OK` while still `FIXME`; `Schedule` returns literal `0`).
  - `IClassFactory` refcount is nonstandard constant (`AddRef=2`, `Release=1`), acceptable for static singleton factory pattern but easy to misread.
  - `outer` aggregation parameter is ignored in create paths.
  - `animation_var.initial` is stored but not surfaced by getters (all unimplemented), so state is effectively unused.
- **Study notes**:
  - Good file to trace Wine’s COM skeleton pattern: `QueryInterface` + interlocked refcount + factory dispatch.
  - To assess practical behavior, focus first on methods that currently return `S_OK` despite no real state machine (`manager_Update`, some handler setters).

### FILE: `sources/gaming/wine/dlls/uianimation/uianimation.spec`
- **Purpose**: Declares exported DLL entry points for Wine loader.
- **Important symbols/config**:
  - Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies**: Must match implementations/provided defaults in the DLL build pipeline.
- **Integration role**: Enables COM activation and registration hooks via standard in-proc server exports.
- **Risks**: If corresponding implementations are missing/auto-generated unexpectedly, runtime registration/activation behavior may diverge.

### FILE: `sources/gaming/wine/dlls/uianimation/uianimation_reg.idl`
- **Purpose**: COM registration metadata for UIAnimation coclasses.
- **Important symbols/config**:
  - `#pragma makedep register` (generate registration resources)
  - Coclasses + CLSIDs + `threading(both)`:
    - `UIAnimationTimer` `{bfcd4a0c-06b6-4384-b768-0daa792c380e}`
    - `UIAnimationManager` `{4c1fc63a-695c-47e8-a339-1a194be3d0b8}`
    - `UIAnimationTransitionFactory` `{8a9b1cdd-fcd7-419c-8b44-42fd17db1887}`
    - `UIAnimationTransitionLibrary` `{1d6322ad-aa85-4ef5-a828-86d71067d145}`
- **Dependencies**: Interface definitions must exist in imported type info (`uianimation.idl` via typelib path).
- **Integration role**: Registry-facing contract that must align with CLSID checks in `DllGetClassObject`.
- **Risks**: Any CLSID mismatch between this file and `main.c` class dispatch would break activation.

### FILE: `sources/gaming/wine/dlls/uianimation/uianimation_typelib.idl`
- **Purpose**: Type library generation wrapper for UIAnimation interfaces.
- **Important symbols/config**:
  - `#pragma makedep typelib`
  - `#include "uianimation.idl"`
- **Dependencies**: Full interface/type definitions are delegated to `uianimation.idl`.
- **Integration role**: Produces typelib metadata for COM clients/tooling (automation/introspection/signature binding).
- **Risks**: If `uianimation.idl` evolves without corresponding implementation progress, typelib can advertise capabilities that runtime methods still stub out.

