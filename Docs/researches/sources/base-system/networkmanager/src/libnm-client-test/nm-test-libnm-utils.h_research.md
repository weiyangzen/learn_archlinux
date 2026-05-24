# Research: sources/base-system/networkmanager/src/libnm-client-test/nm-test-libnm-utils.h

Source group: `group-004008-5bba0b1ae400`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/libnm-client-test/README.md`

### Purpose
- Defines `libnm-client-test` as a **test-only static helper library** for libnm unit tests, mainly D-Bus test helpers.
- Explicitly states it is not intended for production/non-test usage.

### Important Symbols / Configuration
- No code symbols; key policy is linkage/use:
- Unit tests should not dynamically link to libnm, but can statically link relevant libnm parts and still use this helper.

### Dependencies
- Conceptual dependency on libnm test environment and D-Bus-based test scaffolding.

### Integration Role
- Documents architectural intent: isolate test harness utilities from runtime library behavior.

### Risks
- Misuse in non-test code if consumers ignore the boundary documented here.
- Potential confusion around static vs dynamic linking constraints without build-system context.

### Study Notes
- Treat this as a contract document for test architecture, not implementation details.


## FILE: `sources/base-system/networkmanager/src/libnm-client-test/meson.build`

### Purpose
- Builds `nm-client-test` as a static library from `nm-test-utils-impl.c`.

### Important Symbols / Configuration
- Target: `static_library('nm-client-test', ...)`
- Source: `nm-test-utils-impl.c`
- Includes:
- `libnm_core_public_inc`
- `libnm_client_public_inc`
- `src_inc`
- `top_inc`
- Dependencies:
- `libnm_core_public_dep`
- `libnm_client_public_dep`
- `glib_dep`

### Dependencies
- Tightly coupled to libnm core/client public headers and GLib/GIO.

### Integration Role
- Produces reusable helper object code for multiple unit tests without runtime shared-library coupling.

### Risks
- Include/dependency drift if libnm public APIs change.
- Static linkage can hide ABI/runtime issues that dynamic linkage would expose.

### Study Notes
- Useful entry point for tracing what test utilities are intentionally exported to unit tests.


## FILE: `sources/base-system/networkmanager/src/libnm-client-test/nm-test-libnm-utils.h`

### Purpose
- Public test-helper header exposing service lifecycle helpers, device/connection DBus operations, and object-construction helpers for libnm tests.

### Important Symbols / Configuration
- `NMTstcServiceInfo`: holds `GDBusConnection`, `GDBusProxy`, service `pid`, `keepalive_fd`.
- Service lifecycle:
- `nmtstc_service_init`
- `nmtstc_service_cleanup`
- `nmtstc_service_available`
- Cleanup helpers/macros:
- `_nmtstc_auto_service_cleanup`
- `nmtstc_auto_service_cleanup`
- `NMTSTC_SERVICE_INFO_SETUP(sinfo)` (setup + skip path)
- Device helpers:
- `nmtstc_service_add_device`
- `nmtstc_service_add_wired_device`
- Connection helpers:
- `nmtstc_service_add_connection(_variant)`
- `nmtstc_service_update_connection(_variant)`
- Object creation:
- `nmtstc_context_object_new_valist`
- `nmtstc_context_object_new`
- Inline convenience: `nmtstc_client_new(...)`

### Dependencies
- `NetworkManager.h` types (`NMClient`, `NMDevice`, `NMConnection`).
- GLib/GIO (`GDBus*`, `GVariant`, `GType`, varargs).
- Test utilities from `libnm-glib-aux/nm-test-utils.h`.

### Integration Role
- Stable test-facing API layered over implementation in `nm-test-utils-impl.c`.
- Encapsulates starting/stopping fake NM service and synchronizing test operations with libnm client events.

### Risks
- Macro `NMTSTC_SERVICE_INFO_SETUP` returns from caller on unavailable service; easy to misuse in non-`void` functions.
- API assumes GLib main-context semantics; misuse can lead to hangs/asserts in async-heavy tests.

### Study Notes
- This header is the canonical map of helper capabilities; follow each function in the `.c` for timing and assertion behavior.


## FILE: `sources/base-system/networkmanager/src/libnm-client-test/nm-test-utils-impl.c`

### Purpose
- Implements test harness around a stub NetworkManager DBus service and utilities for deterministic-ish libnm object creation across sync/async/main-loop scenarios.

### Important Symbols / Configuration
- `NMTSTC_NM_SERVICE`: path to `tools/test-networkmanager-service.py`.
- Service startup checks:
- `name_exists(...)` uses DBus `GetNameOwner`.
- `ServiceInitWaitData`, `_service_init_wait_probe_name`, `_service_init_wait_child_wait`.
- `nmtstc_service_init`:
- Spawns python stub via `g_spawn_async_with_pipes`.
- Uses keepalive stdin pipe so service dies if test crashes.
- Waits up to 30s for bus-name appearance; handles exit code `77` as skip condition.
- Creates proxy to `org.freedesktop.NetworkManager.LibnmGlibTest`.
- `nmtstc_service_cleanup`:
- Closes keepalive FD, SIGTERM/SIGKILL child with timeout, waits until DBus name disappears.
- Device helpers:
- `add_device_common`, `call_add_device`, `call_add_wired_device`, `device_added_cb`.
- Waits for `NM_CLIENT_DEVICE_ADDED` signal and validates path/interface.
- Connection helpers:
- `nmtstc_service_add/update_connection(_variant)` using DBus methods `AddConnection` / `UpdateConnection`.
- Context object creation:
- `_context_object_new_do`, `_context_object_new_inside_loop`, `nmtstc_context_object_new_valist`.
- Randomized sync/async creation paths (`nmtst_get_rand_bool/uint32`) to stress semantic equivalence and context-iteration behavior.

### Dependencies
- Internal libnm headers (`nm-default-libnm.h`, dbus compat).
- GLib/GIO main loop, async init APIs, DBus calls/proxies.
- POSIX process control (`waitpid`, `kill`, signals, `errno`).
- External test stub script + python runtime via `TEST_NM_PYTHON`.

### Integration Role
- Core test orchestration layer used by unit tests to:
- bootstrap fake NM environment,
- inject devices/connections via DBus,
- validate libnm client state propagation,
- exercise constructor behavior under differing context/async conditions.

### Risks
- Time-sensitive behavior: fixed timeouts (3s DBus calls, 5s device wait, 30s startup) may cause flaky tests under load/CI variance.
- Heavy use of `g_assert`/`g_error` aborts immediately; poor recovery but intentional for tests.
- Randomized constructor path selection can complicate reproducibility if seeds are not controlled.
- Dependency on python stub and PyGObject availability; absence triggers skip path (exit 77).

### Study Notes
- High-value read order:
1. `nmtstc_service_init/cleanup` for lifecycle guarantees.
2. `add_device_common` for event synchronization pattern.
3. `nmtstc_context_object_new_valist` for main-context/async invariants being tested.
- Pay attention to assertions around type signatures (`a{sa{sv}}`, object paths) to understand expected DBus contracts.

