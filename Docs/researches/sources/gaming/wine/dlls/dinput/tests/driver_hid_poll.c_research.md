# Research: sources/gaming/wine/dlls/dinput/tests/driver_hid_poll.c

Source group: `group-018743-a6b70635632c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dinput/tests/driver_hid.c`
**Purpose**
- Kernel test minidriver (`winetest_hid.sys`) used by `dinput` HID tests to validate hidclass/minidriver IRP flow for non-polled devices.

**Important symbols / configuration**
- `DriverEntry()`: registers as HID minidriver via `HidRegisterMinidriver()`, sets dispatch table, stores original hidclass device-control dispatch in `hidclass_driver_ioctl`.
- `struct hid_device`: per-device mini extension state (`expect_*` pointers + `control_symlink`).
- `driver_add_device()`: validates HID FDO/PDO wiring, registers interface with `control_class`.
- PnP handler `driver_pnp()`:
  - Enables/disables device interface on `IRP_MN_START_DEVICE` / `IRP_MN_REMOVE_DEVICE`.
  - Handles `IRP_MN_QUERY_DEVICE_RELATIONS` for `RemovalRelations` via `get_device_relations()`.
- IOCTL handlers:
  - Forwards test-control IOCTLs (`IOCTL_WINETEST_HID_*`, `IOCTL_WINETEST_HID_WAIT_INPUT`) to bus PDO.
  - Handles `IOCTL_WINETEST_DEVICE_CHANGE` with `IoReportTargetDeviceChangeAsynchronous`.
  - Rejects create/remove-device IOCTLs here (`STATUS_NOT_SUPPORTED`) because those are bus-driver responsibilities.

**Dependencies**
- WDM/HID kernel APIs: `IoCallDriver`, `IoRegisterDeviceInterface`, `HidRegisterMinidriver`, `HID_DEVICE_EXTENSION`.
- Shared test framework from `driver_hid.h` (`ok`, `trace`, `winetest_init/cleanup`, debug string helpers).
- Bus-side control protocol from custom IOCTL definitions.

**Integration role**
- Sits between hidclass and test bus PDO; asserts object topology and forwards most traffic, while injecting/observing selected control paths for conformance checks.

**Risks / caveats**
- Tight dependence on internal object layout/ordering expectations (`todo_wine` markers show known divergence).
- Memory ownership in `get_device_relations()` and async notification path must remain correct; leaks/double frees would affect test stability.
- Always calls down stack after local PnP switch handling; subtle if lower stack expects unmodified status semantics.

**Study notes**
- Compare with `driver_hid_poll.c`: same scaffold, but non-polled variant and includes `IOCTL_WINETEST_HID_WAIT_INPUT` forwarding + device-change IOCTL path.

---

## `sources/gaming/wine/dlls/dinput/tests/driver_hid.h`
**Purpose**
- Shared contract header between user-mode test harness and kernel test drivers (bus/hid/hid_poll), plus embedded kernel-side `wine/test` runtime when `WINE_DRIVER_TEST` is defined.

**Important symbols / configuration**
- `control_class` GUID (`deadbeef-...`) used for control interface discovery.
- Custom IOCTL namespace (`IOCTL_WINETEST_*`) for expect queues, input injection, context tagging, and bus device create/remove/change.
- Test payload structs:
  - `struct hid_expect` (expected IOCTL/report/status tuples).
  - `struct hid_device_desc` (virtual HID descriptor/caps/strings/queues/context).
  - `struct winetest_shared_data` (cross-boundary counters/settings mapping).
- Debug helpers: `debugstr_pnp()` and `debugstr_ioctl()` mappings.
- Kernel test runtime:
  - `winetest_init()` maps shared section `\BaseNamedObjects\winetest_dinput_section` and opens `C:\windows\winetest_dinput_okfile`.
  - `winetest_cleanup()` flushes counters back to shared section.

**Dependencies**
- HID/DDK headers (`hidsdi.h`, `hidport.h`, `hidclass.h`) and Wine test macros.
- NT native APIs (`ZwOpenSection`, `ZwMapViewOfSection`, `ZwOpenFile`, etc.).

**Integration role**
- Defines ABI-like control/data protocol across user-mode `hid.c` and kernel test drivers; also provides synchronized reporting channel from kernel tests back to wine test output.

**Risks / caveats**
- Shared-memory and file-object naming are hardcoded; collisions/permission constraints can skip/fail tests.
- IOCTL/struct evolution must stay synchronized across all driver and harness sources.

**Study notes**
- Treat this as the canonical schema for bus/HID test interactions; changes here ripple through all test drivers and helper functions.

---

## `sources/gaming/wine/dlls/dinput/tests/driver_hid_poll.c`
**Purpose**
- Polled HID minidriver test variant (`winetest_hid_poll.sys`) to validate hidclass behavior with `DevicesArePolled = TRUE`.

