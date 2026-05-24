# Research: sources/gaming/wine/dlls/windows.applicationmodel/windows.applicationmodel.spec

Source group: `group-019651-33f7f1bf3ccd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/windows.applicationmodel/Makefile.in`
- **Purpose:** Build recipe for `windows.applicationmodel.dll` in Wine’s WinRT layer.
- **Important symbols/configuration:** `MODULE = windows.applicationmodel.dll`; `IMPORTS = combase kernelbase`; `SOURCES` includes `classes.idl`, `designmode.c`, `main.c`, `package.c`.
- **Dependencies:** COM/WinRT base behavior comes from `combase`; core Win32 helpers from `kernelbase`.
- **Integration role:** Defines compilation/link inputs so IDL-generated types and C implementations become one DLL.
- **Risks:** Missing source entry here would silently exclude functionality from the module.
- **Study notes:** This file is the module boundary; use it first to map implementation files.

## `sources/gaming/wine/dlls/windows.applicationmodel/classes.idl`
- **Purpose:** Declares WinRT runtime classes exposed by this DLL.
- **Important symbols/configuration:** `runtimeclass Package;` and `runtimeclass DesignMode;`; `#pragma winrt ns_prefix`; `#pragma makedep register`.
- **Dependencies:** Imports `windows.foundation.idl`, `windows.storage.idl`, `windows.system.idl`, `windows.applicationmodel.idl`.
- **Integration role:** Drives generated headers/metadata so class names and interfaces align with WinRT activation.
- **Risks:** IDL/runtime name mismatch would break `DllGetActivationFactory` class lookup.
- **Study notes:** RuntimeClass string constants referenced in C are expected to come from generated WinRT headers based on this IDL.

## `sources/gaming/wine/dlls/windows.applicationmodel/designmode.c`
- **Purpose:** Implements activation factory and static interfaces for `Windows.ApplicationModel.DesignMode`.
- **Important symbols/configuration:** `struct design_mode_statics`; `activation_factory_*`; `design_mode_statics_DesignModeEnabled`; `design_mode_statics2_DesignMode2Enabled`; global `design_mode_factory`.
- **Dependencies:** `private.h` WinRT interface defs/macros; Wine debug logging.
- **Integration role:** Factory returned by `DllGetActivationFactory` for `RuntimeClass_Windows_ApplicationModel_DesignMode`.
- **Risks:** Nearly all methods return `E_NOTIMPL`; callers expecting real design-mode state will fail. `Release` decrements static refcount with no floor protection.
- **Study notes:** `DEFINE_IINSPECTABLE` is used to forward secondary interface IInspectable methods to the base activation factory implementation.

## `sources/gaming/wine/dlls/windows.applicationmodel/main.c`
- **Purpose:** DLL entry points for COM class object and WinRT activation factory resolution.
- **Important symbols/configuration:** `DllGetClassObject` (stub, returns `CLASS_E_CLASSNOTAVAILABLE`); `DllGetActivationFactory` string-dispatch to `package_factory` and `design_mode_factory`.
- **Dependencies:** `WindowsGetStringRawBuffer`, runtime class constants, factory globals from `private.h`.
- **Integration role:** Central activation router for this module; connects WinRT class IDs to concrete factory objects.
- **Risks:** No null-check for `factory` output arg before `*factory = NULL`; assumes valid caller. Unsupported class names fail with `CLASS_E_CLASSNOTAVAILABLE`.
- **Study notes:** This is the key integration seam with WinRT activation machinery in Wine.

## `sources/gaming/wine/dlls/windows.applicationmodel/package.c`
- **Purpose:** Implements `Windows.ApplicationModel.Package` static/current package behavior and partial `Windows.Storage` objects used by `InstalledLocation`.
- **Important symbols/configuration:**  
  `package_factory`; `package_statics_get_Current`; `package_get_InstalledLocation`; `storage_item_get_Path`; COM vtables for `IActivationFactory`, `IPackageStatics`, `IPackage`, `IStorageFolder`, `IStorageItem`.
- **Dependencies:** `private.h`; `pathcch.h`; Win32 APIs (`GetModuleFileNameW`, `PathCchRemoveFileSpec`, `WindowsCreateString`); WinRT interface contracts from generated headers.
- **Integration role:** Supplies `Package.Current` and minimal `InstalledLocation` object graph to satisfy common app queries.
- **Risks:** Most API surface is stubbed (`E_NOTIMPL`), so behavior is very partial. `storage_item_get_Path` derives path from process executable directory, which may differ from true MSIX package semantics. Limited null-arg validation in many methods.
- **Study notes:** Implemented “happy path” is narrow but useful: `Package.Current -> InstalledLocation -> Path` works; many other package/storage operations are placeholders.

## `sources/gaming/wine/dlls/windows.applicationmodel/private.h`
- **Purpose:** Internal shared header for this DLL’s WinRT/COM implementation.
- **Important symbols/configuration:** Includes WinRT headers with `WIDL_using_*` defines; declares `extern IActivationFactory *package_factory`, `*design_mode_factory`; defines `DEFINE_IINSPECTABLE_` and `DEFINE_IINSPECTABLE` helper macros.
- **Dependencies:** `activation.h`, `windows.foundation.h`, `windows.applicationmodel.h`, base Win32 headers.
- **Integration role:** Standardizes QueryInterface/AddRef/Release/IInspectable forwarding patterns across multiple interfaces.
- **Risks:** Macro-heavy forwarding can hide ownership/lifetime assumptions; misuse of `base_iface` argument can create invalid casts.
- **Study notes:** Understanding these macros is essential to reading `DEFINE_IINSPECTABLE(...)` expansions in `designmode.c` and `package.c`.

## `sources/gaming/wine/dlls/windows.applicationmodel/windows.applicationmodel.spec`
- **Purpose:** Export definition file for Wine’s PE-style DLL exports.
- **Important symbols/configuration:** Private stdcall exports: `DllCanUnloadNow`, `DllGetActivationFactory`, `DllGetClassObject`.
- **Dependencies:** Must match implemented entry points and Wine loader expectations.
- **Integration role:** Declares callable DLL surface used by COM/WinRT infrastructure.
- **Risks:** Export/signature mismatch causes runtime loader/activation failures.
- **Study notes:** `DllCanUnloadNow` is exported here but not shown in provided C files, implying it may be elsewhere or currently unresolved in this partial view.

