# Research: sources/gaming/wine/dlls/windows.perception.stub/windows.perception.stub.spec

Source group: `group-019687-9a4f7bf35291`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/windows.perception.stub/Makefile.in`
- **Purpose:** Build definition for `windows.perception.stub.dll` in Wine.
- **Important symbols/configuration:** `MODULE = windows.perception.stub.dll`; `IMPORTS = combase user32`; `SOURCES` wires `anchor.c`, `async.c`, `async_private.idl`, `classes.idl`, `holographic_space.c`, `main.c`, `observer.c`.
- **Dependencies:** `combase` (WinRT/COM foundations), `user32` (window validation used by holographic interop).
- **Integration role:** Establishes this DLL as a WinRT stub component with generated headers from IDL and multiple activation factories.
- **Risks:** If imports or source list drift from implementation (e.g., missing IDL-generated types), compile/link failures are likely.
- **Study notes:** Treat this as the module composition map; it tells you where behavior is real vs scaffolded.

## `sources/gaming/wine/dlls/windows.perception.stub/anchor.c`
- **Purpose:** Implements activation factory and static interface plumbing for `Windows.Perception.Spatial.SpatialAnchorExporter`.
- **Important symbols/configuration:** `struct exporter`; `factory_QueryInterface`; `ISpatialAnchorExporterStatics`; `request_access_async()` returning `SpatialPerceptionAccessStatus_DeniedBySystem`; `async_operation_request_access_create`; global `anchor_exporter_factory`.
- **Dependencies:** `private.h` WinRT type surface; async helper in `async.c`; COM refcounting + GUID matching.
- **Integration role:** Exposes class-level APIs via `DllGetActivationFactory`; currently provides a deterministic access-denied async response path.
- **Risks:** Most methods are `E_NOTIMPL`; caller behavior may diverge from Windows when apps expect functional exporter/default instance. Duplicate includes (`private.h`, `wine/debug.h`) indicate minor hygiene issue.
- **Study notes:** Core implemented behavior is `RequestAccessAsync`; everything else is mostly interface presence and refcount correctness.

## `sources/gaming/wine/dlls/windows.perception.stub/async.c`
- **Purpose:** Generic internal WinRT async engine plus concrete `IAsyncOperation<SpatialPerceptionAccessStatus>` wrapper.
- **Important symbols/configuration:** `struct async_info` state machine; `HANDLER_NOT_SET`; `Closed` sentinel; `async_info_complete`; `IAsyncInfoImpl` methods (`put/get_Completed`, `Result`, `Start`); threadpool path via `CreateThreadpoolWork`/`SubmitThreadpoolWork`; `async_operation_request_access_create`.
- **Dependencies:** `async_private.h`/IDL-generated internals, COM/WinRT interfaces, `PROPVARIANT`, Windows threadpool APIs, synchronization (`CRITICAL_SECTION`).
- **Integration role:** Shared async substrate used by perception stubs (currently access requests), allowing sync-complete or deferred completion (`STATUS_PENDING`).
- **Risks:** Subtle lifecycle/concurrency edges (handler races, close/cancel timing, re-entrancy during release); correctness depends on callback contract and proper `PROPVARIANT` typing.
- **Study notes:** This file carries most non-trivial logic in the module; understand its state transitions first before extending any async API.

## `sources/gaming/wine/dlls/windows.perception.stub/async_private.idl`
- **Purpose:** Defines internal, type-pruned async abstraction used by C implementation.
- **Important symbols/configuration:** `Wine.Internal.AsyncOperationCompletedHandlerImpl`; `interface IAsyncInfoImpl` with `Completed`, `Result`, `Start`; callback typedef `async_operation_callback`.
- **Dependencies:** `propidl.idl`, `inspectable.idl`, `asyncinfo.idl`, `windowscontracts.idl`.
- **Integration role:** Generates the private ABI (`async_private.h`) that bridges generic async plumbing with typed WinRT operations in C.
- **Risks:** Internal interface is non-public; any signature mismatch with C usage can break runtime behavior silently.
- **Study notes:** This is the contract behind `async.c`; changes here cascade into codegen and vtable layout expectations.

## `sources/gaming/wine/dlls/windows.perception.stub/classes.idl`
- **Purpose:** Declares WinRT runtime classes this DLL registers/serves.
- **Important symbols/configuration:** Runtime classes: `SpatialAnchorExporter`, `SpatialSurfaceObserver`, `HolographicSpace`; `#pragma makedep register`.
- **Dependencies:** `windows.perception.spatial.surfaces.idl`, `windows.graphics.holographic.idl`.
- **Integration role:** Provides metadata/registration linkage so activation by runtime class name routes to this DLL.
- **Risks:** If declared classes and `DllGetActivationFactory` mappings diverge, activation failures occur despite compilation success.
- **Study notes:** Use as authoritative class list for factory dispatch coverage.