**Important symbols / configuration**
- Same core dispatch architecture as `driver_hid.c`.
- `DriverEntry()` sets `HID_MINIDRIVER_REGISTRATION.DevicesArePolled = TRUE`.
- `driver_internal_ioctl()` suppresses verbose trace spam for `IOCTL_HID_READ_REPORT`.
- `check_device()` tolerates `device->NextDevice` chain differences (extra check versus non-polled version).
- Forwards core expect/input/context IOCTLs; no explicit `IOCTL_WINETEST_DEVICE_CHANGE` case.

**Dependencies**
- Same WDM/HID + `driver_hid.h` framework as non-polled driver.
- Consumed by user-mode tests that specifically exercise polling frequency and overlapped read behavior.

**Integration role**
- Provides alternate driver service (`winetest_hid_poll`) installed via INF in `hid.c`; enables A/B testing of read semantics, poll-frequency IOCTLs, and buffering behavior.

**Risks / caveats**
- Poll timing and queue semantics are timing-sensitive; tests may be flaky under load/VM latency.
- Expected topology differences (`NextDevice`) are platform-sensitive (`todo_wine`/compat accommodations remain).

**Study notes**
- Best read alongside `test_hid_driver(..., polled=TRUE)` and `test_hidp()` poll branch in `hid.c`.

---

## `sources/gaming/wine/dlls/dinput/tests/hid.c`
**Purpose**
- Main user-mode integration test harness for Wine/Windows HID + DirectInput behavior using dynamically installed virtual bus/HID kernel drivers.

**Important symbols / configuration**
- Driver packaging/install pipeline:
  - Extracts embedded resources (`driver_bus.dll`, `driver_hid.dll`, `driver_hid_poll.dll`) as `.sys`.
  - Generates `winetest.inf` (`inf_text`) and catalog (`CryptCAT*`), self-signs via `SignerSign`.
  - Installs root bus device with `SetupAPI` + `UpdateDriverForPlugAndPlayDevicesW`.
- Device lifecycle/control:
  - `bus_device_start()/bus_device_stop()`, `hid_device_start_/hid_device_stop()`.
  - Custom control channel through `IOCTL_WINETEST_CREATE_DEVICE`, `...REMOVE_DEVICE`, `...HID_SET_EXPECT`, `...SEND_INPUT`, etc.
- Event/monitoring:
  - Hidden message window thread listens for `WM_DEVICECHANGE` and signals `device_added` / `device_removed`.
- HID API coverage:
  - Extensive validation of `HidD_*`, `HidP_*`, synchronous/asynchronous read/write/ioctl semantics.
  - Detailed checks for caps, button/value caps, usages, data indices, scaling, feature/input/output reports, poll frequency IOCTLs.
- Internal preparsed-data validation:
  - Reverse-engineers undocumented `HidP KDR` structure (`hidp_kdr*`) and asserts parsed layout against expected caps/nodes.
- DirectInput integration:
  - `dinput_test_create_device()` enumerates/creates DI devices by expected product GUID.
- Top-level execution: `START_TEST(hid)` runs bus tests, KDR tests, HID driver tests (report-id and polled/non-polled combinations), and multi-top-level-collection tests.

**Dependencies**
- Broad Win32 stack: SetupAPI/CFGMGR32/NewDev, SCM, CryptoAPI/Cert/SIP/Catalog signing, HID class APIs, DirectInput COM APIs.
- Test driver protocol/types from `driver_hid.h`.
- Requires elevated/system capabilities for driver install/service/start and certificate store writes.

**Integration role**
- Orchestrates end-to-end testbed: installs kernel components, provisions virtual HID devices, drives API calls, compares platform behavior (Windows vs Wine), aggregates kernel/user assertions.

**Risks / caveats**
- High environmental sensitivity:
  - Admin rights, signing policy/Secure Boot, architecture constraints (skips under WoW64), certificate store permissions.
- Potential residue if cleanup paths fail (drivers/services/files/registry keys).
- Timing-sensitive async IO and device-change sequencing; includes waits/timeouts and platform-specific exceptions.
- Contains many `todo_wine` / `broken(...)` branches, so expected outcomes differ by OS/version.

**Study notes**
- Core mental model: **bus control device** creates synthetic HID instances; **expect queue** scripts driver responses; test functions then probe Win32/HID/DirectInput semantics against those scripted responses.
- For targeted study, start with:
  1. `dinput_test_init_()` + `bus_device_start()`
  2. `hid_device_start_()` + `set_hid_expect_/send_hid_input_()`
  3. `test_hid_device()` / `test_hidp()` branches (polled vs non-polled)
  4. `test_hidp_kdr()` for undocumented preparsed-data assertions.

