# Research: sources/gaming/wine/dlls/windows.system.profile.systemid/windows.system.profile.systemid.spec

Source group: `group-019697-a71b4375d63d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/windows.system.profile.systemid/Makefile.in`
- **Purpose**: Declares the Wine DLL build unit for `windows.system.profile.systemid.dll`.
- **Key config/symbols**:
  - `MODULE = windows.system.profile.systemid.dll`
  - `IMPORTS = combase` (WinRT/COM base dependency)
  - `SOURCES = classes.idl main.c`
- **Dependencies**: Build-time IDL generation plus COM/WinRT runtime support via `combase`.
- **Integration role**: Wires this DLL into Wine’s module system as the WinRT `Windows.System.Profile.SystemIdentification` provider.
- **Risks**: Minimal here; correctness depends on `main.c` and generated headers from `classes.idl`.
- **Study notes**: If behavior is missing, start in `main.c`; if type/signature issues appear, inspect generated outputs from `classes.idl`.

## FILE: `sources/gaming/wine/dlls/windows.system.profile.systemid/classes.idl`
- **Purpose**: Declares WinRT runtime class metadata for `Windows.System.Profile.SystemIdentification`.
- **Key config/symbols**:
  - `#pragma makedep register` (registers dependency/build metadata)
  - `#pragma winrt ns_prefix` (WinRT namespace handling)
  - `import "windows.system.profile.idl";`
  - `namespace Windows.System.Profile { runtimeclass SystemIdentification; }`
- **Dependencies**: Relies on base profile IDL definitions from `windows.system.profile.idl`.
- **Integration role**: Drives generated ABI declarations/constants used by the C implementation and activation lookup.
- **Risks**: If runtimeclass name/signature drifts from implementation, activation or interface binding breaks.
- **Study notes**: Confirm generated `RuntimeClass_Windows_System_Profile_SystemIdentification` matches `DllGetActivationFactory` string checks.

## FILE: `sources/gaming/wine/dlls/windows.system.profile.systemid/main.c`
- **Purpose**: Implements WinRT activation and partial `SystemIdentification` functionality.
- **Important symbols/configuration**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(systemid)` for trace/fixme logging.
  - `struct system_id_statics`: exposes both `IActivationFactory` and `ISystemIdentificationStatics`.
  - `struct system_identification_info`: concrete `ISystemIdentificationInfo` object with `IBuffer *system_id` and `SystemIdentificationSource`.
  - `DEFINE_IINSPECTABLE(system_id_statics, ...)` macro-generated forwarding for statics interface.
  - Exported entry points implemented: `DllGetClassObject` (returns `CLASS_E_CLASSNOTAVAILABLE`), `DllGetActivationFactory` (class-name-based factory return).
- **Behavior summary**:
  - `factory_QueryInterface` supports `IUnknown/IInspectable/IActivationFactory/ISystemIdentificationStatics`.
  - `system_id_statics_GetSystemIdForPublisher` is a **semi-stub**: allocates info object, calls `get_system_id`.
  - `get_system_id` creates `Windows.Storage.Streams.Buffer` of length `0` and sets source to `SystemIdentificationSource_None` with FIXME “returning empty ID”.
  - `GetSystemIdForUser` is `E_NOTIMPL`.
  - Many WinRT metadata methods (`GetIids`, `GetRuntimeClassName`, `GetTrustLevel`) and `ActivateInstance` are `E_NOTIMPL`.
- **Dependencies**:
  - WinRT activation APIs: `RoGetActivationFactory`, `WindowsCreateString`, `WindowsDeleteString`.
  - Stream buffer ABI: `IBufferFactory`, `IBuffer`.
  - Interface/type definitions from generated Windows headers.
- **Integration role**: Acts as Wine’s compatibility shim for apps calling `Windows.System.Profile.SystemIdentification` APIs.
- **Risks**:
  - Functional gap: always empty system ID and `Source_None`; apps needing stable hardware/publisher IDs may misbehave.
  - Surface incompleteness: multiple `E_NOTIMPL` stubs can break callers expecting full WinRT contract.
  - Defensive checks are incomplete in some entry points (for example no explicit null check before writing `*factory` in `DllGetActivationFactory`).
- **Study notes**:
  - Priority path for feature-completeness: implement real ID derivation policy in `get_system_id`, then `GetSystemIdForUser`.
  - Validate COM lifetime/ownership around `IBuffer` stays consistent when replacing stubbed ID creation.

## FILE: `sources/gaming/wine/dlls/windows.system.profile.systemid/private.h`
- **Purpose**: Internal header for WinRT/COM includes and reusable interface-forwarding macros.
- **Important symbols/configuration**:
  - `COBJMACROS` enabled for COM-style method macros.
  - `WIDL_using_Windows_System_Profile` and `WIDL_using_Windows_Storage_Streams` control generated header exposure.
  - `DEFINE_IINSPECTABLE_` / `DEFINE_IINSPECTABLE` macros generate boilerplate forwarding methods from interface-specific vtables to a base `IInspectable`.
- **Dependencies**:
  - Core Win32/WinRT headers: `windef.h`, `winbase.h`, `winstring.h`, `activation.h`, `roapi.h`.
  - Generated ABI headers: `windows.system.profile.h`, `windows.storage.streams.h`.
- **Integration role**: Reduces duplicated COM/WinRT glue code and standardizes forwarding behavior in implementation files.
- **Risks**:
  - Macro indirection can hide control flow and make debugging interface mismatch issues harder.
  - Assumes embedding/layout conventions (`CONTAINING_RECORD`) are strictly respected.
- **Study notes**: When adding new WinRT statics/interfaces, this macro pattern is the expected implementation style in Wine DLLs.

## FILE: `sources/gaming/wine/dlls/windows.system.profile.systemid/windows.system.profile.systemid.spec`
- **Purpose**: Defines exported DLL entry points for Wine’s loader/ABI.
- **Important symbols/configuration**:
  - `DllGetActivationFactory(ptr ptr)` exported `-private`.
  - `DllCanUnloadNow()` exported `-private`.
  - `DllGetClassObject(ptr ptr ptr)` exported `-private`.
- **Dependencies**: Must align with C implementations and calling conventions (`stdcall`).
- **Integration role**: Makes WinRT activation/class-object hooks visible to Wine runtime.
- **Risks**:
  - Export/implementation drift risk (verify `DllCanUnloadNow` provider exists in final linked module path).
  - Any signature mismatch causes runtime load/dispatch failures.
- **Study notes**: Cross-check spec exports against symbol table and actual behavior during activation tests.

