# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/cgroups/v3/cgroup2/devicefilter.go

Source group: `group-033106-28e926a95203`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/cgroups/v3/cgroup2/cpu.go`
- **Purpose:** Models cgroup v2 CPU controls and serializes them into writable file/value pairs.
- **Important symbols/config:** `CPUMax` (`"quota period"` string), defaults `max 100000` (`defaultCPUMaxPeriod`), `CPU{Weight, Max, Cpus, Mems}`.
- **Dependencies:** `strconv`, `strings`, `math`; package error `ErrInvalidFormat`.
- **Integration role:** `NewCPUMax` and `CPU.Values()` feed `manager.go` resource writes (`cpu.weight`, `cpu.max`, `cpuset.cpus`, `cpuset.mems`); `extractQuotaAndPeriod()` is used by systemd CPU property mapping.
- **Risks:** `extractQuotaAndPeriod` accepts only 1–2 space-separated fields; malformed strings fail. `"max"` maps to `math.MaxInt64`, so callers must treat that as unbounded quota.
- **Study notes:** Keep in mind v2 CPU quota period default parity with v1 (`100000us`), which is assumed in multiple paths.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/cgroups/v3/cgroup2/devicefilter.go`
- **Purpose:** Builds an eBPF cgroup-device filter program from OCI device rules.
- **Important symbols/config:** `DeviceFilter`, internal `program{insts, hasWildCard, blockID}`, `acceptBlock`, license constant `"Apache"`.
- **Dependencies:** `github.com/cilium/ebpf/asm`, OCI `specs-go`, `golang.org/x/sys/unix`.
- **Integration role:** Called by `setDevices` (`manager.go`) before attach; emits instruction stream and license for `ebpf.NewProgram`.
- **Risks:** Assumes non-nil `dev.Major`/`dev.Minor` pointers (dereferenced directly). Rule order is reversed intentionally (processed from end to start) to preserve OCI last-match behavior.
- **Study notes:** Wildcard rule (`type/access/major/minor` all unconstrained) short-circuits later entries (`hasWildCard`), matching expected policy semantics.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/cgroups/v3/cgroup2/ebpf.go`
- **Purpose:** Loads and attaches/detaches compiled eBPF device filter programs to a cgroup directory FD.
- **Important symbols/config:** `LoadAttachCgroupDeviceFilter`, attach flags `unix.BPF_F_ALLOW_MULTI`, helpers `isRWM`, `canSkipEBPFError`.
- **Dependencies:** `github.com/cilium/ebpf`, `github.com/cilium/ebpf/link`, OCI `specs-go`, `unix`.
- **Integration role:** `manager.go:setDevices` uses it to enforce device ACLs in cgroup v2.
- **Risks:** Returns a no-op closer on early errors; caller must handle returned error, not assume closer implies success. Multi-attach can coexist with other programs, so ordering/interactions depend on kernel attach behavior.
- **Study notes:** `canSkipEBPFError` only allows ignoring attach failures for deny-all-`rwm` style entries, mirroring runc logic.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/cgroups/v3/cgroup2/errors.go`
- **Purpose:** Centralizes package-level error values.
- **Important symbols/config:** `ErrInvalidFormat`, `ErrInvalidGroupPath`.
- **Dependencies:** standard `errors`.
- **Integration role:** Shared by parsing/validation paths across manager/utils/path logic.
- **Risks:** Broad error names; callers may need context wrapping to preserve actionable diagnostics.
- **Study notes:** These sentinel errors are used for control-flow checks and should remain stable for downstream matching.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/cgroups/v3/cgroup2/hugetlb.go`
- **Purpose:** Represents hugepage limits and serializes them to cgroup v2 files.
- **Important symbols/config:** `HugeTlb`, `HugeTlbEntry{HugePageSize, Limit}`, output filename pattern `hugetlb.<size>.max`.
- **Dependencies:** `strings`.
- **Integration role:** Included via `Resources.HugeTlb` and `Resources.Values()`.
- **Risks:** No validation of `HugePageSize` format here; malformed size strings yield bad filenames.
- **Study notes:** Writer side is simple; reader/stat side normalization lives in `utils.go` (`hugePageSizes`, `readHugeTlbStats`).

### `sources/virtualization-containers/moby/vendor/github.com/containerd/cgroups/v3/cgroup2/io.go`
- **Purpose:** Models I/O throttling and BFQ weight controls for cgroup v2.
- **Important symbols/config:** `IOType` (`rbps/wbps/riops/wiops`), `Entry.String()` format `major:minor key=rate`, `IO{BFQ, Max}`.
- **Dependencies:** `fmt`.
- **Integration role:** `IO.Values()` emits `io.bfq.weight` and repeated `io.max` lines consumed by `writeValues`.
- **Risks:** No bounds checks for `Rate/Major/Minor` at this layer; kernel write errors surface later.
- **Study notes:** Conversion from OCI BlockIO to these entries is done in `utils.go:ToResources`.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/cgroups/v3/cgroup2/manager.go`
- **Purpose:** Core cgroup v2 manager lifecycle: create/load/update/delete, controller toggling, process/thread moves, stats, freeze/thaw, event streaming, systemd integration, device eBPF install.
- **Important symbols/config:** `Manager`, `Resources`, `Value`, `StatMask` flags, constants for control files (`cgroup.subtree_control`, `cgroup.kill`, etc.), default mount `/sys/fs/cgroup`, default systemd slice `system.slice`.
- **Dependencies:** OS/fs/path/time primitives; package `stats`; systemd dbus (`coreos/go-systemd`, `godbus/dbus`); OCI specs; `unix`; internal helpers from `utils.go`, `state.go`, `devicefilter/ebpf` files.
- **Integration role:** Main orchestration surface used by higher runtimes (containerd/moby paths) to apply resource policy and retrieve metrics.
- **Risks:**  
  - `ToggleControllers` iterates path segments heuristically; permission failures are tolerated as “last error” behavior, which can hide intermediate failure details.  
  - `Kill` fallback signals then conditionally waits; races with process exit/reparenting are expected and partially handled.  
  - `EventChan` goroutine reads inotify continuously; consumer must drain channels to avoid blocked send behavior.  
  - systemd CPU quota conversion/rounding can differ from raw cgroup expectations if period/quota assumptions are wrong.
