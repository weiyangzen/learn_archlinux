# Research: sources/gaming/wine/dlls/windows.ui/accessibilitysettings.c

Source group: `group-019701-1c5ff3052628`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/windows.ui/Makefile.in`
- **Purpose:** Build recipe for `windows.ui.dll` WinRT shim in Wine.
- **Important symbols/config:** `MODULE = windows.ui.dll`; `IMPORTS = combase advapi32 user32`; source list defines compilation unit boundaries.
- **Dependencies:** COM/WinRT base (`combase`), registry/system APIs (`advapi32`), UI/system parameter APIs (`user32`).
- **Integration role:** Declares all runtime-class implementations and shared helpers (`weakref.c`) that will be wired through `DllGetActivationFactory`.
- **Risks / study notes:** Import list is minimal; adding behavior that needs `ole32`, `gdi32`, etc. requires manifest updates.

## `sources/gaming/wine/dlls/windows.ui/accessibilitysettings.c`
- **Purpose:** Implements WinRT `Windows.UI.ViewManagement.AccessibilitySettings` plus its activation factory.
- **Important symbols/config:** `struct accessibilitysettings`; `accessibilitysettings_vtbl`; `accessibilitysettings_factory`; only real property is `get_HighContrast` via `SystemParametersInfoW(SPI_GETHIGHCONTRAST)`.
- **Dependencies:** `private.h` WinRT interface headers; `user32` SPI call; Wine debug macros.
- **Integration role:** Factory exported through `main.c` class-name dispatch.
- **Risks / study notes:** Most `IInspectable` and event APIs return `E_NOTIMPL`; `HighContrastScheme` not implemented; event model absent, so apps relying on change notifications may misbehave.

## `sources/gaming/wine/dlls/windows.ui/classes.idl`
- **Purpose:** WinRT runtime class declarations used to generate interface/type metadata.
- **Important symbols/config:** `#pragma winrt ns_prefix`; runtime classes: `CoreWindow`, `AccessibilitySettings`, `UISettings`, `UIViewSettings`, `InputPane`.
- **Dependencies:** Imports many WinRT IDLs (`windows.foundation`, `windows.ui.core`, `windows.ui.viewmanagement`, etc.).
- **Integration role:** Contract surface that C implementations are expected to satisfy.
- **Risks / study notes:** IDL coverage is broader than current implementation depth; metadata may advertise APIs that are stubs at runtime.

## `sources/gaming/wine/dlls/windows.ui/corewindow.c`
- **Purpose:** Provides activation/static interfaces for `Windows.UI.Core.CoreWindow`.
- **Important symbols/config:** `struct corewindow_statics` implements both `IActivationFactory` and `ICoreWindowStatic`; `corewindow_factory`.
- **Dependencies:** `private.h`, `DEFINE_IINSPECTABLE` macro forwarding for secondary interfaces.
- **Integration role:** Lets callers activate/query `ICoreWindowStatic` through one factory object.
- **Risks / study notes:** `ActivateInstance` is `E_NOTIMPL`; `GetForCurrentThread` returns `S_OK` with `*windows = NULL` (success-with-null can break callers expecting failure code).

## `sources/gaming/wine/dlls/windows.ui/inputpane.c`
- **Purpose:** Implements `InputPane` object (`IInputPane`, `IInputPane2`) plus static/interop access paths.
- **Important symbols/config:** `struct inputpane`, `struct inputpane_statics`; `inputpane_factory`; `IInputPaneInterop::GetForWindow`, `IInputPaneStatics::GetForCurrentView`, `IInputPaneStatics2::GetForUIContext`.
- **Dependencies:** `inputpaneinterop.h`, WinRT/UI context types, shared `DEFINE_IINSPECTABLE` helpers.
- **Integration role:** Entry point for soft-keyboard pane APIs used by UWP/WinUI codepaths.
- **Risks / study notes:** Most behavior is stubbed; `GetForWindow`/`GetForCurrentView` ignore requested `riid` and always activate default object; event hooks and occlusion geometry are unimplemented.

## `sources/gaming/wine/dlls/windows.ui/main.c`
- **Purpose:** DLL entry COM/WinRT export layer.
- **Important symbols/config:** `DllGetActivationFactory` maps runtime class name strings to per-class factory globals; `DllGetClassObject` always `CLASS_E_CLASSNOTAVAILABLE`.
- **Dependencies:** WinRT string API (`WindowsGetStringRawBuffer`), factory globals from `private.h`.
- **Integration role:** Central dispatcher connecting class IDs to implementation units.
- **Risks / study notes:** No null-argument guards; linear string comparisons; no classic COM class-object support (by design for WinRT-focused module).

