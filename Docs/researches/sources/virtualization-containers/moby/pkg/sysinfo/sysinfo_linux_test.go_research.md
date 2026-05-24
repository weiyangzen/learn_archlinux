# Research: sources/virtualization-containers/moby/pkg/sysinfo/sysinfo_linux_test.go

Source group: `group-032803-3eb67a4686a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/pkg/sysinfo/cgroup2_linux.go`

**Purpose**
Detects Linux cgroup v2 capabilities and populates `SysInfo` feature flags/warnings for runtime decisions (resource limits, cpuset, devices, etc.).

**Important symbols / configuration**
- `newV2(options ...Opt)`: initializes `SysInfo` with `CgroupUnified=true`, applies opts, loads v2 cgroup manager for `cg2GroupPath`, gathers controllers, then runs collector pipeline.
- `WithCgroup2GroupPath` (defined in linux file) affects this file via `sysInfo.cg2GroupPath`; default is `/`.
- `getSwapLimitV2()`: checks `/proc/self/cgroup` + presence of `memory.swap.max`.
- Collector funcs:
  - `applyMemoryCgroupInfoV2`, `applyCPUCgroupInfoV2`, `applyIOCgroupInfoV2`, `applyCPUSetCgroupInfoV2`, `applyPIDSCgroupInfoV2`, `applyDevicesCgroupInfoV2`.
- Warning model: missing controllers append human-readable warnings; no hard failure.

**Dependencies**
- `containerd/cgroups/v3` and `cgroup2` for mode parsing and controller loading.
- `containerd/log` for warnings.
- `moby/sys/userns` for user-namespace-aware devices flag.
- Linux FS interfaces under `/sys/fs/cgroup` and `/proc/self/cgroup`.

**Integration role**
`New()` (linux entrypoint) routes here when host is unified cgroup mode. Output `SysInfo` is consumed by higher-level daemon/runtime validation and CLI/API feedback.

**Risks**
- `applyCPUSetCgroupInfoV2` parses mem nodes using `parseUintList(info.Cpus, 0)` instead of `info.Mems`; likely bug causing wrong `MemSets`.
- Partial read failures silently return (no warning) for cpuset files, yielding incomplete state.
- Uses runtime filesystem probing; behavior varies in containers/rootless/systemd slices.

**Study notes**
- Compare v2 flags with v1 equivalents for semantic differences (e.g., swap, io vs blkio).
- Track how `Warnings` are surfaced to users (log vs API response).


## FILE: `sources/virtualization-containers/moby/pkg/sysinfo/sysinfo.go`

**Purpose**
Defines the `SysInfo` data model and platform-neutral interfaces used by OS-specific probes.

**Important symbols / configuration**
- `type SysInfo`: consolidated kernel/cgroup capability snapshot.
- Embedded structs: `cgroupMemInfo`, `cgroupCPUInfo`, `cgroupBlkioInfo`, `cgroupCpusetInfo`, `cgroupPids`.
- Internal probe state:
  - `cgMounts` (v1 subsystem mount map),
  - `cg2GroupPath`,
  - `cg2Controllers`.
- `type Opt func(*SysInfo)`: option injection mechanism for `New()`.
- Methods:
  - `IsCpusetCpusAvailable(requested string)`
  - `IsCpusetMemsAvailable(requested string)`

**Dependencies**
- Depends on linux/non-linux implementations for population logic.
- Depends on `isCpusetListAvailable` helper (platform files).

**Integration role**
Central contract between low-level host detection and upper-layer features that gate resource options, security features, and warning reporting.

**Risks**
- `Warnings` intentionally unstructured; unsuitable for machine parsing (must treat as informational only).
- Embedded fields make zero-values meaningful; consumers must distinguish “unsupported” vs “not detected due to probe failure” via warnings/context.

**Study notes**
- Good anchor file for mapping feature flags to CLI/API behavior in other packages.
- Option pattern is minimal; currently mainly used for cgroup v2 path override.


## FILE: `sources/virtualization-containers/moby/pkg/sysinfo/sysinfo_linux.go`

**Purpose**
Linux implementation of `SysInfo` probing for cgroup v1/v2 mode selection, kernel namespace/security capability checks, and cpuset parsing/validation.

