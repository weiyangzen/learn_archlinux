# Research: sources/gaming/wine/dlls/windows.networking.connectivity/windows.networking.connectivity.spec

Source group: `group-019683-e7e6d41fb0a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/windows.networking.connectivity/Makefile.in`
- **Purpose:** Build definition for `windows.networking.connectivity.dll` (Wine WinRT networking connectivity component).
- **Important symbols/configuration:** `MODULE = windows.networking.connectivity.dll`; `IMPORTS = combase`; `EXTRAIDLFLAGS = -DDO_NO_IMPORTS`; sources are `classes.idl`, `main.c`, `network_information.c`.
- **Dependencies:** COM base runtime via `combase`; IDL-generated WinRT headers/types.
- **Integration role:** Connects IDL runtime-class metadata and C implementations into one DLL.
- **Risks:** `DO_NO_IMPORTS` can hide IDL import expectations; correctness depends on externally available generated interface definitions.
- **Study notes:** Small, focused module; build graph implies nearly all behavior lives in `main.c` + `network_information.c`.

### FILE: `sources/gaming/wine/dlls/windows.networking.connectivity/classes.idl`
- **Purpose:** Declares WinRT runtime class exposure for this DLL.
- **Important symbols/configuration:** `#pragma makedep register`, `#pragma winrt ns_prefix`; imports `windows.networking.connectivity.idl`; declares `Windows.Networking.Connectivity.NetworkInformation`.
- **Dependencies:** Upstream WinRT IDL contract (`windows.networking.connectivity.idl`).
- **Integration role:** Drives activation/class registration metadata so `DllGetActivationFactory` can resolve runtime class names.
- **Risks:** Only one runtime class declared; other Windows classes in this namespace are not surfaced here.
- **Study notes:** This is the contract edge between WinRT class name and factory implementation.

### FILE: `sources/gaming/wine/dlls/windows.networking.connectivity/main.c`
- **Purpose:** DLL activation entrypoints for COM/WinRT class activation.
- **Important symbols/configuration:** `DllGetClassObject` (stub, returns `CLASS_E_CLASSNOTAVAILABLE`); `DllGetActivationFactory` compares class name to `RuntimeClass_Windows_Networking_Connectivity_NetworkInformation` and returns `network_information_factory`.
- **Dependencies:** `private.h`, `initguid.h`, WinRT string API (`WindowsGetStringRawBuffer`), global `network_information_factory`.
- **Integration role:** Primary runtime dispatch from class string to factory object.
- **Risks:** No explicit null checks for input/output pointers; `DllGetClassObject` is unimplemented so classic COM class-object path is unavailable.
- **Study notes:** Real functionality is WinRT activation path only.

### FILE: `sources/gaming/wine/dlls/windows.networking.connectivity/network_information.c`
- **Purpose:** Implements `NetworkInformation` statics/factory and partial `ConnectionProfile`/`ConnectionProfile2`.
- **Important symbols/configuration:**  
  - `struct network_information_statics` exposes `IActivationFactory` + `INetworkInformationStatics`.  
  - `network_information_factory` global points to singleton statics instance.  
  - `struct connection_profile` wraps `IConnectionProfile`, `IConnectionProfile2`, and `INetworkListManager`.  
  - Implemented core method: `connection_profile_GetNetworkConnectivityLevel()` mapping `NLM_CONNECTIVITY_*` to WinRT `NetworkConnectivityLevel`.  
  - `network_information_statics_GetInternetConnectionProfile()` creates `INetworkListManager` and returns a profile when connectivity is not `None`.  
  - Event methods return success with `dummy_cookie` (`0xdeadbeef`) but no real subscription backend.
- **Dependencies:** WinRT interfaces (`windows.networking.connectivity.h`), COM (`CoCreateInstance`), Network List Manager (`netlistmgr.h`, `CLSID_NetworkListManager`, `INetworkListManager`), Wine debug/logging.
- **Integration role:** Core bridge from Windows network state (NLM COM) to WinRT connectivity API surface.
- **Risks:** Many methods are stubs (`E_NOTIMPL`), so API coverage is low; several methods write outputs without pointer validation; event registration is fake (no callback dispatch), which can mislead callers expecting notifications.
- **Study notes:** Most substantial logic is connectivity-level translation and object lifetime management around `INetworkListManager`.

### FILE: `sources/gaming/wine/dlls/windows.networking.connectivity/private.h`
- **Purpose:** Internal header for shared includes, declarations, and helper macros.
- **Important symbols/configuration:** Defines `COBJMACROS`; includes WinRT/COM headers; declares `extern IActivationFactory *network_information_factory`; macro pair `DEFINE_IINSPECTABLE_`/`DEFINE_IINSPECTABLE` auto-generates forwarding methods for interfaces implemented via an `IInspectable` base.
- **Dependencies:** Wine headers (`wine/debug.h`), Win32 base headers, generated WinRT headers (`windows.foundation.h`, `windows.networking.connectivity.h`, `windows.networking.h`).
- **Integration role:** Reduces boilerplate for interface forwarding and centralizes module-private declarations.
- **Risks:** Macro-heavy patterns can obscure control flow and make refactoring/debugging harder if interface layout changes.
- **Study notes:** Key to understanding `DEFINE_IINSPECTABLE(...)` usage in `network_information.c`.

### FILE: `sources/gaming/wine/dlls/windows.networking.connectivity/windows.networking.connectivity.spec`
- **Purpose:** Export table for DLL entrypoints and legacy/auxiliary stubs.
- **Important symbols/configuration:** Private exports: `DllCanUnloadNow`, `DllGetActivationFactory`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`; public stubs like `SetHostNameMediaStreamingMode`, Teredo-related functions.
- **Dependencies:** Wine spec/export mechanism.
- **Integration role:** Defines ABI surface exposed by this DLL to loader/callers.
- **Risks:** Multiple exported stubs imply callers may link but get no behavior.
- **Study notes:** Confirms module is intentionally partial; WinRT activation is the meaningful implemented entrypoint.

