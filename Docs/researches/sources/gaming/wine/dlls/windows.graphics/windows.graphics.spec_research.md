# Research: sources/gaming/wine/dlls/windows.graphics/windows.graphics.spec

Source group: `group-019668-fc8338ab876d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/windows.graphics/Makefile.in`
- **Purpose**: Declares the `windows.graphics.dll` Wine module and its build inputs.
- **Important config/symbols**:
  - `MODULE = windows.graphics.dll`
  - `IMPORTS = combase` (COM/WinRT base runtime dependency)
  - `SOURCES = classes.idl main.c`
- **Dependencies**: Build-time IDL compilation and COM base import (`combase`) for activation/factory patterns.
- **Integration role**: Minimal module wiring that turns WinRT type metadata (`classes.idl`) plus runtime glue (`main.c`) into a loadable DLL.
- **Risks**: Very small source set suggests intentionally partial implementation; functionality depends heavily on stub behavior in `main.c`.
- **Study notes**: Track future additions to `SOURCES`; that will indicate which WinRT Graphics APIs are being brought online next.

### FILE: `sources/gaming/wine/dlls/windows.graphics/classes.idl`
- **Purpose**: Registers WinRT runtime classes exposed by this DLL under `Windows.Graphics.Display`.
- **Important symbols/configuration**:
  - `#pragma makedep register` and `#pragma winrt ns_prefix` (Wine IDL generation/registration behavior).
  - Imports `windows.graphics.display.idl`.
  - Declares runtime classes: `AdvancedColorInfo`, `DisplayInformation`.
- **Dependencies**: Relies on external WinRT display IDL definitions (`windows.graphics.display.idl`) for interface/type contracts.
- **Integration role**: Provides metadata/class declarations needed for activation lookup and header/proxy generation.
- **Risks**: Declared runtime classes may outpace actual implementation (activation only appears to target `DisplayInformation` currently).
- **Study notes**: Compare declared classes vs `DllGetActivationFactory` mappings to spot metadata/runtime mismatches.

### FILE: `sources/gaming/wine/dlls/windows.graphics/main.c`
- **Purpose**: Implements the DLL’s WinRT activation entrypoints and a static factory object for `DisplayInformation`.
- **Important symbols/configuration**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(display)` for logging.
  - `struct display_info_statics` combines:
    - `IActivationFactory`
    - `IDisplayInformationStatics`
    - manual `LONG ref`
  - Factory vtable methods: `factory_QueryInterface`, `factory_AddRef`, `factory_Release`, `factory_ActivateInstance` (stub), and `IInspectable` methods (mostly stubbed).
  - `DEFINE_IINSPECTABLE(...)` used to forward `IDisplayInformationStatics` COM identity/lifetime methods to base `IInspectable` implementation.
  - `DllGetActivationFactory`: resolves class name and returns factory only for `RuntimeClass_Windows_Graphics_Display_DisplayInformation`.
  - `DllGetClassObject`: always `CLASS_E_CLASSNOTAVAILABLE`.
- **Dependencies**:
  - Win32/COM/WinRT: `activation.h`, `winstring.h`, `windows.graphics.display.h`.
  - Wine utility/macros: `debugstr_guid`, `debugstr_hstring`, `TRACE`, `FIXME`.
- **Integration role**: Acts as WinRT activation bridge so callers asking for `Windows.Graphics.Display.DisplayInformation` can obtain an activation factory/statics interface.
- **Risks**:
  - Most API surface returns `E_NOTIMPL` (`GetForCurrentView`, auto-rotation getters/setters, event add/remove, activation instance, trust/class name/IID queries).
  - `factory`/`out` pointers are written without visible null checks; caller misuse could crash.
  - Static singleton with refcount never freed is fine for process-lifetime singleton, but not unload-aware.
  - `DllGetClassObject` unavailable means classic COM class activation path is intentionally unsupported.
- **Study notes**: Functional behavior today is mainly “identity and interface exposure,” not display logic; this is a scaffold for incremental API completion.

### FILE: `sources/gaming/wine/dlls/windows.graphics/private.h`
- **Purpose**: Internal include hub and helper macro layer for WinRT interface boilerplate.
- **Important symbols/configuration**:
  - `COBJMACROS` enables COM-style method macros.
  - Includes core Win32 and WinRT headers, especially `windows.graphics.display.h`.
  - `WIDL_using_Windows_Foundation` and `WIDL_using_Windows_Graphics_Display` configure generated header namespace usage.
  - `DEFINE_IINSPECTABLE_` / `DEFINE_IINSPECTABLE` macros auto-generate `QueryInterface`/`AddRef`/`Release` and `IInspectable` forwarding methods.
- **Dependencies**: Strongly coupled to Wine COM conventions (`CONTAINING_RECORD`, interface layout assumptions) and generated WIDL headers.
- **Integration role**: Reduces repetitive COM glue in implementation files and enforces a consistent forwarding pattern.
- **Risks**:
  - Macro-heavy indirection can hide control flow and error handling during debugging.
  - Correctness depends on exact struct member naming/layout (`iface_type##_iface`, base iface member).
- **Study notes**: Understanding these macros is key to reading Wine WinRT code quickly; most interface wrappers will follow this pattern.

### FILE: `sources/gaming/wine/dlls/windows.graphics/windows.graphics.spec`
- **Purpose**: Declares exported DLL entrypoints for Wine loader/ABI.
- **Important symbols/configuration**:
  - Private stdcall exports:
    - `DllGetActivationFactory(ptr ptr)`
    - `DllCanUnloadNow()`
    - `DllGetClassObject(ptr ptr ptr)`
- **Dependencies**: Export table must match implemented or generated symbols during build.
- **Integration role**: Defines how external consumers (and Wine runtime) call into module activation/unload/class-object paths.
- **Risks**:
  - `DllCanUnloadNow` is exported but not shown in provided C source; likely autogenerated stub or provided elsewhere. If stubbed, unload semantics may be non-functional.
  - Marked `-private`, so this is runtime-internal rather than general app-facing export surface.
- **Study notes**: Check generated/stub outputs to confirm actual `DllCanUnloadNow` behavior and HRESULT returned at runtime.

