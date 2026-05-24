# Research: sources/gaming/wine/dlls/directmanipulation/directmanipulation.spec

Source group: `group-018746-4391470be964`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/directmanipulation/Makefile.in`
- **Purpose**: Builds Wine’s `directmanipulation.dll`.
- **Important configuration**
  - `MODULE = directmanipulation.dll`
  - `IMPORTS = uuid` (GUID/COM identity dependency)
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native Windows DLL when available)
  - `SOURCES`: `directmanip.idl`, `directmanipulation.c`
- **Dependencies**: Wine build system + `uuid` import lib; IDL is part of registration/type metadata pipeline.
- **Integration role**: Declares this DLL as a COM-facing subsystem module in Wine’s `dlls` tree.
- **Risks**
  - `--prefer-native` can mask Wine implementation gaps during runtime/testing.
- **Study notes**
  - Track behavior differences between native fallback and builtin implementation when debugging app compatibility.

### `sources/gaming/wine/dlls/directmanipulation/directmanip.idl`
- **Purpose**: Declares COM coclasses exposed by the DLL.
- **Important symbols**
  - `DirectManipulationManager` (`uuid 54e211b6-...`) with `IDirectManipulationManager` default + `...Manager2`
  - `DirectManipulationSharedManager` (`uuid 99793286-...`) same interface set
  - `DCompManipulationCompositor` (`uuid 79dea627-...`) with default `IDirectManipulationCompositor`, plus `...Compositor2` and `IDirectManipulationFrameInfoProvider`
  - `threading(both)` on all coclasses
- **Dependencies**: Relies on interface/type declarations from `directmanipulation.h`/related SDK IDLs.
- **Integration role**: Defines CLSID/interface mapping consumed by COM activation and `DllGetClassObject` implementation.
- **Risks**
  - If C-side class factory/interface support diverges from IDL declarations, activation succeeds but methods may fail unexpectedly.
- **Study notes**
  - Compare these coclasses directly against `DllGetClassObject` dispatch in `directmanipulation.c` for completeness.

### `sources/gaming/wine/dlls/directmanipulation/directmanipulation.c`
- **Purpose**: Core COM implementation for Direct Manipulation manager/compositor/viewport/content/update-manager in Wine.
- **Important symbols and structure**
  - Object structs with embedded COM interfaces + refcount:
    - `directmanipulation` (`IDirectManipulationManager2`, cached `IDirectManipulationUpdateManager*`)
    - `directupdatemanager`
    - `directviewport` (`IDirectManipulationViewport2`)
    - `primarycontext` (dual: `IDirectManipulationPrimaryContent` + `IDirectManipulationContent`)
    - `directcompositor` (`IDirectManipulationCompositor2` + `IDirectManipulationFrameInfoProvider`)
  - Factory helpers: `create_update_manager()`, `create_viewport()`
  - COM entrypoints:
    - `DirectManipulation_CreateInstance()`
    - `DirectCompositor_CreateInstance()`
    - `DllGetClassObject()` routes CLSIDs to `direct_factory`/`compositor_factory`
- **Dependencies**
  - Win32/COM headers: `windef.h`, `winbase.h`, `oleidl.h`, `rpcproxy.h`
  - Wine debug infra: `wine/debug.h`, `WINE_DEFAULT_DEBUG_CHANNEL(manipulation)`
  - Direct Manipulation API declarations: `directmanipulation.h`
- **Integration role**
  - Provides class factories for:
    - `CLSID_DirectManipulationManager`
    - `CLSID_DirectManipulationSharedManager`
    - `CLSID_DCompManipulationCompositor`
  - Supplies minimal interface identity and object lifetime semantics so apps can instantiate/query key COM objects.
- **Current implementation profile**
  - Broad method surface exists, but most methods are `FIXME` + `E_NOTIMPL`.
  - Some methods return success placeholders (`S_OK`) without substantive behavior (e.g., `SetContentRect`, `SetViewportRect`, `SetViewportOptions`, `ActivateConfiguration`).
  - Partial object creation works (`CreateViewport`, `GetUpdateManager`, `GetPrimaryContent` for primary-content IID).
- **Risks**
  - **Behavioral false positives**: `S_OK` on non-functional methods may make callers assume state changed when it did not.
  - **Feature incompleteness**: input processing, event handlers, transforms, compositor flush/frame timing are unimplemented.
  - **Interop gaps**: limited `QueryInterface` coverage and many unsupported IIDs.
- **Study notes**
  - Prioritize method-return auditing (`S_OK` vs `E_NOTIMPL`) for app compatibility triage.
  - Map each `FIXME` to real app call paths to identify highest-value implementation targets.
  - Validate refcount ownership around cached manager pointers and dual-interface objects during future expansions.

### `sources/gaming/wine/dlls/directmanipulation/directmanipulation.spec`
- **Purpose**: Export table for the DLL.
- **Important exports**
  - `DllGetClassObject` and `DllCanUnloadNow` marked `-private`
  - `DllRegisterServer` / `DllUnregisterServer` exported
  - `InitializeDManipHook` and `DllGetActivationFactory` currently `stub`
- **Dependencies**: Wine spec-based export mechanism; COM loader expects class object export.
- **Integration role**: Connects PE exports to COM activation/runtime plumbing in Wine.
- **Risks**
  - Stubbed exports indicate missing activation/hook paths for some consumers.
- **Study notes**
  - Cross-check actual implemented functions in C vs spec stubs/private exports to spot ABI surface still pending.

