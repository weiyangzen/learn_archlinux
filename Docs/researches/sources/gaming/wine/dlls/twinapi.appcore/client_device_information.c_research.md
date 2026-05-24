# Research: sources/gaming/wine/dlls/twinapi.appcore/client_device_information.c

Source group: `group-019517-fe8b8c3fcb8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/twinapi.appcore/Makefile.in`
- Purpose: Build recipe for `twinapi.appcore.dll` (Wine WinRT appcore surface).
- Important symbols/configuration: `MODULE = twinapi.appcore.dll`, `EXTRADEFS = -D_CONTRACT_GEN`, `IMPORTS = combase advapi32`, and source list wiring each runtimeclass implementation unit.
- Dependencies: `combase` for WinRT/COM plumbing, `advapi32` for registry access used by implementations.
- Integration role: Defines the compilation boundary and which implementation files become the DLL.
- Risks: Build-level mismatch risk if new runtime classes are added in IDL/main dispatch but not included in `SOURCES`.
- Study notes: Track this file first when validating why a class exists in IDL but not exported at runtime.

## `sources/gaming/wine/dlls/twinapi.appcore/advertising_manager.c`
- Purpose: Implements activation factory and static interface for `Windows.System.UserProfile.AdvertisingManager`.
- Important symbols/configuration: `struct factory`, `activation_factory_*`, `statics_get_AdvertisingId`, global `advertising_manager_factory`.
- Dependencies: WinRT interfaces from generated headers via `private.h`; Wine debug macros; `WindowsCreateString`.
- Integration role: Returned by `DllGetActivationFactory` for `RuntimeClass_Windows_System_UserProfile_AdvertisingManager`.
- Risks: Mostly stubbed (`E_NOTIMPL` for metadata methods), and `AdvertisingId` always empty string; apps expecting non-empty/ad policy behavior may misbehave.
- Study notes: Pattern is shared with other statics-only classes; useful reference for adding more interface IDs to a factory.

## `sources/gaming/wine/dlls/twinapi.appcore/analytics_info.c`
- Purpose: Implements `Windows.System.Profile.AnalyticsInfo` statics plus `IAnalyticsVersionInfo`.
- Important symbols/configuration: `analytics_version_info_get_DeviceFamily` returns `"Windows.Desktop"`; `analytics_version_info_get_DeviceFamilyVersion` synthesizes 64-bit version using PEB major/minor/build + registry `UBR`; `statics_get_VersionInfo` allocates version object.
- Dependencies: `winternl.h` (`NtCurrentTeb()->Peb`), `advapi32` (`RegGetValueW`), WinRT string APIs.
- Integration role: Provides one of the more functional runtimeclasses in this DLL (real version strings instead of pure stubs).
- Risks: Direct PEB/reg assumptions; missing `DeviceForm`; many `IInspectable` metadata methods unimplemented.
- Study notes: Good exemplar for partial-but-useful Wine WinRT implementation: return plausible values while leaving noncritical COM metadata stubbed.

## `sources/gaming/wine/dlls/twinapi.appcore/application_view.c`
- Purpose: Implements activation factory for `Windows.UI.ViewManagement.ApplicationView` with `IApplicationViewStatics` and `IApplicationViewStatics2`.
- Important symbols/configuration: `factory` exposing both statics interfaces; `statics2_GetForCurrentView` returns `0x80070490` (not found), other API methods mostly `E_NOTIMPL`.
- Dependencies: WinRT view-management interfaces, shared `DEFINE_IINSPECTABLE` delegation macro.
- Integration role: Enables class activation and interface querying for apps probing ApplicationView APIs.
- Risks: Behavior is largely nonfunctional; hardcoded HRESULT may affect app feature detection paths.
- Study notes: Demonstrates multi-interface factory pattern (single activation factory serving several statics interfaces).

## `sources/gaming/wine/dlls/twinapi.appcore/classes.idl`
- Purpose: Declares WinRT runtimeclasses registered by this module.
- Important symbols/configuration: runtimeclass declarations for `EasClientDeviceInformation`, `AnalyticsInfo`, `AdvertisingManager`, `ApplicationView`, `CoreApplication`, `DataTransferManager`; `#pragma makedep register`, `#pragma winrt ns_prefix`.
- Dependencies: Imports wide WinRT IDL surface (`windows.foundation`, profile/userprofile/viewmanagement/core/datatransfer, etc.).
- Integration role: Drives generated headers/constants like `RuntimeClass_*` strings used in `DllGetActivationFactory`.
- Risks: Drift risk if IDL runtimeclass list and `main.c` dispatch table diverge.
- Study notes: Treat as authoritative runtimeclass contract list for this DLL.

