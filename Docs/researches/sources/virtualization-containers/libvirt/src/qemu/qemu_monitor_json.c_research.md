# Research: sources/virtualization-containers/libvirt/src/qemu/qemu_monitor_json.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/src/qemu/qemu_monitor_json.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/qemu/qemu_monitor_json.c/chunk-3509c971ce5c-00001-of-00002_research.md` |
| 2 | 262144-292160 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/qemu/qemu_monitor_json.c/chunk-3509c971ce5c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3509c971ce5c-00001-of-00002`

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

### Chunk 2: `chunk-3509c971ce5c-00002-of-00002`

## Source Research Notes (CHUNK)
### `sources/virtualization-containers/libvirt/src/qemu/qemu_monitor_json.c` (bytes `262144-292160`)

**Purpose**
This chunk is a QMP/JSON adapter layer for libvirt’s QEMU monitor. It builds monitor commands, sends them, checks errors/reply shape, and converts JSON into libvirt structs. It covers multiple domains: block dirty bitmaps, backup/snapshot transactions, job introspection, dirty-rate measurement, VM action policy, query-stats schema/data, display reload, and block latency histogram tuning.

**Important symbols and configuration**
- Command wrappers:
  - `qemuMonitorJSONGetCurrentMachineInfo`, `qemuMonitorJSONGetJobInfo`, `qemuMonitorJSONGetCPUMigratable`, `qemuMonitorJSONQueryDirtyRate`, `qemuMonitorJSONQueryStats`, `qemuMonitorJSONSnapshotSave/Load/Delete`, `qemuMonitorJSONBlockdevSetActive`, `qemuMonitorJSONBlockLatencyHistogramSet`.
- Transaction action builders:
  - `qemuMonitorJSONTransactionBitmapAdd/Remove/Merge`, `...MergeSourceAddBitmap`, `...SnapshotBlockdev`, `...Backup`.
- Enum mappings (`VIR_ENUM_IMPL`) define string↔enum contracts with QMP:
  - `qemuMonitorTransactionBackupSyncMode`: `none|incremental|full`
  - `qemuMonitorDirtyRateStatus`: `unstarted|measuring|measured`
  - `qemuMonitorAction*` policies for `shutdown/reboot/watchdog/panic`.
- Parsing helpers:
  - `qemuMonitorJSONGetJobInfoOne`
  - `qemuMonitorJSONExtractVcpuDirtyRate`
  - `qemuMonitorJSONExtractDirtyRateInfo`
  - `qemuMonitorJSONExtractQueryStatsSchema`
  - `qemuMonitorJSONBlockLatencyHistogramBoundary`.

**Dependencies**
- Core monitor JSON helpers: `qemuMonitorJSONMakeCommand`, `qemuMonitorJSONCommand`, `qemuMonitorJSONCheckError`, `qemuMonitorJSONCheckReply`, `qemuMonitorJSONGetReply`.
- JSON API: `virJSONValue*` object/array/number/string accessors and builders.
- GLib/libvirt memory/utilities: `g_autoptr`, `g_new0`, `g_strdup`, `virHash*`, `VIR_APPEND_ELEMENT`, bitmap iteration (`virBitmapNextSetBit`).
- Error reporting via `virReportError`.

**Integration role**
- Serves as the protocol boundary between higher-level libvirt QEMU driver logic and QMP wire format.
- Converts internal data into exact QMP argument shapes, including optional keys (`S:`, `A:`, `T:` patterns).
- Normalizes QMP responses into internal structs with compatibility behavior:
  - Unknown enums mapped to `*_UNKNOWN` or `*_LAST`.
  - Some missing stats tolerated (`current-progress`/`total-progress` in job info).
  - Legacy/default behavior preserved (dirty-rate mode defaults to page sampling if absent).

**Risks and edge cases**
- Semantics are not always binary success/failure:
  - `qemuMonitorJSONGetCPUMigratable` returns `1` on `GenericError` (feature/property unavailable), which callers must treat distinctly from `-1`.
- Input contract assumptions:
  - Snapshot/disks loops assume `disks` is non-NULL and NULL-terminated.
  - Histogram boundary arrays use `> 0` sentinel termination; malformed arrays can truncate or overrun if sentinel missing.
- Compatibility fallback may mask issues:
  - Unknown enum strings are accepted and downgraded to sentinel values.
- Query stats schema storage:
  - `virHashAddEntry` by stat name can fail on duplicates; function returns `NULL` on insertion failure.
- Potential spec-sensitivity:
  - Histogram key `"boundaries-zap"` vs parameter name `boundaries_zone` depends on QMP schema correctness; worth verifying against current QEMU docs.
- Dirty-rate parsing is strict for required keys (`status`, `start-time`, `calc-time`) and conditionally strict for `dirty-rate` only when status is `measured`.

**Study notes**
- This file consistently follows a pattern: build command → send → validate reply/error → parse.
- Prefix-typed JSON argument format (`"s:"`, `"b:"`, `"i:"`, `"a:"`, `"A:"`, `"S:"`, `"P:"`, `"T:"`) is central to command construction and optionality.
- Chunk starts mid-function (`eturn -1;`), so upstream context for adjacent logic is intentionally incomplete.
