# Research: sources/gaming/wine/dlls/ntoskrnl.exe/sync.c

Source group: `group-019269-237a124aed14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ntoskrnl.exe/pnp.c`

- **Purpose**: Implements Wine’s NTOSKRNL Plug and Play layer, mapping kernel-style PnP IRPs and device interface APIs onto SetupAPI/registry/RPC mechanisms in user mode.
- **Important symbols/configuration**:
  - `invalidated_devices_cs` + `invalidated_devices_cv` + `invalidated_devices[]`: async queue for `IoInvalidateDeviceRelations(BusRelations)`.
  - `struct device_interface` + `device_interfaces` (RB-tree): tracks registered interfaces, enable state, backing PDO, class GUID.
  - IRP helpers: `get_device_id()`, `get_device_text()`, `get_device_caps()`, `send_pnp_irp()`.
  - Device lifecycle: `enumerate_new_device()` -> `install_device_driver()` -> `start_device()` -> `create_dyn_data_key()`.
  - Root-enumerated flow: `wine_enumerate_root_devices()`, `pnp_manager_device_pnp()`, `root_pnp_device` list on `wine_driver`.
  - Interface/property exports: `IoRegisterDeviceInterface`, `IoSetDeviceInterfaceState`, `IoGet/SetDeviceProperty*`, `IoGet/SetDeviceInterfacePropertyData`.
  - Eventing: `send_devicechange()` via `plugplay_send_event` over `\\pipe\\wine_plugplay` RPC binding.
- **Dependencies**:
  - Heavy use of `SetupDi*` (`setupapi.h`) and registry (`winreg.h`) for device DB/state.
  - Kernel emulation APIs (`IoCallDriver`, `Ob*`, `ZwLoadDriver`, `ExFreePool`, etc.).
  - RPC exception filter path (`I_RpcExceptionFilter`) for device-change notifications.
- **Integration role**:
  - Central bridge between bus/FDO/PDO IRP model and Wine’s userspace device installation/configuration.
  - Feeds Win32 device broadcast events (`DBT_DEVICEARRIVAL`, `DBT_DEVICEREMOVECOMPLETE`, `DBT_CUSTOMEVENT`).
  - Maintains pseudo-legacy dynamic key state under `HKEY_DYN_DATA`.
- **Risks / notable gaps**:
  - `send_pnp_irp()` and `get_device_caps()` build synchronous IRPs with `NULL` event pointer but still wait on a local event if pending; this looks inconsistent and may risk hangs or undefined completion behavior.
  - Mixed Win32 error code returns in NTSTATUS-returning APIs (sometimes direct `GetLastError()`).
  - Many `FIXME`/stubs remain (`PoRequestPowerIrp`, partial property/relation handling).
  - Shared structures (`device_interfaces` tree) appear without explicit locking in this file; concurrent register/enable/property operations may race.
  - Path munging in `IoSetDeviceInterfaceState()` relies on hardcoded string structure assumptions.
- **Study notes**:
  - Trace full bus refresh: `IoInvalidateDeviceRelations` -> enum thread -> `handle_bus_relations()` diff/add/remove.
  - Compare behavior with Windows for interface enable/disable registry layout and symbolic-link semantics.
  - Validate error-code contract at API boundaries (NTSTATUS vs Win32).

## `sources/gaming/wine/dlls/ntoskrnl.exe/sync.c`

- **Purpose**: Provides NT kernel synchronization primitives (events, semaphores, mutexes, timers, spinlocks, ERESOURCE, remove locks, device queues) on top of Win32/Nt primitives.
- **Important symbols/configuration**:
  - `sync_cs`: global lock protecting internal handle/state transitions.
  - `enum object_type`: internal type tags for event/mutex/semaphore/timer dispatch behavior.
  - `KeWaitForMultipleObjects()`: core waiter that lazily creates host sync handles and reuses `DISPATCHER_HEADER.WaitListHead` fields for handle/waiter count.
  - Event type plumbing: `create_event_object()`, `ExEventObjectType`; semaphore type object `ExSemaphoreObjectType`.
  - Timer implementation: threadpool timer (`CreateThreadpoolTimer`) + `ke_timer_complete_proc()` invokes DPC callback then signals.
  - Spinlock variants: simple test-and-set + queued spin lock chain (`KeAcquire/ReleaseInStackQueuedSpinLock*`).
  - ERESOURCE implementation family: shared/exclusive acquisition policies and waiter wake-up logic.
- **Dependencies**:
  - NT APIs (`NtWaitForMultipleObjects`, `NtCreateEvent`, `NtDelayExecution`, etc.).
  - Win32 sync/threadpool APIs (`CreateEventW`, `CreateSemaphoreW`, `CreateThreadpoolTimer`, `SetThreadpoolTimer`).
  - Wine kernel object layer (`alloc_kernel_object`, `kernel_object_from_handle`, object types).
- **Integration role**:
  - Foundational runtime for many ntoskrnl/wdm codepaths; other Wine kernel-driver shims depend on these semantics for correctness.
  - Exposes both classic WDM entry points (`Ke*`, `Ex*`, `Io*`) and compatibility wrappers.
- **Risks / notable gaps**:
  - `ExReleaseResourceForThreadLite()` has error paths that `return` without releasing `resource->SpinLock`; this can deadlock the resource subsystem.
  - `resource_get_shared_entry()` reallocates owner table without null-check handling; OOM can corrupt flow/crash.
  - IRQL semantics are simplified/stubbed in places (`KeAcquireSpinLockRaiseToDpc` returns `0`; guarded/APC behavior partial).
  - WaitListHead field overloading is nonstandard and fragile if external code expects canonical list semantics.
  - Stubbed alert/APC APIs (`KeTestAlertThread`, `KeAlertThread`) always succeed, potentially hiding driver logic issues.
- **Study notes**:
  - Prioritize auditing lock-release correctness and OOM handling in ERESOURCE paths.
  - Verify waiter fairness/starvation behavior against Windows for `ExAcquireShared*` variants.
  - Review timer cancellation races (`KeCancelTimer`) relative to DPC object lifetime ownership.

