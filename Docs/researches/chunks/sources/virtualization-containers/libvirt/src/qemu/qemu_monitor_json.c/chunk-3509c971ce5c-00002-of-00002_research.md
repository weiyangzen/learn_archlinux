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
