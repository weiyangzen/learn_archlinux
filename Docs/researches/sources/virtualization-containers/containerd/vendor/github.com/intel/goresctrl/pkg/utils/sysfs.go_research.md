# Research: sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/utils/sysfs.go

Source group: `group-028899-eca5cdb0891f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/utils/idset.go`

- **Purpose**
  - Defines `ID`/`IDSet` primitives for CPU/package/node-like integer identifiers.
  - Provides parsing, set operations, ordering, string conversion, and JSON encoding/decoding.

- **Important symbols/config**
  - `type ID = int`, `type IDSet map[ID]struct{}`.
  - Constants: `Unknown` (`-1`), `maxID` (`(1<<24)-1`) used by string parser bounds checks.
  - Constructors/parsers: `NewIDSet`, `NewIDSetFromIntSlice`, `NewIDSetFromString` (`"0,61-63,2"` syntax).
  - Utilities: `Add`, `Del`, `Has`, `Members`, `SortedMembers`, `String`, `StringWithSeparator`, `Clone`.
  - JSON hooks: `MarshalJSON` serializes as comma string; `UnmarshalJSON` parses comma-separated integers.

- **Dependencies**
  - Stdlib only: `encoding/json`, `fmt`, `sort`, `strconv`, `strings`.

- **Integration role**
  - Core shared type for topology/resource selector handling in goresctrl codepaths.
  - Stable textual form for config interchange and logs.

- **Risks / edge cases**
  - `UnmarshalJSON` does **not** accept range syntax (`"1-3"`), unlike `NewIDSetFromString`; format mismatch risk.
  - `UnmarshalJSON` has no min/max validation; accepts negatives/very large values.
  - `NewIDSetFromString` can allocate/iterate huge ranges up to ~16M IDs.
  - `StringWithSeparator` ignores extra separator args silently.

- **Study notes**
  - Semantics are set-based (deduped, unordered internally, sorted only on output).
  - Nil-set behavior is defensive (`Has` false, `Members` empty slice).

---

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/utils/json.go`

- **Purpose**
  - Pretty-dumps a JSON-compatible struct for humans.

- **Important symbols/config**
  - `DumpJSON(r interface{}) string`: uses YAML marshaling for readable output; on failure returns formatted sentinel error text.

- **Dependencies**
  - `sigs.k8s.io/yaml` plus `fmt`.

- **Integration role**
  - Debug/diagnostics helper to print internal structs/config state.

- **Risks / edge cases**
  - Function name says JSON, output is YAML-formatted representation.
  - Error string is embedded in-band (no error return), so callers may treat failure text as normal output.

- **Study notes**
  - Useful for logs/CLI output, not strict machine JSON output.

---

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/utils/msr.go`

- **Purpose**
  - Reads a CPU Model-Specific Register (MSR) value from `/dev/cpu/<id>/msr`.

- **Important symbols/config**
  - `ReadMSR(cpu ID, msr int64) (uint64, error)`.
  - Uses `goresctrlpath.Path("dev/cpu", "<cpu>", "msr")` to construct target path.
  - Seeks to MSR offset, reads 8 bytes, decodes little-endian `uint64`.

- **Dependencies**
  - Stdlib: `os`, `fmt`, `encoding/binary`.
  - Internal path abstraction: `github.com/intel/goresctrl/pkg/path`.

- **Integration role**
  - Low-level hardware introspection utility likely used by RDT/CPU tuning logic.

- **Risks / edge cases**
  - Uses `file.Read(data)` once; short-read handling is missing (`io.ReadFull` would be stricter).
  - Requires kernel/device support and read permissions on MSR device.
  - No validation of `msr` offset range/alignment.

- **Study notes**
  - Path builder abstraction suggests testability/container-path remapping across the package.

---

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/utils/sort.go`

- **Purpose**
  - Small compatibility helper for sorting `[]uint64`.

- **Important symbols/config**
  - `SortUint64s(a []uint64)`.
  - `type Uint64Slice []uint64` implementing `sort.Interface` (`Len`, `Less`, `Swap`).

- **Dependencies**
  - Stdlib `sort`.

- **Integration role**
  - Shared deterministic ordering helper where numeric uint64 lists must be stable.

- **Risks / edge cases**
  - Functionality is straightforward; mostly redundant with modern `sort.Slice` patterns.
  - Typo in comment (`implmenents`) is cosmetic only.

- **Study notes**
  - Likely retained for style consistency or older-Go compatibility history.

---

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/utils/sysfs.go`

- **Purpose**
  - Reads/writes CPU frequency and Intel uncore frequency controls via sysfs.

- **Important symbols/config**
  - Base paths:
    - `SysfsCpuBasepath = "sys/devices/system/cpu"`
    - `SysfsUncoreBasepath = "sys/devices/system/cpu/intel_uncore_frequency"`
  - CPU scaling APIs: `SetCPUScalingGovernor`, `SetCPUScalingMinFreq`, `SetCPUScalingMaxFreq`, batch variants, `GetCPUFreqValue`.
  - Uncore APIs: `UncoreFreqAvailable`, `SetUncoreMinFreq`, `SetUncoreMaxFreq`.
  - Internal helpers:
    - `cpuFreqPath`, `uncoreFreqPath` (package/die naming: `package_%02d_die_%02d`)
    - `setUncoreFreqValue` clamps requested value to hardware initial min/max.
    - file helpers: `writeFileInt`, `writeFileStr`, `readFileInt`.

- **Dependencies**
  - Stdlib: `os`, `fmt`, `strconv`, `strings`.
  - Internal path abstraction: `github.com/intel/goresctrl/pkg/path`.

- **Integration role**
  - Operational control plane for runtime power/performance tuning in goresctrl-consuming components.

- **Risks / edge cases**
  - Requires write permissions/capabilities; failures propagate directly.
  - Batch setters stop at first error; partial application possible, no rollback.
  - Writes use mode `0644`; behavior depends on existing sysfs node semantics.
  - `readFileInt` parses into 32-bit range (`ParseInt(..., 32)`), potentially narrow if future sysfs values exceed int32.
  - No explicit synchronization; concurrent writers may race externally.

- **Study notes**
  - Uncore setter’s clamp behavior is safety-focused and prevents out-of-range writes without rejecting caller input.

