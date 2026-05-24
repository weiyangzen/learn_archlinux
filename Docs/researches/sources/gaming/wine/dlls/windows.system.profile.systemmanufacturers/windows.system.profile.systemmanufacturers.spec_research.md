# Research: sources/gaming/wine/dlls/windows.system.profile.systemmanufacturers/windows.system.profile.systemmanufacturers.spec

Source group: `group-019699-11262ed81045`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/windows.system.profile.systemmanufacturers/Makefile.in`
- **Purpose:** Declares the Wine DLL build unit for WinRT namespace `Windows.System.Profile.SystemManufacturers`.
- **Important config/symbols:** `MODULE = windows.system.profile.systemmanufacturers.dll`, `SOURCES = classes.idl main.c`.
- **Dependencies:** `IMPORTS = combase oleaut32` (COM/WinRT activation + BSTR/Variant support).
- **Integration role:** Wires IDL-generated WinRT type metadata with runtime implementation in `main.c`.
- **Risks:** Minimal build file risk; if WMI usage evolves, additional import/link requirements may surface.
- **Study notes:** Confirms this is a small, statics-focused WinRT shim, not a full class-object COM server.

### `sources/gaming/wine/dlls/windows.system.profile.systemmanufacturers/classes.idl`
- **Purpose:** Registers WinRT runtime class declarations for this DLL.
- **Important symbols/configuration:** `#pragma makedep register`, `#pragma winrt ns_prefix`, runtime class `Windows.System.Profile.SystemManufacturers.SmbiosInformation`.
- **Dependencies:** Imports `windows.system.profile.systemmanufacturers.idl` (interface/type contracts defined there).
- **Integration role:** Enables runtime class name resolution used by `DllGetActivationFactory`.
- **Risks:** If imported IDL contract changes and this file is not kept aligned, activation/type metadata mismatch can occur.
- **Study notes:** Only declares class presence; behavior is entirely in `main.c`.

### `sources/gaming/wine/dlls/windows.system.profile.systemmanufacturers/main.c`
- **Purpose:** Implements WinRT activation factory and `ISmbiosInformationStatics::get_SerialNumber`.
- **Important symbols/configuration:**
  - `struct smbios_statics` holds `IActivationFactory` + `ISmbiosInformationStatics`.
  - `factory_QueryInterface` exposes `IUnknown`, `IInspectable`, `IAgileObject`, `IActivationFactory`, `ISmbiosInformationStatics`.
  - `DllGetActivationFactory` matches class name against `RuntimeClass_Windows_System_Profile_SystemManufacturers_SmbiosInformation`.
  - `get_bios_serialnumber()` queries WMI class `Win32_BIOS`, property `SerialNumber`.
- **Dependencies:**
  - WinRT/COM plumbing (`combase`, `activation.h`, `winstring.h`).
  - WMI COM interfaces (`IWbemLocator`, `IWbemServices`, `IWbemClassObject`, `IEnumWbemClassObject` via `wbemcli.h`).
  - OLE Automation types (`BSTR`, `VARIANT`).
- **Integration role:** Provides Windows Runtime static API surface for SMBIOS serial lookup, likely used by apps probing system identity/manufacturer data.
- **Risks:**
  - **High:** `get_bios_serialnumber()` assigns `*value = V_BSTR(&serial)` then calls `VariantClear(&serial)`; this can invalidate/freed BSTR before caller uses it (use-after-free/dangling pointer pattern).
  - Several `IInspectable`/factory methods return `E_NOTIMPL` (`GetIids`, `GetRuntimeClassName`, `GetTrustLevel`, `ActivateInstance`), which may break stricter consumers.
  - No explicit COM security/init handling here; assumes caller/runtime prepared COM apartment/security.
  - `DllGetClassObject` always `CLASS_E_CLASSNOTAVAILABLE`; usually fine for pure WinRT activation, but incompatible with classic COM class-object expectations.
- **Study notes:** This is a singleton statics factory model; reference count is process-global and not freed, consistent with many Wine statics implementations.

### `sources/gaming/wine/dlls/windows.system.profile.systemmanufacturers/private.h`
- **Purpose:** Internal header centralizing includes and helper macro for forwarding interface methods through a base `IInspectable`.
- **Important symbols/configuration:**
  - `DEFINE_IINSPECTABLE_` / `DEFINE_IINSPECTABLE` macros generate `QueryInterface/AddRef/Release/GetIids/GetRuntimeClassName/GetTrustLevel` wrappers.
  - `WIDL_using_Windows_System_Profile_SystemManufacturers` before including generated WinRT header.
- **Dependencies:** Core Win32 headers, `activation.h`, generated `windows.system.profile.systemmanufacturers.h`, and `wbemcli.h`.
- **Integration role:** Reduces boilerplate for secondary interfaces (here `ISmbiosInformationStatics`) delegating to primary activation-factory `IInspectable` behavior.
- **Risks:** Macro-heavy forwarding can hide ownership/lifetime errors; correctness depends on base interface implementation fidelity.
- **Study notes:** Pattern is common in Wine WinRT DLLs: one canonical COM object exposing multiple interfaces with shared refcount.

### `sources/gaming/wine/dlls/windows.system.profile.systemmanufacturers/windows.system.profile.systemmanufacturers.spec`
- **Purpose:** Defines exported entry points for Wine loader.
- **Important symbols/configuration:** Private stdcall exports: `DllGetActivationFactory`, `DllCanUnloadNow`, `DllGetClassObject`.
- **Dependencies:** Expects corresponding implementations in this module or linked common code.
- **Integration role:** Makes DLL discoverable/usable by WinRT activation and COM-style loader paths.
- **Risks:** `DllCanUnloadNow` is declared here but not visible in provided source snippet; if missing in actual build unit, export resolution/link issues may occur.
- **Study notes:** `-private` indicates internal/runtime-facing exports rather than public API commitment.