## `sources/gaming/wine/dlls/twinapi.appcore/client_device_information.c`
- Purpose: Implements `Windows.Security.ExchangeActiveSyncProvisioning.EasClientDeviceInformation` activatable class.
- Important symbols/configuration: COM object `client_device_information`; activation factory with real `ActivateInstance`; IEas getters mostly stubs returning empty HSTRING or `E_NOTIMPL`.
- Dependencies: WinRT activation/IInspectable interfaces, `WindowsCreateString`, heap allocation.
- Integration role: One of few files that actually constructs an instance object on activation.
- Risks: `get_Id` unimplemented; device identity/manufacturer/product fields empty, which can break policy/telemetry code expecting real device data.
- Study notes: Good place to extend concrete values because object lifecycle is already wired correctly.

## `sources/gaming/wine/dlls/twinapi.appcore/core_application.c`
- Purpose: Minimal activation factory for `Windows.ApplicationModel.Core.CoreApplication`.
- Important symbols/configuration: single `factory` + `activation_factory_*`; no additional interfaces; `ActivateInstance` returns `E_NOTIMPL`.
- Dependencies: Shared WinRT infrastructure from `private.h`.
- Integration role: Lets apps resolve class activation factory even though functionality is absent.
- Risks: Feature probing may pass (factory exists) but later calls fail; can cause deferred runtime failures.
- Study notes: Baseline skeleton for future CoreApplication statics/interface addition.

## `sources/gaming/wine/dlls/twinapi.appcore/data_transfer.c`
- Purpose: Implements `DataTransferManager` class factory exposing both WinRT statics and desktop interop interface.
- Important symbols/configuration: `struct data_transfer_manager_statics` embeds `IActivationFactory`, `IDataTransferManagerStatics`, `IDataTransferManagerInterop`; QI supports all three; `ShowShareUI`, `GetForCurrentView`, `GetForWindow`, `ShowShareUIForWindow` all stubbed.
- Dependencies: WinRT datatransfer interfaces plus interop contract; shared COM refcounting.
- Integration role: Critical bridge point for share UI APIs in UWP/Win32 interop scenarios, currently structural only.
- Risks: Global object starts with `ref = 0`; lifetime semantics rely on external AddRef patterns and could be fragile if assumptions change.
- Study notes: If implementing share support, this file is the central extension point for both UWP and HWND-bound entry paths.

## `sources/gaming/wine/dlls/twinapi.appcore/main.c`
- Purpose: DLL entry-point exports and activation-factory dispatcher.
- Important symbols/configuration: app state notification exports are stubs; `DllGetClassObject` always `CLASS_E_CLASSNOTAVAILABLE`; `DllGetActivationFactory` maps runtimeclass strings to per-file global factory pointers.
- Dependencies: `initguid.h`, generated runtimeclass constants, global factory externs from `private.h`.
- Integration role: Main router tying IDL class identities to concrete implementation units.
- Risks: String-based dispatch must stay synchronized with IDL/runtimeclass names; any typo or missing branch yields class-not-available.
- Study notes: Primary integration checkpoint when adding/removing runtimeclass implementations.

## `sources/gaming/wine/dlls/twinapi.appcore/private.h`
- Purpose: Internal umbrella header for this DLL’s WinRT/COM types, globals, and helper macros.
- Important symbols/configuration: includes WinRT headers with `WIDL_using_*` guards; extern declarations for all activation factories; `DEFINE_IINSPECTABLE` macro family that forwards interface methods to a base `IInspectable`.
- Dependencies: Core Windows headers, WinRT generated headers, Wine debug support.
- Integration role: Enforces a common implementation pattern across files (factory structs + delegated `IInspectable` methods).
- Risks: Macro indirection can obscure call paths when debugging QI/AddRef/GetIids behavior.
- Study notes: Understanding `DEFINE_IINSPECTABLE` is key to reading `statics_*` wrappers across this module.

## `sources/gaming/wine/dlls/twinapi.appcore/twinapi.appcore.spec`
- Purpose: Export definition file for `twinapi.appcore.dll`.
- Important symbols/configuration: Very large set of `@ stub` exports (BI/PSM families), private stdcall exports for `DllCanUnloadNow`, `DllGetActivationFactory`, `DllGetClassObject`, plus app-state notification APIs.
- Dependencies: Wine loader/spec system; must match implemented symbol signatures.
- Integration role: Declares ABI surface seen by consumers, even when many functions are placeholders.
- Risks: High stub density means broad compatibility surface with shallow behavior; callers may link successfully but fail functionally at runtime.
- Study notes: Use this as ABI checklist when prioritizing implementation gaps; compare against telemetry/crash reports for which stubs matter most.

