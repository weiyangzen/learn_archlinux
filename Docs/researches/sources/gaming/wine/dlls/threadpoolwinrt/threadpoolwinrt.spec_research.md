# Research: sources/gaming/wine/dlls/threadpoolwinrt/threadpoolwinrt.spec

Source group: `group-019509-7774c01cde06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/threadpoolwinrt/Makefile.in`
- **Purpose:** Build definition for Wine’s `threadpoolwinrt.dll` WinRT shim.
- **Important symbols/config:** `MODULE = threadpoolwinrt.dll`; `IMPORTS = combase uuid`; sources are `classes.idl` and `main.c`.
- **Dependencies:** COM/WinRT base plumbing via `combase`; GUID/link support via `uuid`; generated headers/stubs from IDL.
- **Integration role:** Wires this DLL into Wine build so WinRT `Windows.System.Threading.ThreadPool` activation code is compiled and linked.
- **Risks:** Minimal build file risk; correctness depends on `main.c` behavior and IDL-generated metadata.
- **Study notes:** Confirm generated artifacts from `classes.idl` are consumed as expected in Wine’s WIDL pipeline.

## `sources/gaming/wine/dlls/threadpoolwinrt/classes.idl`
- **Purpose:** Declares WinRT namespace/class surface for `Windows.System.Threading.ThreadPool`.
- **Important symbols/config:** `#pragma winrt ns_prefix`; imports `windows.system.threading.idl`; declares `runtimeclass ThreadPool`.
- **Dependencies:** Upstream WinRT threading IDL contract; Wine WIDL WinRT mode.
- **Integration role:** Provides metadata/signature basis so activation and interface bindings in C match WinRT expectations.
- **Risks:** Very thin declaration; any mismatch with imported threading IDL or runtime implementation can cause activation/interface inconsistencies.
- **Study notes:** Treat this as metadata glue, not behavior; behavior lives in `main.c`.

## `sources/gaming/wine/dlls/threadpoolwinrt/main.c`
- **Purpose:** Implements WinRT activation factory and partial `IThreadPoolStatics` behavior for async work scheduling.
- **Important symbols/config:** `threadpool_factory` (`IActivationFactory` + `IThreadPoolStatics`); `async_action` (`IAsyncAction` + `IAsyncInfo`); `run_async`; `submit_threadpool_work`; `submit_standalone_thread_work`; `DllGetActivationFactory`.
- **Dependencies:** Win32 threading APIs (`CreateThreadpool*`, `CreateThread`, `SetThreadPriority`), COM/WinRT interfaces (`IActivationFactory`, `IThreadPoolStatics`, `IWorkItemHandler`, `IAsyncAction`, `IAsyncInfo`), Wine debug/logging macros.
- **Integration role:** Enables `Windows.System.Threading.ThreadPool` static async entrypoints (`RunAsync`, `RunWithPriorityAsync`, `RunWithPriorityAndOptionsAsync`) to dispatch handlers on Wine-hosted threads/pools.
- **Risks:** Returned `IAsyncAction`/`IAsyncInfo` is largely stubbed (`E_NOTIMPL` for completion/status/results), so consumers expecting full WinRT async semantics may break. `CreateThreadpoolWork` items are submitted but never explicitly `CloseThreadpoolWork`’d, suggesting per-call work object leak risk. `run_async` validates priority but not full `options` domain (non-`TimeSliced` values fall back to pool path). `DllGetClassObject` is unimplemented, limiting COM class-object usage to activation-factory path.
- **Study notes:** This is a pragmatic compatibility layer, not a complete WinRT async implementation. Focus future research on lifecycle/completion semantics and threadpool work object ownership.

## `sources/gaming/wine/dlls/threadpoolwinrt/threadpoolwinrt.spec`
- **Purpose:** Export table for DLL entry points.
- **Important symbols/config:** Private stdcall exports: `DllCanUnloadNow`, `DllGetActivationFactory`, `DllGetClassObject`.
- **Dependencies:** Must align with implemented exports in `main.c` and Wine loader expectations.
- **Integration role:** Makes activation entrypoints discoverable to Wine runtime while marking them private.
- **Risks:** Spec advertises `DllCanUnloadNow`, but no implementation appears in provided C file; likely resolved elsewhere or potentially missing/stubbed at link/runtime.
- **Study notes:** Verify symbol resolution for `DllCanUnloadNow` during full build/link to rule out export/implementation drift.