## `sources/gaming/wine/dlls/windows.perception.stub/holographic_space.c`
- **Purpose:** Stub implementation for `Windows.Graphics.Holographic.HolographicSpace` statics, interop, and instance object.
- **Important symbols/configuration:** `struct holographic_space_statics`; interfaces `IHolographicSpaceStatics2`, `IHolographicSpaceStatics3`, `IHolographicSpaceInterop`; `holographic_space_interop_CreateForWindow`; `dummy_cookie`; global `holographic_space_factory`.
- **Dependencies:** `user32` (`IsWindow`, `IsWindowVisible`), WinRT holographic interfaces, COM plumbing macros from `private.h`.
- **Integration role:** Provides activation + minimal behavior (mostly reports unsupported/unavailable, placeholder event token, basic object creation path).
- **Risks:** Many stubs return `E_NOTIMPL` or inert defaults (`FALSE`, zero adapter ID), which may unblock probing but break real holographic workflows; `CreateForWindow` argument policy may differ from Windows expectations.
- **Study notes:** Distinguish “API presence for compatibility” from “functional holographic pipeline” here.

## `sources/gaming/wine/dlls/windows.perception.stub/main.c`
- **Purpose:** DLL entrypoints for COM class object and WinRT activation factory resolution.
- **Important symbols/configuration:** `DllGetClassObject` always `CLASS_E_CLASSNOTAVAILABLE`; `DllGetActivationFactory` maps class strings to `observer_factory`, `holographic_space_factory`, `anchor_exporter_factory`.
- **Dependencies:** WinRT string APIs (`WindowsGetStringRawBuffer`), runtime class constants, factory globals from other C units.
- **Integration role:** Central dispatcher tying runtime class names to per-file factory singletons.
- **Risks:** String-based dispatch has no fallback logging for unknown classes beyond class-not-available; no CLSID class object support.
- **Study notes:** This is the integration hub; any new runtimeclass needs both IDL declaration and a branch here.

## `sources/gaming/wine/dlls/windows.perception.stub/observer.c`
- **Purpose:** Implements activation factory/statics for `SpatialSurfaceObserver` APIs.
- **Important symbols/configuration:** `struct observer`; support for `ISpatialSurfaceObserverStatics` and `ISpatialSurfaceObserverStatics2`; `observer_statics_RequestAccessAsync` currently `E_NOTIMPL`; `observer_statics2_IsSupported` returns `FALSE`; global `observer_factory`.
- **Dependencies:** WinRT surface interfaces, shared inspectable helper macros.
- **Integration role:** Exposes observer class shape so apps can query interfaces even though behavior is mostly stubbed.
- **Risks:** Missing async access request implementation may be an app blocker; false capability reporting can alter code paths unpredictably.
- **Study notes:** Compare this with `anchor.c` to see a more complete async path candidate for parity improvements.

## `sources/gaming/wine/dlls/windows.perception.stub/private.h`
- **Purpose:** Internal umbrella header for this DLL’s WinRT/COM types, factory externs, async factory function, and helper macros.
- **Important symbols/configuration:** Includes Windows Foundation/Perception/Holographic headers; extern factory pointers; `async_operation_request_access_create`; macros `DEFINE_IINSPECTABLE`, `DEFINE_IINSPECTABLE_OUTER`.
- **Dependencies:** Generated headers from IDL (`windows.foundation.h`, perception/holographic headers, `async_private.h`), core Win32 headers.
- **Integration role:** Enforces common implementation pattern for interface forwarding to base/outer `IInspectable`.
- **Risks:** Macro-based delegation can obscure control flow and hide interface-specific nuances; misuse can create incorrect identity/refcount behavior.
- **Study notes:** Understanding these macros is key to reading all factory/statics implementations quickly.

## `sources/gaming/wine/dlls/windows.perception.stub/windows.perception.stub.spec`
- **Purpose:** Export table declaration for Wine loader.
- **Important symbols/configuration:** Private stdcall exports `DllCanUnloadNow`, `DllGetActivationFactory`, `DllGetClassObject`; stubs `DllGetActivationFactoryPerceptionStub`, `GetProxyDllInfo`.
- **Dependencies:** Wine spec/build system and matching implemented entrypoints.
- **Integration role:** Makes activation entrypoints visible to runtime while keeping them marked private to Wine internals.
- **Risks:** Declared-but-stubbed exports indicate incomplete proxy/compat behavior for some callers.
- **Study notes:** Cross-check this file when diagnosing “entrypoint present but behavior missing” issues.

