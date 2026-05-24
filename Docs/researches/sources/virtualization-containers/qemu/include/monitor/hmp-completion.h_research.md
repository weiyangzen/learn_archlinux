# Research: sources/virtualization-containers/qemu/include/monitor/hmp-completion.h

Source group: `group-036442-5083234fad79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/monitor/hmp-completion.h`

- **Purpose**: Declares HMP (Human Monitor Protocol) tab-completion handlers used by QEMU’s readline-based monitor UI.
- **Important symbols/config**: `*_completion(ReadLineState *rs, int nb_args, const char *str)` for object/device/netdev/chardev/migration/trace/watchdog/savevm/loadvm-related commands.
- **Dependencies**: `qemu/readline.h` (`ReadLineState`).
- **Integration role**: Bridges command parser state (`nb_args`, current token `str`) to domain-specific completion sources, improving interactive monitor usability.
- **Risks**: Completion functions are tightly coupled to command syntax; command argument changes can silently stale completion behavior if not updated together.
- **Study notes**: Good mapping point for “which HMP commands are interactive-first”; compare with command registration tables and corresponding `hmp_*` handlers in implementation files.

### `sources/virtualization-containers/qemu/include/monitor/hmp.h`

- **Purpose**: Main public declaration surface for HMP command handlers and helper APIs.
- **Important symbols/config**:
  - `HMP_STUB(cmd)`: assertion-based placeholder for unimplemented handlers.
  - `struct MonitorDef`: metadata + callback pattern for exposing monitor-readable values.
  - Core helpers: `mon_get_cpu_env()`, `mon_get_cpu()`, `hmp_handle_error()`, `hmp_split_at_comma()`.
  - Large set of `hmp_*` command entry points (`info`, migration, device/qom/chardev/netdev, tracing, debug, memory/CPU introspection, etc.).
  - Feature-gated APIs: `#ifdef CONFIG_VNC` around VNC-specific change path.
- **Dependencies**: `qemu/readline.h`, `qapi/qapi-types-common.h`, `monitor/monitor.h`; relies on QAPI types (`QDict`, `Error`, `strList`, etc.).
- **Integration role**: Contract between HMP command dispatch/registration and concrete command implementations; effectively the central HMP command ABI inside QEMU.
- **Risks**: Very broad surface area increases drift risk between declarations, command docs, and implementation behavior; compile-time feature flags can create behavior skew across builds.
- **Study notes**: Use as command inventory; then trace each `hmp_*` to its implementation and linked QMP command to understand HMP-to-QMP translation patterns.

### `sources/virtualization-containers/qemu/include/monitor/monitor.h`

- **Purpose**: Core monitor subsystem API for initialization, lifecycle, I/O, FD passing, command input, and HMP registration.
- **Important symbols/config**:
  - `QMP_REQ_QUEUE_LEN_MAX 8`: explicit queue bound for QMP requests.
  - Current monitor context: `monitor_cur()`, `monitor_set_cur()`, `monitor_cur_is_qmp()`.
  - Init paths: `monitor_init_qmp()`, `monitor_init_hmp()`, `monitor_init_opts()`, `monitor_cleanup()`.
  - Output APIs: `monitor_puts/printf/flush` (+ locked variants).
  - FD APIs: `monitor_get_fd()`, `monitor_fd_param()`, fdset helpers.
  - HMP hooks: `monitor_register_hmp()`, `monitor_register_hmp_info_hrt()`.
- **Dependencies**: block layer (`block/block.h`), QAPI misc types, readline, memory addressing (`exec/hwaddr.h`), coroutine and chardev-related monitor internals.
- **Integration role**: Central boundary between monitor frontends (HMP/QMP/chardev) and backend subsystems (device/model control, migration, memory, fd passing).
- **Risks**: Concurrency/locking hazards around current-monitor context and locked I/O APIs; queue-size constant may become bottleneck under heavy QMP clients.
- **Study notes**: Start here to understand monitor bootstrapping and runtime ownership model; then inspect call graph of `monitor_init*` and fdset handling for resource-lifecycle correctness.

### `sources/virtualization-containers/qemu/include/monitor/qdev.h`

- **Purpose**: Monitor-facing declarations for qdev/device-management commands and helper functions.
- **Important symbols/config**:
  - HMP introspection commands: `hmp_info_qtree()`, `hmp_info_qdm()`.
  - QMP entry: `qmp_device_add(QDict*, QObject**, Error**)`.
  - Device creation helpers: `qdev_device_add*()`, default bus resolver `qdev_find_default_bus()`.
  - `qdev_set_id()` has detailed ownership/lifecycle contract (unrealized/unparented/no id preconditions; generated name vs explicit id semantics).
- **Dependencies**: `hw/core/qdev.h`, plus monitor/QAPI types via included declarations.
- **Integration role**: Connects monitor command inputs to QOM/qdev instantiation and bus attachment logic.
- **Risks**: ID/path uniqueness and ownership semantics are easy to misuse; violating `qdev_set_id()` preconditions can cause subtle runtime errors in hotplug flows.
- **Study notes**: The `qdev_set_id()` docblock is high-value; verify implementations enforce each precondition and error path consistently.

### `sources/virtualization-containers/qemu/include/monitor/qmp-helpers.h`

- **Purpose**: Declares helper functions for QMP “add client” style operations across display/char backends.
- **Important symbols/config**:
  - `qmp_add_client_spice()`, `qmp_add_client_char()`.
  - Optional backends behind feature flags: `CONFIG_VNC`, `CONFIG_DBUS_DISPLAY`.
  - Shared parameter pattern: fd + auth/tls option presence flags + `Error **errp`.
- **Dependencies**: QMP error handling/types (not shown in snippet includes), compile-time display backend configs.
- **Integration role**: Normalizes backend-specific client-add behavior behind a consistent command helper interface.
- **Risks**:
  - Header guard appears incomplete in snippet: `#ifndef MONITOR_QMP_HELPERS_H` is present, but no visible `#define MONITOR_QMP_HELPERS_H`; if truly missing in source, multiple-inclusion protection is broken.
  - Boolean “has_* + value” pairs are easy to mishandle if callers don’t mirror QAPI optional-field semantics exactly.
- **Study notes**: Confirm full file for guard correctness; then compare helper implementations for consistent validation/auth/tls behavior across SPICE/VNC/DBus/char paths.

