# Research: sources/gaming/wine/dlls/windows.networking.hostname/windows.networking.hostname.spec

Source group: `group-019685-acbf8d90f31f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/windows.networking.hostname/Makefile.in`
- **Purpose:** Build recipe for the `windows.networking.hostname.dll` Wine module.
- **Important symbols/config:** `MODULE`, `IMPORTS = combase`, `SOURCES` list (`classes.idl`, `hostname.c`, `main.c`).
- **Dependencies:** COM base runtime via `combase`; generated WinRT headers from IDL.
- **Integration role:** Declares compilation unit membership and import linkage for Wine’s build system.
- **Risks:** If IDL-generated interfaces drift from C implementation, compile/runtime ABI mismatches can appear.
- **Study notes:** Track this file when adding new WinRT classes or factory implementations.

### FILE: `sources/gaming/wine/dlls/windows.networking.hostname/classes.idl`
- **Purpose:** Declares WinRT runtime class metadata for `Windows.Networking.HostName`.
- **Important symbols/config:** `#pragma winrt ns_prefix`, namespace `Windows.Networking`, `runtimeclass HostName;`.
- **Dependencies:** Imports core WinRT IDLs (`inspectable`, `windows.foundation`, `windows.networking`, contracts).
- **Integration role:** Feeds WIDL-generated declarations/constants used by C code (`RuntimeClass_Windows_Networking_HostName`, interface types/IIDs).
- **Risks:** Minimal runtime behavior here; correctness risk is metadata mismatch with implemented interfaces.
- **Study notes:** Confirm class/interface surface against actual Windows behavior when filling currently stubbed methods.

### FILE: `sources/gaming/wine/dlls/windows.networking.hostname/hostname.c`
- **Purpose:** Core implementation of WinRT activation factory and `IHostName` object.
- **Important symbols/config:**
- `struct hostname_statics`: singleton factory object exposing `IActivationFactory` + `IHostNameFactory`.
- `struct hostname`: per-instance object storing `HSTRING raw_name`.
- `hostname_factory_CreateHostName`: only substantive constructor path (duplicates input string).
- `hostname_get_RawName`: only non-stub `IHostName` property getter.
- `DEFINE_IINSPECTABLE(hostname_factory, ...)`: macro-generated forwarding methods for factory interface.
- **Dependencies:** `private.h` WinRT/COM types, `WindowsDuplicateString`, `WindowsDeleteString`, `IInspectable` ABI, Wine debug channel.
- **Integration role:** Supplies `hostname_factory` consumed by `DllGetActivationFactory`; enables basic creation of `Windows.Networking.HostName`.
- **Risks:**
- Large stub surface (`E_NOTIMPL`) across `IInspectable` metadata methods and most `IHostName` APIs (`DisplayName`, `CanonicalName`, `Type`, `IsEqual`, `IPInformation`).
- Behavior compatibility gaps likely for apps expecting non-raw-name functionality.
- Static factory refcount never frees singleton (likely intentional), but lifecycle semantics should match Wine conventions.
- **Study notes:** Next implementation priorities are `get_DisplayName`, `get_CanonicalName`, `get_Type`, `IsEqual`, plus valid `GetRuntimeClassName`/`GetIids`.

### FILE: `sources/gaming/wine/dlls/windows.networking.hostname/main.c`
- **Purpose:** DLL entrypoint-level COM/WinRT exports for class/factory retrieval.
- **Important symbols/config:**
- `DllGetClassObject`: hard-stubbed, returns `CLASS_E_CLASSNOTAVAILABLE`.
- `DllGetActivationFactory`: resolves only `RuntimeClass_Windows_Networking_HostName` and returns `hostname_factory`.
- **Dependencies:** `private.h`, `initguid.h`, WinRT string APIs (`WindowsGetStringRawBuffer`), class name constant from generated headers.
- **Integration role:** Main activation bridge used by WinRT clients to obtain the `HostName` factory.
- **Risks:**
- No explicit null checks for `factory` (and weak validation of `classid`) before dereference/comparison.
- `DllGetClassObject` unimplemented can break COM-style activation paths if ever exercised.
- **Study notes:** Add defensive argument validation and verify expected HRESULTs for invalid/empty class IDs.

### FILE: `sources/gaming/wine/dlls/windows.networking.hostname/private.h`
- **Purpose:** Internal shared header for this DLL’s WinRT/COM implementation.
- **Important symbols/config:**
- `COBJMACROS` enabled for COM method macros.
- `extern IActivationFactory *hostname_factory;`.
- `DEFINE_IINSPECTABLE_`/`DEFINE_IINSPECTABLE` macros generate interface forwarders to a base `IInspectable`.
- **Dependencies:** Win32 base headers, `activation.h`, generated WinRT headers (`windows.foundation.h`, `windows.networking.connectivity.h`).
- **Integration role:** Reduces boilerplate and centralizes interface plumbing across implementation files.
- **Risks:** Macro indirection can hide control flow and typing mistakes; requires strict naming/layout conventions.
- **Study notes:** When adding new factory-side interfaces, reusing these macros preserves consistent COM forwarding behavior.

### FILE: `sources/gaming/wine/dlls/windows.networking.hostname/windows.networking.hostname.spec`
- **Purpose:** Export table contract for Wine DLL loader and external callers.
- **Important symbols/config:**
- Public stubs: `CreateHostNameFromString`, `GetAllHostNames`, etc.
- Private stdcall exports: `DllGetActivationFactory`, `DllGetClassObject`, registration/unload entrypoints.
- **Dependencies:** Wine spec mechanism and corresponding C symbol implementations.
- **Integration role:** Defines externally visible ABI even when implementations are placeholders.
- **Risks:** Exported-but-stubbed APIs may satisfy link/load while failing functionally at runtime.
- **Study notes:** Keep spec and implementation synchronized when filling stubs to avoid accidental ABI drift.

