# Research: sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/fscommon/utils.go

Source group: `group-027786-bae850ee1a94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/fscommon/rdma.go`

**Purpose**
- Implements RDMA cgroup v1/v2 helper logic for reading RDMA usage/limits and writing RDMA limits.
- Translates kernel file formats (`rdma.current`, `rdma.max`) into `cgroups.RdmaEntry` / `cgroups.RdmaStats`.

**Important symbols / behavior**
- `parseRdmaKV(raw, entry)`:
  - Parses `key=value` tokens like `hca_handle=2`, `hca_object=max`.
  - Maps `"max"` to `math.MaxUint32`.
  - Only handles keys `hca_handle` and `hca_object`; unknown keys are silently ignored.
- `readRdmaEntries(dir, file)`:
  - Reads file line-by-line via `bufio.Scanner`.
  - Expects exactly 3 space-separated fields: `<device> <kv> <kv>`.
  - On parse error for either kv field, skips that line (`continue`) instead of returning error.
- `RdmaGetStats(path, stats)`:
  - Reads both `rdma.current` and `rdma.max`.
  - Treats missing `rdma.current` (`os.ErrNotExist`) as non-fatal.
  - If entry counts differ between current/max (device hot-remove race), returns `nil` without setting stats.
- `createCmdString(device, limits)`:
  - Formats write command for `rdma.max`; omits nil fields.
- `RdmaSet(path, r)`:
  - Iterates `r.Rdma` map and writes per-device limit lines to `rdma.max`.

**Dependencies**
- Internal package: `github.com/opencontainers/cgroups` (`OpenFile`, `WriteFile`, structs).
- Syscall flags from `golang.org/x/sys/unix`.
- Standard parsing/IO packages.

**Integration role**
- Shared low-level utility used by higher-level cgroup managers in Buildah’s vendored `opencontainers/cgroups` stack.
- Provides the RDMA-specific adapter between kernel text interfaces and typed stats/resources.

**Risks / edge cases**
- Silent data loss: malformed lines and unknown keys are skipped without surfaced warning.
- `strings.SplitN(..., 4)` with `len(parts)==3` is strict; extra spaces/fields may cause line drop.
- If current/max count mismatch, stats are dropped entirely (race-safe but may hide transient state).
- `bufio.Scanner` default token limit could truncate extremely long lines (unlikely for this format).

**Study notes**
- `math.MaxUint32` is the sentinel for unlimited RDMA field values at entry level.
- Write path targets only `rdma.max`; there is no direct write to `rdma.current` (read-only usage file).

---

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/fscommon/utils.go`

**Purpose**
- Provides generic cgroup file parsing helpers and typed getters used across multiple controllers.
- Adds consistent error wrapping (`ParseError`) with file context.

**Important symbols / behavior**
- Deprecated aliases:
  - `OpenFile`, `ReadFile`, `WriteFile` re-export `cgroups.*` for backward compatibility.
- `ParseError`:
  - Includes `Path`, `File`, and inner error; supports `Unwrap()`.
- `ParseUint(s, base, bitSize)`:
  - Primary `strconv.ParseUint`.
  - Special handling: negative numeric strings return `0` (workaround for kernel stats anomalies).
- `ParseKeyValue(t)`:
  - Parses one `"key value"` line; value parsed via `ParseUint`.
- `GetValueByKey(path, file, key)`:
  - Reads full file, finds line prefixed with `"key "` and parses trailing value.
  - Returns `0,nil` if key missing.
- `GetCgroupParamUint(path, file)` / `GetCgroupParamInt(path, file)`:
  - Read single-value files.
  - Treat `"max"` as `math.MaxUint64` / `math.MaxInt64`.
  - Wrap parse failures in `ParseError`.
- `GetCgroupParamString(path, file)`:
  - Reads file and trims whitespace.

**Dependencies**
- `github.com/opencontainers/cgroups` for file IO.
- Standard libs: `strconv`, `strings`, `math`, `errors`, `fmt`, `path`.

**Integration role**
- Foundational utility layer reused by many controller-specific readers/writers.
- Normalizes parsing quirks and error formatting so higher-level stats/resource code stays small.

**Risks / edge cases**
- `GetValueByKey` uses simple prefix match (`key + " "`): depends on exact spacing and key tokenization.
- Missing key returns `0,nil`, which can be ambiguous versus actual zero value.
- Negative-to-zero coercion in `ParseUint` hides invalid/buggy kernel outputs by design.
- Deprecated aliases may perpetuate old call sites if cleanup is deferred.

**Study notes**
- `"max"` sentinel handling is centralized here for both unsigned and signed getters.
- `ParseError` is useful for diagnostics because raw parse errors alone lack cgroup file path context.

