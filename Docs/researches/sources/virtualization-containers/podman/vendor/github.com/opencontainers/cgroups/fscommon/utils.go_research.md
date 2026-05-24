# Research: sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/fscommon/utils.go

Source group: `group-035416-782dced2f072`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/fscommon/rdma.go`

**Purpose**
- Implements RDMA cgroup file parsing and write paths for `opencontainers/cgroups` in the `fscommon` layer.
- Reads `rdma.current` and `rdma.max` into typed stats, and writes RDMA limits to `rdma.max`.

**Important symbols / configuration**
- `parseRdmaKV(raw, entry)`:
  - Parses `key=value` tokens like `hca_handle=2`.
  - Treats `"max"` as `math.MaxUint32`.
  - Recognizes only `hca_handle` and `hca_object`; unknown keys are ignored.
- `readRdmaEntries(dir, file)`:
  - Reads one cgroup RDMA file line-by-line.
  - Expected line shape: `"<device> hca_handle=<n> hca_object=<n>"`.
  - Uses `strings.SplitN(..., " ", 4)` and processes only exactly 3 parts.
- `RdmaGetStats(path, stats)`:
  - Reads both `rdma.current` and `rdma.max`.
  - If `rdma.current` is missing (`os.ErrNotExist`), it suppresses error.
  - Drops stats if entry counts differ between current/max (device churn race guard).
- `createCmdString(device, limits)`:
  - Builds write payload with optional `hca_handle` / `hca_object` fields.
- `RdmaSet(path, resources)`:
  - Iterates `resources.Rdma` map and writes one line per device to `rdma.max`.

**Dependencies**
- Internal: `github.com/opencontainers/cgroups` types and file I/O helpers.
- External: `golang.org/x/sys/unix` for `O_RDONLY`.
- Stdlib: `bufio`, `errors`, `math`, `os`, `strconv`, `strings`.

**Integration role**
- Acts as the RDMA-specific adapter between raw cgroup fs files and higher-level runtime stats/resource structs (`cgroups.Stats`, `cgroups.Resources`).

**Risks / edge cases**
- Parsing is whitespace-fragile (`SplitN` on literal `" "`); tabs/multiple spaces may break expected 3-part format.
- Parse failures per line are silently skipped (`continue`), potentially hiding malformed kernel/user content.
- Unknown RDMA keys are silently ignored in `parseRdmaKV`.
- Entry alignment check only compares lengths, not device identities/order across files.

**Study notes**
- Verify kernel RDMA cgroup line formatting assumptions.
- Check callers’ expectations when stats are silently absent due to parse skips or length mismatch.
- Confirm map iteration order in `RdmaSet` is acceptable (non-deterministic write order).

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/fscommon/utils.go`

**Purpose**
- Provides shared parsing/read helpers for cgroup filesystem values with error wrapping and kernel-bug tolerance.

**Important symbols / configuration**
- Deprecated aliases:
  - `OpenFile`, `ReadFile`, `WriteFile` re-export `cgroups` helpers.
- `ParseError`:
  - Wraps parse failures with `path/file` context.
  - Supports `Unwrap()` for error chaining.
- `ParseUint(s, base, bitSize)`:
  - Primary unsigned parser.
  - Special-case: negative numbers return `0` (handles known kernel stats anomalies).
- `ParseKeyValue(t)`:
  - Parses single `"key value"` line to `(string, uint64)`.
- `GetValueByKey(path, file, key)`:
  - Scans file lines for prefix `key + " "`; parses matching value.
  - Returns `0,nil` if key not found.
- `GetCgroupParamUint(path, file)`:
  - Reads trimmed scalar, maps `"max"` to `math.MaxUint64`, else parses uint.
- `GetCgroupParamInt(path, file)`:
  - Similar, but maps `"max"` to `math.MaxInt64`, else parses int64.
- `GetCgroupParamString(path, file)`:
  - Raw read + `TrimSpace`.

**Dependencies**
- Internal: `github.com/opencontainers/cgroups` for file access.
- Stdlib: `errors`, `fmt`, `math`, `path`, `strconv`, `strings`.

**Integration role**
- Central utility surface used by multiple controllers/parsers in cgroup fs backends to normalize value parsing and error reporting behavior.

**Risks / edge cases**
- `GetValueByKey` uses simple prefix matching with trailing space; malformed lines or unusual spacing may evade match.
- Returning `0,nil` when key missing can mask missing-data vs real zero unless caller distinguishes.
- Negative-to-zero coercion in `ParseUint` may hide upstream/kernel data issues (intentional tradeoff).

**Study notes**
- Track where `ParseUint` behavior is relied on so negative-kernel-bug normalization is not mistaken for true metric values.
- For strict parsing needs, confirm callers wrap/propagate `ParseError` rather than discarding context.


