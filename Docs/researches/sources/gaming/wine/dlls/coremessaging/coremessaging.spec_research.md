# Research: sources/gaming/wine/dlls/coremessaging/coremessaging.spec

Source group: `group-018558-af22d1697157`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/coremessaging/Makefile.in`
- **Purpose:** Build recipe for `coremessaging.dll` in Wine.
- **Important symbols/configuration:** `MODULE = coremessaging.dll`, `IMPORTS = combase`, `IMPORTLIB = coremessaging`, `SOURCES = async.c async_private.idl classes.idl main.c`.
- **Dependencies:** Links against Wine/COM base support via `combase`; IDL files imply generated WinRT/COM headers and proxy metadata.
- **Integration role:** Defines the minimal compilation unit for current CoreMessaging implementation (async primitives + activation/factory code).
- **Risks:** No explicit `coremessaging.spec` mention here (normal for Wine tree, but export completeness depends on spec staying in sync with code).
- **Study notes:** Correlate this with generated artifacts from `async_private.idl` and `classes.idl` to understand ABI surface.

### `sources/gaming/wine/dlls/coremessaging/async.c`
- **Purpose:** Internal WinRT async infrastructure used to implement `IAsyncAction` and `IAsyncOperation<boolean>`.
- **Important symbols/configuration:** `struct async_info`, `IAsyncInfoImpl` vtable (`Completed`, `Result`, `Start`), `async_info_complete()`, `async_action_create()`, `async_operation_boolean_create()`, `HANDLER_NOT_SET`, local `Closed` constant.
- **Dependencies:** COM/WinRT interfaces (`IAsyncInfo`, `IInspectable`, handlers), threadpool APIs (`CreateThreadpoolWork`, `SubmitThreadpoolWork`), `PROPVARIANT`, critical sections, `async_private.idl` contract.
- **Integration role:** Provides reusable async execution wrapper used by CoreMessaging features (currently used by `ShutdownQueueAsync` in `main.c`).
- **Risks:**  
  - Several WinRT metadata methods are `E_NOTIMPL` (`GetIids`, `GetTrustLevel`) reducing API fidelity.  
  - `async_action_GetRuntimeClassName()` returns `IAsyncOperation<Boolean>` string (likely copy/paste mismatch for `IAsyncAction`).  
  - Uses sentinel handler states and manual lock choreography; correct today but fragile under future extension.  
  - `Closed` hardcoded as `4` instead of enum symbol can drift if definitions change.
- **Study notes:** Validate completion semantics against Windows for cancel/error timing and `Completed` assignment edge cases.

### `sources/gaming/wine/dlls/coremessaging/async_private.idl`
- **Purpose:** Defines internal Wine-only async interface and callback typedef used by `async.c`.
- **Important symbols/configuration:** `Wine.Internal.AsyncOperationCompletedHandlerImpl`, `interface IAsyncInfoImpl` (UUID `d81ab70d-82e0-481c-983d-401225d98a2c`), `async_operation_callback` typedef.
- **Dependencies:** Imports `propidl.idl`, `inspectable.idl`, `asyncinfo.idl`, `windowscontracts.idl`; WinRT namespace handling enabled.
- **Integration role:** Type-pruned abstraction layer so different async projected types can share one completion pipeline.
- **Risks:** Internal ABI must remain consistent with generated headers; callback signature mixes HRESULT/STATUS_PENDING conventions and can be misused.
- **Study notes:** Track where generated `IAsyncOperationCompletedHandlerImpl` is cast from typed handlers (seen in `async.c`) for type-safety assumptions.

### `sources/gaming/wine/dlls/coremessaging/classes.idl`
- **Purpose:** Declares WinRT runtime class presence for registration/activation metadata.
- **Important symbols/configuration:** `namespace Windows.System { runtimeclass DispatcherQueueController; }`, `#pragma makedep register`.
- **Dependencies:** `windows.system.idl`.
- **Integration role:** Enables `DllGetActivationFactory` class-name matching to map to `DispatcherQueueController` factory.
- **Risks:** Only declares one runtime class; if more CoreMessaging classes are expected, activation coverage is incomplete.
- **Study notes:** Compare declared runtime classes with `.spec` exports and implemented factories to spot missing activatable types.

### `sources/gaming/wine/dlls/coremessaging/coremessaging.spec`
- **Purpose:** Declares exported DLL entrypoints and calling conventions for Wine loader/PE export table.
- **Important symbols/configuration:** Most exports are `@ stub`; implemented exports include `CreateDispatcherQueueController` and private `DllGetActivationFactory`, `DllCanUnloadNow`.
- **Dependencies:** Must match C symbol implementations and stdcall signatures.
- **Integration role:** Defines external contract visible to applications; currently mostly placeholder/stubbed CoreUI and dispatcher APIs.
- **Risks:** Large stub surface means many callers will hit unimplemented paths at runtime.
- **Study notes:** Prioritize non-stub exports by app demand; keep signatures aligned with Windows prototypes to avoid subtle ABI failures.

### `sources/gaming/wine/dlls/coremessaging/main.c`
- **Purpose:** CoreMessaging DLL main implementation: activation factory + minimal `DispatcherQueueController` object and constructor export.
- **Important symbols/configuration:** `dispatcher_queue_controller_statics`, `factory_vtbl`, `dispatcher_queue_controller_vtbl`, `DllGetActivationFactory()`, `CreateDispatcherQueueController()`, `ShutdownQueueAsync()` using `async_action_create()`.
- **Dependencies:** `private.h`, `dispatcherqueue.h`, WinRT activation APIs (`IActivationFactory`, `WindowsGetStringRawBuffer`), async helper from `async.c`.
- **Integration role:** Bridges WinRT class activation (`Windows.System.DispatcherQueueController`) to concrete COM object; provides legacy export constructor path.
- **Risks:**  
  - Many methods are stubs (`ActivateInstance`, `get_DispatcherQueue`, `CreateOnDedicatedThread`) so behavior is partial.  
  - `ShutdownQueueAsync` is a semi-stub (completes asynchronously without real queue teardown).  
  - Runtime class behavior likely diverges from Windows in threading/lifecycle details.
- **Study notes:** Next key file to inspect is `dispatcherqueue.h`/related implementation to understand missing queue semantics and threading model.

### `sources/gaming/wine/dlls/coremessaging/private.h`
- **Purpose:** Internal shared header for CoreMessaging, centralizing includes, async factory declaration, and WinRT helper macros.
- **Important symbols/configuration:** `async_action_create()` declaration; `DEFINE_IINSPECTABLE`, `DEFINE_IINSPECTABLE_OUTER` macro family for forwarding interface methods to an inner/outer `IInspectable`.
- **Dependencies:** Win32 base headers, WinRT headers (`windows.foundation.h`, `windows.system.h`), `async_private.h`, Wine debug macros.
- **Integration role:** Reduces boilerplate for COM/WinRT wrapper types and ensures consistent interface forwarding patterns across module files.
- **Risks:** Macro-heavy forwarding can obscure ownership/lifetime rules and make debugging interface routing harder.
- **Study notes:** When reading call sites, expand macro mentally to verify which object actually owns refcount and `QueryInterface` decisions.