## `sources/gaming/wine/dlls/windows.ui/private.h`
- **Purpose:** Internal shared header for this DLL.
- **Important symbols/config:** Extern factory declarations; `DEFINE_IINSPECTABLE` macro family to forward interface methods to a base `IInspectable`.
- **Dependencies:** Win32 base headers, activation API, generated WinRT headers.
- **Integration role:** Reduces boilerplate for multi-interface objects (`IInputPane2`, interop/statics wrappers, etc.).
- **Risks / study notes:** Macro forwarding assumes lifetime/refcount correctness of base interface; misuse can hide ownership bugs.

## `sources/gaming/wine/dlls/windows.ui/uisettings.c`
- **Purpose:** Main implementation of `UISettings` family (`IUISettings` through `IUISettings5`) and activation factory.
- **Important symbols/config:** `struct uisettings` with embedded `weak_reference_source`; implemented behaviors include `get_AnimationsEnabled`, `UIElementColor`, `IUISettings3::GetColorValue` (theme/accent via registry); dummy event token `0xdeadbeef`.
- **Dependencies:** `weakref.h`; `SystemParametersInfoW`, `GetSysColor`; registry APIs (`RegOpenKeyExW`, `RegQueryValueExW`, `RegCreateKeyW`, etc.).
- **Integration role:** Most substantial functional class in this DLL; supplies system-theme/color data to WinRT consumers.
- **Risks / study notes:** Large API surface still stubbed; several event add/remove return success without real subscription; writes default accent palette into HKCU if missing (behavioral side effect worth validating).

## `sources/gaming/wine/dlls/windows.ui/uiviewsettings.c`
- **Purpose:** Implements `UIViewSettings` object and static/interop retrieval interfaces.
- **Important symbols/config:** `struct uiviewsettings`; `struct uiviewsettings_statics`; `uiviewsettings_factory`; interop `GetForWindow`.
- **Dependencies:** `uiviewsettingsinterop.h`, `private.h`, shared inspectable-forward macros.
- **Integration role:** Supports codepaths querying interaction mode/view settings through WinRT or HWND interop.
- **Risks / study notes:** `get_UserInteractionMode` unimplemented; interop/statics methods instantiate object but ignore requested `riid`/context semantics.

## `sources/gaming/wine/dlls/windows.ui/weakref.c`
- **Purpose:** Reusable WinRT weak-reference infrastructure for objects needing `IWeakReferenceSource`.
- **Important symbols/config:** `struct weak_reference` control block (`ref_strong`, `ref_weak`); `weak_reference_source_init`; `weak_reference_strong_add_ref/release`; `IWeakReference::Resolve`.
- **Dependencies:** `weakref.h`, Win32 atomics (`Interlocked*`, `ReadNoFence`), COM interfaces.
- **Integration role:** Used by `UISettings` to provide weak-reference semantics and unified strong lifetime management.
- **Risks / study notes:** Concurrency-sensitive code; correctness depends on all object refcount paths using strong helpers consistently. Any direct frees/bypassed ref APIs in consumers could break weak-reference safety.

## `sources/gaming/wine/dlls/windows.ui/weakref.h`
- **Purpose:** Public internal header for weak-reference helper API.
- **Important symbols/config:** `struct weak_reference_source` containing `IWeakReferenceSource` iface + `IWeakReference*`; init/strong add/release function declarations.
- **Dependencies:** `weakreference.h`.
- **Integration role:** Contract consumed by implementation files (currently `uisettings.c`).
- **Risks / study notes:** Minimal API; no explicit teardown helper beyond strong-release path, so consumer lifecycle discipline is required.

## `sources/gaming/wine/dlls/windows.ui/windows.ui.spec`
- **Purpose:** Wine export specification for `windows.ui.dll`.
- **Important symbols/config:** Private exports: `DllCanUnloadNow`, `DllGetActivationFactory`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`; public stubs: `CreateControlInput`, `CreateControlInputEx`.
- **Dependencies:** Wine loader/spec system.
- **Integration role:** Defines DLL ABI surface and which entrypoints are currently placeholders.
- **Risks / study notes:** Stub exports indicate incomplete API surface; callers may resolve symbols but get no behavior.

