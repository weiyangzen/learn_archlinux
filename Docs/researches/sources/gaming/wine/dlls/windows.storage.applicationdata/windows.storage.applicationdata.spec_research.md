# Research: sources/gaming/wine/dlls/windows.storage.applicationdata/windows.storage.applicationdata.spec

Source group: `group-019694-89730f761852`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/windows.storage.applicationdata/Makefile.in`

- **Purpose**: Defines the Wine DLL build unit for `windows.storage.applicationdata.dll`.
- **Important symbols/configuration**:
  - `MODULE = windows.storage.applicationdata.dll`
  - `IMPORTS = combase` (COM/WinRT base dependency)
  - `SOURCES = applicationdata.c classes.idl main.c`
- **Dependencies**: Build-time dependency on Wine `combase`; generated WinRT artifacts from `classes.idl`.
- **Integration role**: Wires together activation entrypoints (`main.c`), WinRT class metadata (`classes.idl`), and interface implementations (`applicationdata.c`) into one DLL.
- **Risks**: Minimal build config; functional risk comes from source stubs, not Makefile.
- **Study notes**: This file confirms module boundaries and which translation units own behavior.

---

### FILE: `sources/gaming/wine/dlls/windows.storage.applicationdata/applicationdata.c`

- **Purpose**: Core WinRT implementation scaffold for `Windows.Storage.ApplicationData` and its static accessor.
- **Important symbols/configuration**:
  - `struct application_data_statics` with `IActivationFactory` + `IApplicationDataStatics`.
  - `factory_*` vtable methods for activation factory behavior.
  - `struct application_data` implementing `IApplicationData`.
  - `application_data_vtbl` and `application_data_statics_vtbl`.
  - `DEFINE_IINSPECTABLE(application_data_statics, ...)` macro bridges statics iface methods to base inspectable behavior.
  - `application_data_statics_get_Current()` is the main implemented path: allocates and returns a fresh `IApplicationData`.
  - Global export target: `IActivationFactory *application_data_factory`.
- **Dependencies**:
  - `private.h` for WinRT/COM types and helper macros.
  - Wine debug/logging (`WINE_DEFAULT_DEBUG_CHANNEL(data)`).
  - Win32 atomics (`InterlockedIncrement/Decrement`) and heap (`calloc/free`).
- **Integration role**:
  - Supplies runtime object creation used by `DllGetActivationFactory`.
  - Acts as a mostly-unimplemented API surface with correct COM/WinRT identity/refcount plumbing.
- **Risks**:
  - Most `IApplicationData` methods return `E_NOTIMPL` (settings/folders/events/quota/versioning async ops).
  - Factory `IInspectable` metadata methods (`GetIids`, `GetRuntimeClassName`, `GetTrustLevel`) are stubbed.
  - Potential caller breakage for apps expecting real UWP storage semantics.
- **Study notes**:
  - `QueryInterface` coverage includes `IUnknown`, `IInspectable`, `IAgileObject`, and primary interfaces.
  - Lifetime model: statics object is process-static; `IApplicationData` instances are per-call heap allocations.

---

### FILE: `sources/gaming/wine/dlls/windows.storage.applicationdata/classes.idl`

- **Purpose**: Declares WinRT runtime class metadata for this DLL.
- **Important symbols/configuration**:
  - `#pragma makedep register`
  - `#pragma winrt ns_prefix`
  - Imports `windows.storage.idl`.
  - Declares `namespace Windows.Storage { runtimeclass ApplicationData; }`
- **Dependencies**: IDL definitions from `windows.storage.idl`; Wine/WIDL codegen pipeline.
- **Integration role**: Provides the runtime class contract name and registration metadata used for activation matching.
- **Risks**: If runtime class declarations diverge from implementation exports, activation/class resolution can fail.
- **Study notes**: Only declares class presence; behavior is implemented in C sources.

---

### FILE: `sources/gaming/wine/dlls/windows.storage.applicationdata/main.c`

- **Purpose**: DLL entrypoints for COM class object retrieval and WinRT activation factory retrieval.
- **Important symbols/configuration**:
  - `DllGetClassObject(...)` always returns `CLASS_E_CLASSNOTAVAILABLE` (stub).
  - `DllGetActivationFactory(HSTRING classid, IActivationFactory **factory)`:
    - Reads class string via `WindowsGetStringRawBuffer`.
    - Compares against `RuntimeClass_Windows_Storage_ApplicationData`.
    - Returns `application_data_factory` when matched.
- **Dependencies**:
  - `private.h` and `initguid.h`.
  - `application_data_factory` global from `applicationdata.c`.
  - WinRT string APIs and generated runtime class constant.
- **Integration role**: Main activation gateway connecting external WinRT class requests to the in-module factory.
- **Risks**:
  - No validation for `factory == NULL` before dereference (`*factory = NULL`).
  - `DllGetClassObject` unavailable, so classic COM class activation path is unsupported.
- **Study notes**: This file is the module’s externally visible functional choke point.

---

### FILE: `sources/gaming/wine/dlls/windows.storage.applicationdata/private.h`

- **Purpose**: Internal shared header for WinRT ApplicationData module.
- **Important symbols/configuration**:
  - Includes Win32 + WinRT headers (`activation.h`, `windows.foundation.h`, `windows.storage.h`).
  - `WIDL_using_*` defines control namespace usage for generated headers.
  - Declares `extern IActivationFactory *application_data_factory`.
  - Defines `DEFINE_IINSPECTABLE_` / `DEFINE_IINSPECTABLE` helper macros to forward secondary interface methods to base `IInspectable`.
- **Dependencies**: Wine COM/WinRT type system, generated Windows Runtime headers.
- **Integration role**: Centralizes type imports and reduces boilerplate for interface forwarders used in `applicationdata.c`.
- **Risks**:
  - Macro-heavy forwarding can obscure control flow while debugging.
  - Correctness depends on consistent struct layout/member naming expected by macros.
- **Study notes**: Key to understanding how `IApplicationDataStatics` methods delegate to `IActivationFactory`’s inspectable implementation.

---

### FILE: `sources/gaming/wine/dlls/windows.storage.applicationdata/windows.storage.applicationdata.spec`

- **Purpose**: Wine export specification for DLL entrypoints.
- **Important symbols/configuration**:
  - Stub export: `CleanupTemporaryState`
  - Private stdcall exports:
    - `DllCanUnloadNow()`
    - `DllGetActivationFactory(ptr ptr)`
    - `DllGetClassObject(ptr ptr ptr)`
- **Dependencies**: Wine loader/export mechanism; corresponding C implementations (some may come from shared defaults if not implemented locally).
- **Integration role**: Declares ABI-visible exports and calling conventions used by Wine runtime.
- **Risks**:
  - `CleanupTemporaryState` is explicitly stubbed; behavior absent.
  - Exported functions may exist but return non-functional status due to stubbed internals.
- **Study notes**: Confirms intended API surface even where implementation is partial.

