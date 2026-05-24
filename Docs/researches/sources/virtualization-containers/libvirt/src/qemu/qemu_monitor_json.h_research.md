# Research: sources/virtualization-containers/libvirt/src/qemu/qemu_monitor_json.h

Source group: `group-029633-9e0f4c0b3b58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_monitor.c`

- **Purpose:** Core runtime implementation of libvirt’s QEMU monitor layer: open/close monitor socket, async I/O loop integration (GLib `GSource`), command send/wait lifecycle, event emission, and high-level monitor operations (CPU, memory, block, migration, security, stats, device hotplug, etc.).
- **Key symbols/configuration:** `QEMU_MONITOR_MAX_RESPONSE` (10MB reply cap), `QEMU_CHECK_MONITOR*` guard macros, `qemuMonitor` object lifecycle (`qemuMonitorOpen*`, `qemuMonitorClose`, `qemuMonitorDispose`), I/O path (`qemuMonitorIORead/Write/Process`, `qemuMonitorIO`), watch management (`qemuMonitorRegister/Unregister/UpdateWatch`), callback unlock wrapper `QEMU_MONITOR_CALLBACK`.
- **Important behavior:** Almost all public monitor operations are thin wrappers that validate monitor state then delegate to `qemuMonitorJSON*` functions; this file owns synchronization/error propagation and callback sequencing, while JSON backend owns QMP payload/parse details.
- **Dependencies:** Strongly coupled to `qemu_monitor_json.*` (protocol operations), `qemu_monitor_priv.h` (internal structs), libvirt core infra (`virObject`, `virCond`, `virError`, `virJSON`, `virBitmap`), and GLib socket/main-loop APIs.
- **Integration role:** Acts as the “control-plane gateway” between domain driver logic (`qemu_domain*`) and QEMU QMP/HMP transport; translates monitor events into domain callbacks and mediates command serialization (`mon->msg`) across threads.
- **Risks/edge cases:** Locking is subtle (callback unlock/relock, event processing may mutate `mon->msg`), error state is sticky (`lastError` short-circuits future sends), EOF/hangup handling can race with in-flight waiters, balloon/QOM path discovery is lazy and failure-prone on older/incompatible device models, hotplug CPU mapping falls back heuristically if modern mapping fails.
- **Study notes:** Read in this order for comprehension: object open/close lifecycle -> I/O loop and `mon->msg` wait/notify contract -> callback emission model -> representative wrapper families (migration/block/cpu) to see delegation pattern -> specialized logic blocks (TDX shutdown fake reboot handling, CPU hotplug stitching, query-stats extraction helpers).

## FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_monitor.h`

- **Purpose:** Public/internal API contract for monitor operations plus shared types used by higher QEMU driver code and JSON monitor backend.
- **Key symbols/configuration:** Opaque `qemuMonitor`, callback vtable `qemuMonitorCallbacks`, many enums (`qemuMonitorJobStatus`, `qemuMonitorMigrationStatus`, `qemuMonitorVMStatus`, watchdog/panic actions, query-stats enums), and data structs for CPU topology/hotplug, block stats, migration stats, SEV info, job info, device/memory events.
- **API shape:** High breadth, mostly command-style functions (`qemuMonitor*`) returning `0/-1` (plus some tri-state semantics like `-2` or `0/1/-1`), with explicit ownership notes (consumed `virJSONValue **`, free helpers, `G_DEFINE_AUTOPTR_CLEANUP_FUNC`).
- **Dependencies:** Includes domain config/types (`domain_conf.h`), CPU layer (`cpu/cpu.h`), JSON/value infra (`virjson.h`), bitmaps/netdev/security capability structs.
- **Integration role:** Defines stable interface that `qemu_monitor.c` implements and other QEMU driver subsystems consume; also defines event payload ABI for domain event handling.
- **Risks/edge cases:** Large surface area means semantic inconsistency risk (different return conventions and ownership rules); callers must respect nullable vs nonnull attributes and free APIs precisely to avoid leaks/use-after-free.
- **Study notes:** Focus on struct ownership conventions and enum/string conversion pairing (`VIR_ENUM_DECL` in header + `VIR_ENUM_IMPL` in `.c`), since many runtime decisions map directly from these enums/fields.

## FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_monitor_json.h`

- **Purpose:** Declares JSON/QMP backend operations used by `qemu_monitor.c`; this is the protocol-specific execution/parsing layer.
- **Key symbols/configuration:** `qemuMonitorJSONIOProcess*` for reply/event stream parsing, broad `qemuMonitorJSON*` command set mirroring monitor API, plus helper APIs for QOM/object property access, list-path queries, transaction bitmap builders, and stats/schema queries.
- **Design pattern:** Separation of concerns: transport/state/locking in `qemu_monitor.c`, wire-command serialization and response parsing in JSON backend; many functions consume mutable JSON objects (`virJSONValue **`) for in-place transfer of ownership.
- **Dependencies:** Relies on monitor core types from `qemu_monitor.h`, CPU/security capability types, and libvirt JSON/object abstractions.
- **Integration role:** Backend implementation contract enabling monitor frontend to stay protocol-agnostic except for choosing JSON path.
- **Risks/edge cases:** Parser and schema drift sensitivity (QMP field changes can break higher-level assumptions); many APIs expect strict argument non-nullness and caller-managed lifetimes, increasing misuse risk.
- **Study notes:** Compare function names one-to-one with `qemuMonitor*` wrappers in `.c` to quickly map where behavior is wrapper-only vs backend-defined.

## FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_monitor_priv.h`

- **Purpose:** Private internal definitions for monitor message/instance state, intentionally restricted to `qemu_monitor.c` and tests.
- **Key symbols/configuration:** `_qemuMonitorMessage` (`txFD`, tx buffer offsets, `rxObject`, `finished`) and `_qemuMonitor` state (fd/socket/watch, lock/cond, pending message pointer, read buffer, sticky `lastError`, EOF flag, callback context, balloon/QOM cached path, blockjob/query flags).
- **Encapsulation:** Compile-time include guard (`LIBVIRT_QEMU_MONITOR_PRIV_H_ALLOW`) enforces layering and prevents broad coupling to internal fields.
- **Dependencies:** Requires GLib socket/main-context types and public monitor types/callback typedefs.
- **Integration role:** Defines synchronization and state contract used by I/O loop, command waiter signaling, and lifecycle cleanup in `qemu_monitor.c`.
- **Risks/edge cases:** Internal state correctness is concurrency-critical (`msg`, `watch`, `lastError`, `goteof`); accidental external inclusion or direct mutation would be high-risk, hence strict header gate.
- **Study notes:** Understand this file before debugging monitor deadlocks or stuck commands; `msg->finished` + `notify` + watch re-registration is the core progress mechanism.

