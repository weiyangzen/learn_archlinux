# Research: sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fscommon/utils.go

Source group: `group-037117-7e81e51b9caa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fscommon/rdma.go`

- **Purpose**: Implements RDMA cgroup file parsing, stats collection, and limit writing for `runc` via shared `fscommon` helpers.
- **Important symbols/config**:
  - `parseRdmaKV(raw, entry)`: parses `hca_handle=<n|max>` / `hca_object=<n|max>` into `cgroups.RdmaEntry`; maps `"max"` to `math.MaxUint32`.
  - `readRdmaEntries(dir, file)`: reads `rdma.current` / `rdma.max`, expects line shape like `mlx4_0 hca_handle=2 hca_object=2000`.
  - `RdmaGetStats(path, stats)`: fills `stats.RdmaStats` with current and max entries; tolerates missing `rdma.current` (`os.ErrNotExist`).
  - `createCmdString(device, limits)`: serializes one device limit line.
  - `RdmaSet(path, r)`: writes per-device limits to `rdma.max`.
- **Dependencies**:
  - `github.com/opencontainers/cgroups` types/APIs (`RdmaEntry`, `Stats`, `Resources`, `OpenFile`, `WriteFile`).
  - `golang.org/x/sys/unix` for open flags.
  - stdlib parsing/scanning (`bufio`, `strconv`, `strings`, `errors`, `os`, `math`).
- **Integration role**:
  - Acts as the RDMA-specific adapter between kernel cgroup RDMA files and higher-level cgroups stats/resources objects used by runtime control paths.
- **Risks / edge behavior**:
  - `readRdmaEntries` silently skips malformed KV pairs (`continue`), potentially hiding partial parse failures.
  - Unknown keys in `parseRdmaKV` are ignored (no error), which may mask kernel/output format changes.
  - If `len(rdma.current) != len(rdma.max)`, `RdmaGetStats` returns nil without stats update (device hot-remove race handling, but can suppress visibility).
  - `strings.SplitN(..., " ", 4)` with strict `len(parts)==3` may skip lines with unexpected spacing/extra tokens.
- **Study notes**:
  - RDMA limits are enforced by writing lines to `rdma.max`; stats read path intentionally best-effort under device churn.
  - `"max"` semantics differ by type width (`uint32` here vs broader helpers using `uint64` in `utils.go`).

---

### `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fscommon/utils.go`

- **Purpose**: Shared parsing and cgroup-file read helpers, with consistent error wrapping and compatibility handling for kernel oddities.
- **Important symbols/config**:
  - Deprecated aliases: `OpenFile`, `ReadFile`, `WriteFile` re-export `cgroups` funcs.
  - `ParseError{Path,File,Err}`: contextual parse error wrapper with `Unwrap`.
  - `ParseUint`: normal `ParseUint`, but coerces negative parsed values/range-underflow cases to `0` (kernel-bug tolerance).
  - `ParseKeyValue`: parses `"key value"` lines using `ParseUint`.
  - `GetValueByKey`: scans file lines for `key ` prefix and parses value.
  - `GetCgroupParamUint` / `GetCgroupParamInt`: single-value readers supporting `"max"` as `math.MaxUint64` / `math.MaxInt64`.
  - `GetCgroupParamString`: trimmed raw file read.
- **Dependencies**:
  - `github.com/opencontainers/cgroups` for file IO.
  - stdlib `strconv`, `strings`, `math`, `path`, `fmt`, `errors`.
- **Integration role**:
  - Central utility layer used by multiple controllers/parsers in vendored cgroups code, standardizing numeric parsing and error formatting.
- **Risks / edge behavior**:
  - `GetValueByKey` returns `0,nil` when key missing, which can be ambiguous vs real zero value.
  - `ParseUint`’s negative-to-zero behavior is deliberate but may hide data-quality issues if callers expect strictness.
  - `ParseKeyValue` splits only on first single space delimiter; unusual whitespace formats may fail.
- **Study notes**:
  - `"max"` sentinel handling is consistent across typed readers and should be mirrored by callers when writing values.
  - `ParseError` improves traceability to exact cgroup file path; useful for debugging controller-specific parse failures.