**Important symbols / configuration**
- `New(options ...Opt)`: dispatches by `cgroups.Mode()` to `newV2` or `newV1`.
- `newV1()`: builds collector pipeline; probes v1 mountpoints before enabling cgroup-specific collectors.
- `findCgroupV1Mountpoints()`: parses `/proc/self/cgroup` + `mountinfo` to map subsystems to mountpoints.
- Collector functions for v1:
  - memory/cpu/blkio/cpuset/pids/devices plus networking/apparmor/seccomp/cgroupns/timens.
- Helpers:
  - `cgroupEnabled`, `readProcBool`, `apparmorSupported`, `cgroupnsSupported`, `timeNsSupported`.
- Cpuset safety logic:
  - `isCpusetListAvailable(requested, available)`
  - `parseUintList(val, maximum)`
  - `defaultMaxCPUs=8192` with CVE-2018-20699 mitigation comment.

**Dependencies**
- `containerd/cgroups/v3`, `cgroup1`, and `containerd seccomp`.
- `moby/sys/mountinfo`.
- Linux proc/sysfs paths under `/proc` and `/sys`.

**Integration role**
Primary host capability detector on Linux; upstream callers rely on this to validate daemon/container resource config compatibility.

**Risks**
- Same likely mem parsing bug as v2: `applyCPUSetCgroupInfo` parses mems from `info.Cpus` instead of `info.Mems`.
- `readCgroupMountinfo()` caches once; mount topology changes after first call are ignored.
- Some probe failures only set warnings or silently return, which can mask transient FS/read issues.
- `parseUintList` accepts duplicates and leading zeros by design; downstream assumptions should match this permissive parser.

**Study notes**
- Security-relevant section: `isCpusetListAvailable` max-bound logic tied to historical OOM/CVE context.
- Compare warning text consistency between v1 and v2 for user diagnostics.


## FILE: `sources/virtualization-containers/moby/pkg/sysinfo/sysinfo_linux_test.go`

**Purpose**
Unit tests for parsing/probing helpers and baseline `New()` initialization invariants on Linux.

**Important symbols / coverage**
- `TestReadProcBool`, `TestCgroupEnabled`: filesystem-based helper behavior.
- `TestNew`: sanity check that detected fields align with helper/library results for seccomp/apparmor/cgroupns/timens.
- `TestParseUintList`, `TestParseUintListMaximumLimits`: parser correctness and max-bound enforcement.
- `TestIsCpusetListAvailable`: requested-vs-available cpuset validation behavior.

**Dependencies**
- Go `testing`, temp files/dirs.
- `containerd seccomp` for expected seccomp state.
- Indirect dependence on current kernel features for `TestNew`.

**Integration role**
Guards critical utility behavior used by production capability checks; especially parser boundaries related to resource validation/security.

**Risks**
- `TestIsCpusetListAvailable` assertion condition appears suspicious:
  - checks `if (c.err && err == nil) && r != c.res` (likely too narrow and may miss failures).
- No direct test catches cpuset mem parsing bug (`info.Cpus` vs `info.Mems`), so regression can pass.
- `TestNew` is environment-sensitive by design; stable here because it compares to same-process helper outputs.

**Study notes**
- Add focused tests for cpuset mem parsing path in both v1 and v2 collectors.
- Tighten error assertion logic in `TestIsCpusetListAvailable` to explicitly compare expected error presence.


## FILE: `sources/virtualization-containers/moby/pkg/sysinfo/sysinfo_other.go`

**Purpose**
Non-Linux fallback implementation to satisfy API surface without Linux feature probing.

**Important symbols / configuration**
- Build tag: `//go:build !linux`.
- `New(options ...Opt) *SysInfo`: returns empty struct.
- `isCpusetListAvailable(...)`: stub returns `(false, nil)`.

**Dependencies**
- None beyond shared package types.

**Integration role**
Provides cross-platform compile compatibility; callers can still construct `SysInfo` but should expect zero-value capability flags off Linux.

**Risks**
- Stub `isCpusetListAvailable` returning nil error may hide misuse on non-Linux if callers expect meaningful validation.
- Option args are ignored on non-Linux; acceptable but easy to overlook.

**Study notes**
- If non-Linux behavior expands later, this is the compatibility seam to replace stubs with platform-native detection.

