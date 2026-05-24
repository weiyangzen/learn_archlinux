# Research: sources/gaming/wine/dlls/ntoskrnl.exe/tests/driver_netio.c

Source group: `group-019270-b76d08b338e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ntoskrnl.exe/tests/Makefile.in`
- **Purpose**: Build config for the `ntoskrnl.exe` test DLL and multiple helper kernel test drivers (`driver`, `driver2`, `driver3`, `driver_netio`, `driver_pnp`).
- **Important config/symbols**:
  - `TESTDLL = ntoskrnl.exe`
  - `IMPORTS` for user-mode test host libs (`advapi32`, `setupapi`, `wintrust`, etc.).
  - Per-driver `*_IMPORTS` include `winecrt0 ntoskrnl hal` (+ `fltmgr` for `driver`, `netio` for `driver_netio`).
  - Per-driver `*_EXTRADLLFLAGS = -nodefaultlibs -nostartfiles -Wl,--subsystem,native` enforces native-driver style linking.
  - `SOURCES` includes all kernel test driver sources plus `ntoskrnl.c` (user-side test entrypoint, not shown here).
- **Dependencies**: Wine build system + DDK headers/APIs exposed by Wine.
- **Integration role**: Central wiring that ensures each specialized test driver is built with correct kernel-mode linkage semantics.
- **Risks**: Misconfigured imports/flags can silently change runtime behavior (e.g., wrong subsystem/startup semantics for driver binaries).
- **Study notes**: Use this file first to understand which source maps to which runtime driver image and import surface.

---

## `sources/gaming/wine/dlls/ntoskrnl.exe/tests/driver.c`
- **Purpose**: Main NT kernel behavior test driver. Exercises IRP lifecycle, sync primitives, object manager, PnP-adjacent behavior, memory APIs, affinity/DPC, device object state, IOCTL semantics, and cross-driver load/unload paths.
- **Important symbols/configuration**:
  - Global test state: `driver_obj`, `lower_device`, `upper_device`, queued async IRPs, counters (`create_count`, `close_count`, `cancel_cnt`, etc.).
  - Dynamic symbol resolution via `get_proc_address()` + `MmGetSystemRoutineAddress()` for optional APIs/exports.
  - Device stack setup in `DriverEntry`: creates lower+upper device objects, attaches stack, symbolic link, allocates work item.
  - Major dispatchers:
    - `driver_Create`, `driver_Close`
    - `driver_IoControl` handling `IOCTL_WINETEST_*` matrix
    - `driver_FlushBuffers`, `driver_QueryInformation`, `driver_QueryVolumeInformation`
  - Test orchestrators:
    - `main_test()` runs large in-thread test sweep, then queues `main_test_task()` to validate system-thread context and async completion.
  - Uses extensive `ok()/todo_wine/win_skip` assertions to encode expected Windows behavior and known Wine gaps.
- **Dependencies**:
  - DDK/NT kernel APIs (`Io*`, `Ke*`, `Ex*`, `Ob*`, `Ps*`, `Mm*`, `FsRtl*`, `Flt*`).
  - Shared constants/structs from `driver.h`.
  - Wine test helpers from `utils.h` (`winetest_init`, assertion macros, platform flags).
- **Integration role**:
  - Primary backend for `ntoskrnl` conformance tests.
  - Interacts with `driver2` via `ZwLoadDriver/ZwUnloadDriver`.
  - Exposes IOCTL endpoints consumed by user-mode test code (`ntoskrnl.c`).
- **Risks / fragile areas**:
  - Heavy async and timing-sensitive logic (work items, timers, DPC, cancellation) can flake on scheduler variance.
  - Intentional edge-case calls can hang/crash on real Windows if misused (comments note known hazards).
  - Global mutable state across IOCTLs requires strict ordering by test harness.
  - Some behavior intentionally diverges under Wine (`todo_wine`), so regressions can hide behind expected-failure masks.
- **Study notes**:
  - Read by feature clusters (IRP/cancel/completion, sync objects, object manager, PnP/object naming, memory/process, affinity/DPC).
  - `driver_IoControl()` switch is the best high-level map from test command to subsystem behavior.
  - `return_status()` is key for METHOD_* transfer semantics and mismatched return-vs-IoStatus behavior validation.

---

## `sources/gaming/wine/dlls/ntoskrnl.exe/tests/driver.h`
- **Purpose**: Shared test contract header between user-mode tests and kernel test drivers.
- **Important symbols/configuration**:
  - IOCTL namespace (`IOCTL_WINETEST_*`) for:
    - core driver tests (`MAIN_TEST`, `RETURN_STATUS_*`, async queue/complete, cancel counters, detach, completion),
    - bus/PnP tests (`BUS_*`),
    - child PDO tests (`CHILD_*`).
  - Shared payload structs:
    - `test_data`
    - `main_test_input`
    - `return_status_params`
  - Shared constants:
    - `teststr`
    - GUIDs (`control_class`, `DEVPKEY_Winetest_*`)
    - socket test ports (`SERVER_LISTEN_PORT`, `CLIENT_LISTEN_PORT`).
  - Macro-generated DEVPROP keys (`WINETEST_DEFINE_DEVPROPS`).
- **Dependencies**: Windows CTL_CODE/GUID/DEVPROP definitions and kernel-visible NT types.
- **Integration role**: Canonical ABI between control app and drivers; ensures IOCTL codes and payload layouts remain synchronized.
- **Risks**:
  - Any IOCTL code or struct layout mismatch breaks tests silently or causes invalid buffer interpretation.
  - Reusing function code `0x80a` across methods is deliberate; caller/driver must match method-specific buffer handling.
