# Research: sources/gaming/wine/dlls/geolocation/geolocation.spec

Source group: `group-018862-19713b092e94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/geolocation/Makefile.in`
- **Purpose:** Defines the Wine DLL build unit for `geolocation.dll`.
- **Important symbols/config:** `MODULE = geolocation.dll`; `IMPORTS = combase uuid`; `SOURCES = classes.idl main.c weakref.c`.
- **Dependencies:** COM/WinRT base support via `combase`; GUID/link support via `uuid`; generated headers from IDL.
- **Integration role:** Build glue that includes runtime class metadata (`classes.idl`), main WinRT activation/object logic (`main.c`), and reusable weak-reference machinery (`weakref.c`).
- **Risks:** Build succeeds even when runtime methods are stubs; functional completeness is not implied by compilation.
- **Study notes:** This file is the quickest map of module boundaries and external link dependencies.

### `sources/gaming/wine/dlls/geolocation/classes.idl`
- **Purpose:** Declares WinRT runtime class registration surface for `Windows.Devices.Geolocation.Geolocator`.
- **Important symbols/config:** `#pragma makedep register`, `#pragma winrt ns_prefix`, `runtimeclass Geolocator;`.
- **Dependencies:** Imports `windows.devices.geolocation.idl` for interface/type definitions.
- **Integration role:** Feeds WIDL-generated metadata/constants (including runtime class name symbols used by activation lookup).
- **Risks:** If runtimeclass naming diverges from activation string checks in C, `DllGetActivationFactory` will fail to resolve.
- **Study notes:** Confirm generated `RuntimeClass_Windows_Devices_Geolocation_Geolocator` matches `main.c` string comparison.

### `sources/gaming/wine/dlls/geolocation/geolocation.spec`
- **Purpose:** Declares exported DLL entry points for Wine loader/dispatch.
- **Important symbols/config:** Private exports `DllCanUnloadNow`, `DllGetActivationFactory`, `DllGetClassObject`.
- **Dependencies:** Must match implemented signatures and calling conventions in C.
- **Integration role:** Exposes COM/WinRT activation hooks to consumers.
- **Risks:** `DllCanUnloadNow` is declared here but not shown in provided C file; mismatch would break export resolution if absent elsewhere.
- **Study notes:** Cross-check final link map/other source files for `DllCanUnloadNow` implementation.

### `sources/gaming/wine/dlls/geolocation/main.c`
- **Purpose:** Implements WinRT `Geolocator` activation factory and object skeleton.
- **Important symbols/config:**  
  `struct geolocator_statics`, `struct geolocator`;  
  `geolocator_vtbl` and `factory_vtbl`;  
  `DllGetActivationFactory`, `DllGetClassObject`;  
  weak-ref integration via `weak_reference_source`.
- **Dependencies:** `private.h` (WinRT/COM headers), `weakref.h` (lifetime model), Wine debug macros, generated runtime-class constant.
- **Integration role:** Central runtime behavior: class activation, interface negotiation (`IUnknown`, `IInspectable`, `IAgileObject`, `IGeolocator`, `IWeakReferenceSource`), object allocation, and lifetime accounting.
- **Risks:** Most `IGeolocator` and `IInspectable` methods return `E_NOTIMPL`; event add/remove behavior is inconsistent (`add_PositionChanged` returns `S_OK` while effectively stubbed). Functional callers may misbehave or assume unsupported capabilities.
- **Study notes:**  
  Activation path is implemented and likely enough for apps probing class availability.  
  Real geolocation behavior (position retrieval/status/events) is not implemented yet.  
  `DllGetClassObject` intentionally returns `CLASS_E_CLASSNOTAVAILABLE` (WinRT-first path).

### `sources/gaming/wine/dlls/geolocation/private.h`
- **Purpose:** Internal include aggregator for this DLL’s WinRT/COM compilation context.
- **Important symbols/config:** `COBJMACROS`; WIDL use-flags `WIDL_using_Windows_Foundation`, `WIDL_using_Windows_Foundation_Collections`, `WIDL_using_Windows_Devices_Geolocation`.
- **Dependencies:** Windows base/string headers, `activation.h`, generated WinRT headers.
- **Integration role:** Ensures source files compile against the correct projected WinRT interfaces and macro style.
- **Risks:** Header-order or WIDL macro misconfiguration can silently change available interface declarations/macros.
- **Study notes:** This file defines the module’s compile-time API surface and should be checked first when interface symbols appear missing.

### `sources/gaming/wine/dlls/geolocation/weakref.c`
- **Purpose:** Implements reusable WinRT weak-reference control block and source interface helpers.
- **Important symbols/config:**  
  `struct weak_reference` with `ref_strong`/`ref_weak`;  
  `weak_reference_Resolve`;  
  `weak_reference_source_init`, `weak_reference_strong_add_ref`, `weak_reference_strong_release`.
- **Dependencies:** `weakref.h`, COM atomics/interlocked ops, `IWeakReference`/`IWeakReferenceSource`.
- **Integration role:** Provides lifetime semantics used by `geolocator` object so it can expose `IWeakReferenceSource` correctly without duplicating logic.
- **Risks:** Concurrency-sensitive refcount logic; correctness depends on atomic operations and object ref discipline. Any misuse can cause leaks/UAF. `Resolve` increments strong count then QIs/releases through `object`, so caller expectations about object liveness are critical.
- **Study notes:** The design embeds control block in weak object to avoid extra allocation; strong count zero triggers weak release cleanup path.

### `sources/gaming/wine/dlls/geolocation/weakref.h`
- **Purpose:** Public internal interface for weak-reference support used by module objects.
- **Important symbols/config:** `struct weak_reference_source` with `IWeakReferenceSource_iface` and backing `IWeakReference *`; init/addref/release helper prototypes.
- **Dependencies:** `weakreference.h` type definitions.
- **Integration role:** Contract between object implementations (`main.c`) and shared weak-ref engine (`weakref.c`).
- **Risks:** API assumes correct pairing of `weak_reference_source_init` with strong add/release calls; misuse breaks lifetime guarantees.
- **Study notes:** This abstraction lets each WinRT object delegate weak-reference behavior while retaining custom object struct/vtable layout.

