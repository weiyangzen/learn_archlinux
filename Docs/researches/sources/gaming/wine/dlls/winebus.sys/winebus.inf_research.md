# Research: sources/gaming/wine/dlls/winebus.sys/winebus.inf

Source group: `group-019723-0cb7228bd0c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/winebus.sys/unixlib.c`

**Purpose**
- Implements the Unix-side call surface for `winebus.sys`: bus backend entrypoints, virtual HID mouse/keyboard creation, device lifetime management, and bus event queue handling.

**Important symbols / configuration**
- Virtual devices: `mouse_device_create()`, `keyboard_device_create()`, `mouse_vtbl`, `keyboard_vtbl`, and static `device_desc` templates.
- Core lifetime helpers: `raw_device_create()`, `unix_device_incref()`, `unix_device_decref()`, `unix_device_remove()`, `unix_device_start()`.
- HID/report bridging: `unix_device_get_report_descriptor()`, `unix_device_set_output_report()`, `unix_device_get_feature_report()`, `unix_device_set_feature_report()`.
- Unix call dispatch table: `__wine_unix_call_funcs[]`, with `C_ASSERT(ARRAYSIZE(...) == unix_funcs_count)` enforcing ABI/order alignment.
- Event queue API: `bus_event_queue_device_created()`, `bus_event_queue_device_removed()`, `bus_event_queue_input_report()`, `bus_event_queue_pop()`, `bus_event_queue_destroy()`, `bus_event_cleanup()`.

**Dependencies**
- Wine/NT types and synchronization: `NTSTATUS`, `InterlockedIncrement/Decrement`, `IO_STATUS_BLOCK`.
- HID constants/types: `hidtypes.h` (`USAGE`, usage pages/usages).
- Internal bus/device infrastructure from `unix_private.h` (e.g., `unix_device`, vtbl shape, `hid_device_*` helpers, `sdl_*`, `udev_*`, `iohid_*` symbols).
- Wine list utilities for queueing (`wine/list.h`).

**Integration role**
- Acts as the Unix implementation layer callable from the PE side via Wine unixlib function index dispatch.
- Provides fallback/virtual HID endpoints (mouse/keyboard) and normalizes backend-originated events into `bus_event` records consumed by higher layers.

**Risks / edge cases**
- `mouse_device_create()` / `keyboard_device_create()` return early on descriptor build failure without explicit cleanup; relies on `hid_device_*` internals to avoid leaks.
- `bus_event_queue_input_report()` computes allocation size with `offsetof(...buffer[length])`; malformed/large `length` could stress allocation/overflow boundaries if upstream validation is weak.
- `bus_event_queue_pop()` copies variable-sized event payload; correctness depends on caller providing sufficiently sized destination for input reports.
- Virtual mouse/keyboard implementations mostly return `STATUS_NOT_SUPPORTED` for haptics/FF; behavior is intentionally minimal but feature-limited.

**Study notes**
- Validate vtbl contract in `unix_private.h` to confirm which callbacks are expected to be `void` vs status-returning.
- Trace producer/consumer of `bus_event` to verify memory-size expectations for variable-length report events.
- Check enum ordering against `unixlib.h` whenever adding/removing unixlib entrypoints.

---

### FILE: `sources/gaming/wine/dlls/winebus.sys/unixlib.h`

**Purpose**
- Defines shared Unix/driver interface types and function indices for `winebus.sys` unixlib boundary.

**Important symbols / configuration**
- Device metadata: `struct device_desc` (VID/PID/version/input/uid/bus type, gamepad/hidraw flags, wide-string identity fields).
- Runtime options: `struct device_options`, `struct bus_options` (`disable_*`, controller mapping toggles/lists).
- Event model: `enum bus_event_type`, `struct bus_event` (device created/removed/input report union).
- Call parameter structs: `device_create_params`, `device_remove_params`, `device_start_params`, `device_descriptor_params`, `device_report_params`.
- ABI index contract: `enum unix_funcs` (`sdl_*`, `udev_*`, `iohid_*`, virtual create calls, device operations).
- Helpers: `debugstr_device_desc()`, and controller classifiers `is_xbox_gamepad()`, `is_dualshock4_gamepad()`, `is_dualsense_gamepad()`.

**Dependencies**
- HID/DDK headers: `hidclass.h`, `hidpi.h`, `hidusage.h`.
- Wine debug/list infra for logging and linked-list based options management.

**Integration role**
- Serves as the canonical schema/API contract between Unix backend code and the winebus driver side.
- Inline controller-detection helpers likely drive mapping/policy decisions across bus backends.

**Risks / edge cases**
- `enum unix_funcs` ordering is ABI-sensitive; mismatch with `__wine_unix_call_funcs[]` breaks call routing.
- Static VID/PID allowlists for controller detection can go stale as new hardware revisions appear.
- `bus_event.input_report.buffer[1]` implies flexible payload handling discipline; misuse can cause size bugs.

**Study notes**
- When extending bus calls, update both enum and dispatch table atomically.
- Review where `bus_options` is populated to understand precedence of disable flags and mapping rules.

---

### FILE: `sources/gaming/wine/dlls/winebus.sys/winebus.inf`

**Purpose**
- INF metadata for registering/installing the Wine HID bus driver service.

**Important symbols / configuration**
- Class: `System` with standard system class GUID.
- Hardware ID binding: `root\winebus`.
- Service registration: `AddService = winebus`.
- Service config: binary `%12%\winebus.sys`, `LoadOrderGroup="WinePlugPlay"`, `ServiceType=1` (kernel driver), `StartType=3` (demand start), `ErrorControl=1`.

**Dependencies**
- Depends on Windows-style INF installation pipeline and service control registration semantics.

**Integration role**
- Declares how `winebus.sys` is exposed to Plug and Play / SCM layers in Wine’s driver model.

**Risks / edge cases**
- Root-enumerated device and demand-start behavior mean startup depends on enumeration/activation flow elsewhere.
- Any mismatch between INF service name/path and built driver artifact breaks driver load.

**Study notes**
- Cross-check `LoadOrderGroup` usage with other Wine drivers to understand init sequencing expectations.

---

### FILE: `sources/gaming/wine/dlls/winebus.sys/winebus.rc`

**Purpose**
- Resource script embedding `winebus.inf` into the module as a data resource.

**Important symbols / configuration**
- `1 WINE_DATA_FILE winebus.inf`
- Build dependency hint: `/* @makedep: winebus.inf */`

**Dependencies**
- Wine resource build tooling (`WINE_DATA_FILE`) and RC compilation path.

**Integration role**
- Ensures INF is packaged with the driver binary/resources for install/discovery workflows.

**Risks / edge cases**
- If INF filename/path changes without updating this resource, packaging/install metadata can silently drift.

**Study notes**
- Keep RC and INF synchronized during renames or service metadata changes.

