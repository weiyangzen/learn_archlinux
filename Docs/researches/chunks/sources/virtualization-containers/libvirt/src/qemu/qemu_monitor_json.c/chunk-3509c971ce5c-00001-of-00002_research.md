## `sources/virtualization-containers/libvirt/src/qemu/qemu_monitor_json.c` (chunk 1/2)

### Purpose
This file is the libvirt QMP/JSON monitor implementation for QEMU. It handles:
- Monitor I/O framing/parsing (`\r\n` line protocol, JSON decode, event vs reply routing).
- QMP command construction, send/receive, and error normalization.
- Event dispatch from QEMU async events to libvirt monitor emitters.
- A large surface of monitor operations: VM lifecycle, migration, block layer, CPU/model probing, memory/device stats, QOM property access, security capability queries (SEV/SGX/GIC), IOThreads, chardev/netdev/object management, etc.

### Important Symbols and Configuration
- `LINE_ENDING "\r\n"`: framing assumption for monitor stream parsing.
- `eventHandlers[]` + `bsearch` + `qemuMonitorEventCompare`: event dispatch table; must stay sorted.
- `qemuMonitorJSONValidateEventHandlers()`: test helper to verify sort order.
- Core I/O path:
  - `qemuMonitorJSONIOProcess()` / `qemuMonitorJSONIOProcessLine()`
  - `qemuMonitorJSONIOProcessEvent()`
  - `qemuMonitorJSONCommandWithFd()` / `qemuMonitorJSONCommand()`
- Reply/error helpers:
  - `qemuMonitorJSONCheckErrorFull()`, `qemuMonitorJSONCheckError()`
  - `qemuMonitorJSONGetReply()`, `qemuMonitorJSONHasError()`
- Command builders:
  - `qemuMonitorJSONMakeCommandInternal()` / variadic `qemuMonitorJSONMakeCommand()`
  - `qemuMonitorJSONTransactionAdd()` for transaction action arrays.
- Enum maps via `VIR_ENUM_IMPL` for string↔enum conversion (watchdog, IO errors, graphics family, block IO status, SEV type, etc.).

### Dependencies
- Internal libvirt layers: `qemu_monitor_*`, `virjson`, `virerror`, `viralloc`, `virstring`, `virenum`, `qemu_alias`, CPU helpers.
- GLib memory helpers and containers (`g_autoptr`, `g_autofree`, `GHashTable`, string utils).
- QMP schema/command behavior from QEMU; many functions are schema-sensitive and version/capability-aware.

### Integration Role
This file is the translation boundary between libvirt domain/QEMU driver logic and raw QMP:
- Upstream: receives high-level requests from qemu driver subsystems.
- Downstream: emits QMP JSON commands and parses replies/events.
- Fan-out: converts parsed monitor data into libvirt internal structs and emits driver events (`qemuMonitorEmit*`) consumed by higher lifecycle, migration, block-job, and device-management flows.

### Risks and Edge Cases
- Event handler ordering is correctness-critical because `bsearch` requires sorted `eventHandlers[]`.
- Heavy reliance on optional/variant QMP fields across QEMU versions; many paths degrade gracefully, but behavior can become partial/silent (frequent `ignore_value`, soft-fail returns like `-2` or `0` for unsupported features).
- Unit conversions are frequent (bytes vs KiB, Mbps vs Bps); easy regression surface.
- Many commands are thin wrappers; error-class handling is sometimes specialized (`DeviceNotActive`, `CommandNotFound`, `GenericError`) and sometimes generic, so consistency matters.
- Data-shape assumptions are strict in parsers (array/object/type checks); malformed replies become internal errors quickly.
- Chunk ends mid-function (`qemuMonitorJSONExtractCurrentMachineInfo`), so full behavior of tail section is not visible here.

### Study Notes
- Trace canonical flow first: `MakeCommand -> CommandWithFd -> CheckError/GetReply`.
- Map async event coverage by scanning `eventHandlers[]` and corresponding `qemuMonitorJSONHandle*` methods.
- For feature work, copy existing command wrapper patterns to keep error semantics consistent.
- For compatibility debugging, focus on helpers that intentionally soft-fail (`HasError` class checks, fallback paths for missing fields/commands).
- Block/migration/CPU-model areas are high-complexity hotspots with many version-dependent branches.
