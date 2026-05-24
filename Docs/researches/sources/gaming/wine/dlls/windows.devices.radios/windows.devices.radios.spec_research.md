# Research: sources/gaming/wine/dlls/windows.devices.radios/windows.devices.radios.spec

Source group: `group-019657-df562fbccbc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/windows.devices.radios/Makefile.in`
- **Purpose:** Build definition for `windows.devices.radios.dll`.
- **Important symbols/config:** `MODULE = windows.devices.radios.dll`, `IMPORTS = combase`, sources are `async.c`, `async_private.idl`, `classes.idl`, `main.c`, `vector.c`.
- **Dependencies:** COM/WinRT base support from `combase`.
- **Integration role:** Wires WinRT async helpers, activation factory logic, and vector collection support into one DLL.
- **Risks:** If generated headers from IDL drift from C implementations, interface ABI mismatches can occur.
- **Study notes:** This Makefile confirms this DLL is self-contained except for combase/runtime contracts.

## FILE: `sources/gaming/wine/dlls/windows.devices.radios/async.c`
- **Purpose:** Internal WinRT async infrastructure used to implement `IAsyncAction` and `IAsyncOperation<IInspectable>`.
- **Important symbols/config:** `struct async_info`, `IAsyncInfoImpl` vtable (`put_Completed/get_Completed/get_Result/Start`), `HANDLER_NOT_SET` sentinel, threadpool path via `CreateThreadpoolWork`/`SubmitThreadpoolWork`.
- **Dependencies:** `async_private.h` custom interface, WinRT COM interfaces (`IAsyncInfo`, `IAsyncAction`, `IAsyncOperation_*`), `PROPVARIANT`, threadpool APIs, critical sections.
- **Integration role:** `main.c` calls `async_operation_inspectable_create()` to return async WinRT results; callback model lets feature code supply operation logic.
- **Risks:** `Cancel` can be overwritten by later completion state in `async_info_complete`; several metadata methods are `E_NOTIMPL`; `async_action_GetRuntimeClassName` string looks copy-pasted from `IAsyncOperation<Boolean>` instead of `IAsyncAction`.
- **Study notes:** Start path is “try sync first, fall back async if callback returns `STATUS_PENDING`”; completion callback invocation is guarded against re-entrancy by nulling handler before invoke.

## FILE: `sources/gaming/wine/dlls/windows.devices.radios/async_private.idl`
- **Purpose:** Defines internal-only async abstraction interface for this DLL.
- **Important symbols/config:** `Wine.Internal.AsyncOperationCompletedHandlerImpl` delegate, `IAsyncInfoImpl` UUID `d81ab70d-82e0-481c-983d-401225d98a2c`, callback typedef `async_operation_callback`.
- **Dependencies:** `propidl.idl`, `inspectable.idl`, `asyncinfo.idl`, `windowscontracts.idl`.
- **Integration role:** Generates bindings used by `async.c` and exported helpers in `private.h`.
- **Risks:** Internal interface must stay consistent with C side casts between typed completed handlers and `IAsyncOperationCompletedHandlerImpl`.
- **Study notes:** This is a type-pruned generic async handler bridge to avoid template explosion across concrete WinRT async types.

## FILE: `sources/gaming/wine/dlls/windows.devices.radios/classes.idl`
- **Purpose:** Declares runtime class registration metadata for `Windows.Devices.Radios.Radio`.
- **Important symbols/config:** `#pragma makedep register`, `#pragma winrt ns_prefix`, `runtimeclass Radio;`.
- **Dependencies:** `windows.devices.radios.idl` (public API contract).
- **Integration role:** Enables activation metadata so `DllGetActivationFactory` can serve the `Radio` runtime class.
- **Risks:** Only class declaration is present; behavioral surface must be implemented in C factory/statics code.
- **Study notes:** Minimal WinRT class registration scaffold, no method contracts declared here.

## FILE: `sources/gaming/wine/dlls/windows.devices.radios/main.c`
- **Purpose:** Core DLL entry for WinRT activation and `IRadioStatics` implementation.
- **Important symbols/config:** `struct radio_statics`, static singleton `radio_factory`, `DllGetActivationFactory`, `radio_statics_GetRadiosAsync`.
- **Dependencies:** WinRT activation interfaces, `vector_create()` (from `vector.c`), `async_operation_inspectable_create()` (from `async.c`), `RuntimeClass_Windows_Devices_Radios_Radio`.
- **Integration role:** Bridges class activation to a singleton factory; currently only `GetRadiosAsync` is partially wired.
- **Risks:** Most methods are stubs (`E_NOTIMPL`), `DllGetClassObject` unimplemented, `GetRadiosAsync` returns an empty view with `FIXME`, so API behavior is non-functional for real device enumeration.
- **Study notes:** `get_radios_async` builds typed empty `IVectorView<Radio>` through generic inspectable vector plumbing, then wraps it as async result.

## FILE: `sources/gaming/wine/dlls/windows.devices.radios/private.h`
- **Purpose:** Shared internal header for module-wide types, imports, and helper macros.
- **Important symbols/config:** `struct vector_iids`, declarations for `vector_create` and `async_operation_inspectable_create`, `DEFINE_IINSPECTABLE*` macro family.
- **Dependencies:** Win32/COM headers, WinRT headers (`windows.foundation.h`, `windows.devices.radios.h`), generated `async_private.h`.
- **Integration role:** Centralizes adapter patterns for dual-interface COM objects and cross-file helper contracts.
- **Risks:** Macro-based interface forwarding is concise but easy to misuse if object layout assumptions change.
- **Study notes:** `DEFINE_IINSPECTABLE_OUTER` is key for “inner/outer” forwarding used by async wrapper objects.

## FILE: `sources/gaming/wine/dlls/windows.devices.radios/vector.c`
- **Purpose:** Generic `IVector<IInspectable>`, `IVectorView<IInspectable>`, `IIterable`, `IIterator` implementation with runtime-supplied IID mapping.
- **Important symbols/config:** `struct vector`, `struct vector_view`, `struct iterator`, `vector_create(const struct vector_iids *iids, void **out)`.
- **Dependencies:** `private.h`, WinRT collection interfaces, COM refcount/lifetime semantics.
- **Integration role:** Provides collection backbone for `GetRadiosAsync` and potentially other WinRT APIs in this DLL.
- **Risks:** `vector_InsertAt` lacks bounds check for `index > size` and can memmove invalid ranges; many `IInspectable` metadata methods remain `E_NOTIMPL`; thread safety is absent (expected, but important for callers).
- **Study notes:** Design is reusable across typed projections by swapping IID set (`vector/view/iterable/iterator`) while storing raw `IInspectable*`.

## FILE: `sources/gaming/wine/dlls/windows.devices.radios/windows.devices.radios.spec`
- **Purpose:** DLL export map.
- **Important symbols/config:** Private COM exports (`DllGetActivationFactory`, `DllGetClassObject`, registration/unload entrypoints) and stubbed radio-monitor exports (`RadioDevice*`, `Start/StopRadioMonitor`).
- **Dependencies:** Wine loader/export mechanism.
- **Integration role:** Defines ABI surface visible to loader/consumers; pairs with `main.c` implementations.
- **Risks:** Several exports are stubs, so external callers may resolve symbols but get no functional behavior.
- **Study notes:** Confirms this module is still scaffold-stage for low-level radio device/monitor operations.