- **Study notes**: Treat this as protocol spec; map each IOCTL to implementations in `driver.c` / `driver_pnp.c` / `driver_netio.c`.

---

## `sources/gaming/wine/dlls/ntoskrnl.exe/tests/driver2.c`
- **Purpose**: Minimal auxiliary driver used by `driver.c` load-image and load/unload path tests.
- **Important symbols**:
  - `DriverEntry()` sets `DriverUnload`.
  - `driver_Unload()` only logs.
- **Dependencies**: basic WDM types/APIs + shared test header include.
- **Integration role**: Target for `ZwLoadDriver`, `ZwUnloadDriver`, and image-load notify callback assertions in `driver.c`.
- **Risks**: Minimal logic; primary risk is registry/service configuration mismatch in harness, not source complexity.
- **Study notes**: Keep in mind this driver is intentionally “boring” so observed behavior isolates loader/notification semantics.

---

## `sources/gaming/wine/dlls/ntoskrnl.exe/tests/driver3.c`
- **Purpose**: Negative-path helper driver; `DriverEntry()` deliberately returns `STATUS_NOT_IMPLEMENTED`.
- **Important symbols**: single `DriverEntry()` with debug print.
- **Dependencies**: basic `winternl`/`wdm` types.
- **Integration role**: Supports tests expecting driver load/init failure behavior.
- **Risks**: None in logic; behavior depends on how harness uses this failure case.
- **Study notes**: Useful for validating error propagation in driver load workflows.

---

## `sources/gaming/wine/dlls/ntoskrnl.exe/tests/driver_netio.c`
- **Purpose**: Kernel-socket (WSK / `netio.sys`) conformance tests: address resolution, listen/accept/send/receive/close, connect path, and error handling.
- **Important symbols/configuration**:
  - WSK lifecycle globals: `client_npi`, `registration`, `provider_npi`, shared `wsk_irp` and completion event.
  - `netio_init()/netio_uninit()` register/capture/release WSK provider.
  - Core tests:
    - `test_wsk_get_address_info()`
    - `test_wsk_listen_socket()`
    - `test_wsk_connect_socket()`
  - IOCTL entry: `IOCTL_WINETEST_MAIN_TEST` runs the above tests.
  - Device/link names: `\\Device\\winetest_netio`, `\\DosDevices\\winetest_netio`.
- **Dependencies**:
  - WSK headers/APIs (`ddk/wsk.h`), kernel IRP/MDL primitives, shared constants from `driver.h` (ports).
- **Integration role**:
  - Separate driver image to isolate netio/WSK behavior from generic ntoskrnl tests.
  - Invoked by user-mode harness through same IOCTL pattern as other drivers.
- **Risks / fragile areas**:
  - Network and timing sensitivity (accept/connect waits, loopback assumptions).
  - Reuse of shared IRP requires strict `IoReuseIrp`/completion discipline.
  - Several comments note operations that can hang/BSOD on Windows if misused; test intentionally avoids those unsafe variants.
- **Study notes**:
  - Focus on async pattern template: set completion routine -> submit -> wait event -> inspect `IoStatus`.
  - Good reference for expected WSK status codes under both success and invalid-state paths.

---

## `sources/gaming/wine/dlls/ntoskrnl.exe/tests/driver_pnp.c`
- **Purpose**: Synthetic bus/PnP driver testbed covering FDO/PDO PnP IRPs, dynamic child enumeration/removal, device/interface properties, registry key access, and queue teardown on removal.
- **Important symbols/configuration**:
  - Bus/control GUIDs: `bus_class`, `child_class`; symbolic links `control_symlink`, `bus_symlink`.
  - Topology globals: `bus_fdo`, `bus_pdo`, `device_list`, `driver_lock`.
  - `struct device` models child PDO state (ID, symlink, power, pending IRP queue, sync events).
  - IRP queue helpers: `irp_queue_init/push/pop/clear`.
  - Dispatch paths:
    - PnP: `driver_pnp()` -> `fdo_pnp()` / `pdo_pnp()`
    - Power: `driver_power()`
    - IOCTL: `driver_ioctl()` -> `fdo_ioctl()` / `pdo_ioctl()`
  - IOCTL-driven orchestration:
    - bus main/query/interface ops (`IOCTL_WINETEST_BUS_*`)
    - child control and pending/removal checks (`IOCTL_WINETEST_CHILD_*`)
  - Property/registry validation helpers:
    - `test_device_properties`, `test_child_device_properties`
    - `test_device_interface_properties`
    - `test_device_registry_key`, `test_child_device_registry_key`
- **Dependencies**:
  - WDM PnP/Power APIs, devprop APIs (`devpkey.h`), Wine list utilities (`wine/list.h`), shared keys/IOCTLs from `driver.h`.
- **Integration role**:
  - Emulates a bus enumerator + child PDOs so user-mode tests can assert end-to-end Windows PnP manager behavior inside Wine.
  - Complements `driver.c` by covering PnP/property flows not exercised in the generic driver.
- **Risks / fragile areas**:
  - High race potential around async `IoInvalidateDeviceRelations()` and manual event synchronization.
  - Global counters (`remove_device_count`, etc.) are test-order dependent.
  - Pending IRP cleanup correctness is critical to avoid leaks/hangs during removal paths.
  - Many `todo_wine` expectations indicate known behavioral mismatches.
- **Study notes**:
  - Track FDO vs PDO responsibilities separately.
  - The add/remove child IOCTL flow is the core scenario; follow it with corresponding PnP minor-function handling.
  - Property tests are valuable for verifying persistent metadata plumbing across device and interface scopes.