- **Study notes:** This file is the control plane; `Values()` methods in other files are data-plane serializers feeding `setResources`.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/cgroups/v3/cgroup2/memory.go`
- **Purpose:** Models memory controller limits/tuning for cgroup v2 and serializes writes.
- **Important symbols/config:** `Memory{Swap,Min,Max,Low,High,OOMGroup}`, writes `memory.swap.max`, `memory.min/max/low/high`, `memory.oom.group`.
- **Dependencies:** none beyond package types.
- **Integration role:** Attached to `Resources.Memory`; applied in `setResources`.
- **Risks:** Uses `int64` directly, so invalid negative values are not blocked here; kernel enforces final validity.
- **Study notes:** `OOMGroup` bool is converted to numeric `0/1` as cgroup file expects.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/cgroups/v3/cgroup2/paths.go`
- **Purpose:** Utilities for deriving/verifying cgroup v2 group paths.
- **Important symbols/config:** `NestedGroupPath`, `PidGroupPath`, `VerifyGroupPath`.
- **Dependencies:** `filepath`, `strings`, `fmt`; parser helper `parseCgroupFile`.
- **Integration role:** `NewManager`/`Load` rely on `VerifyGroupPath` to reject malformed or unsafe path inputs.
- **Risks:** Verification is syntactic only; does not confirm existence/permissions.
- **Study notes:** Explicitly forbids `/sys/fs/cgroup` prefix in group arg to prevent passing absolute FS path where relative cgroup path is expected.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/cgroups/v3/cgroup2/pids.go`
- **Purpose:** Models pids controller limit writes.
- **Important symbols/config:** `Pids{Max}`; `Max>0` numeric, `Max<0` maps to `"max"` (unlimited), `Max==0` means unset/no write.
- **Dependencies:** `strconv`.
- **Integration role:** `Resources.Pids` serialization to `pids.max`.
- **Risks:** Semantic overloading of `0` as “do not touch” can surprise callers expecting “set to 0”.
- **Study notes:** Keep caller intent clear: explicit unlimited should be negative, not zero.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/cgroups/v3/cgroup2/rdma.go`
- **Purpose:** Models RDMA limits for cgroup v2.
- **Important symbols/config:** `RDMAEntry.String()` emits `<device> hca_handle=<n> hca_object=<n>`, writes to `rdma.max`.
- **Dependencies:** `fmt`.
- **Integration role:** `Resources.RDMA` serialization path; stats counterpart parsing is in `utils.go`.
- **Risks:** No local validation for empty device names/invalid ranges in write path.
- **Study notes:** `ToResources` only appends entries when both handles and objects are non-nil.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/cgroups/v3/cgroup2/state.go`
- **Purpose:** Encodes freeze state writes/reads for cgroup v2.
- **Important symbols/config:** `State` enum (`Thawed`, `Frozen`, etc.), `cgroup.freeze`, `State.Values()`, `fetchState`.
- **Dependencies:** `os`, `filepath`, `strings`.
- **Integration role:** Used by `Manager.Freeze/Thaw` loop in `manager.go`.
- **Risks:** Unknown file content yields `Unknown` without error, so callers must treat that state carefully.
- **Study notes:** Only `Frozen`/`Thawed` map to writes; `Deleted`/`Unknown` are read-side semantics.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/cgroups/v3/cgroup2/utils.go`
- **Purpose:** Shared parsing, conversion, stats collection, systemd helpers, and misc utilities supporting cgroup2 manager behavior.
- **Important symbols/config:** `remove` retry policy; parsers (`parseKV`, `parseUint`, `parseCgroupFile`); conversion (`ConvertCPUSharesToCgroupV2Value`, `ToResources`); stats readers (`getStatFileContentUint64`, `readIoStats`, `rdmaStats`, `readHugeTlbStats`, PSI parsing); systemd helpers (`isUnitExists`, `systemdUnitFromPath`); `getSubreaper`.
- **Dependencies:** stdlib I/O/math/sync/time/unsafe; OCI `specs-go`; dbus; `unix`; package `stats`, `log`.
- **Integration role:** Backbone utility layer for `manager.go` and resource translation from OCI to cgroup2-native structures.
- **Risks:**  
  - `parseUint` coerces negative values to `0`; this is intentional tolerance but can mask invalid kernel/user data.  
  - Many stat readers fail-open to zero/empty on read errors; robust for runtime, weaker for strict diagnostics.  
  - `ToResources` assumes certain OCI semantics (notably swap handling as `swap-limit - memory-limit`), so misuse can misconfigure memory.swap.
- **Study notes:** This file codifies several compatibility choices copied from runc/opencontainers; understanding these decisions is key when debugging behavior differences across runtimes/kernels.

