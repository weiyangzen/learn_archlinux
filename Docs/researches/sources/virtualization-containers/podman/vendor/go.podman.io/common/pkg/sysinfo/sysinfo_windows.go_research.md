# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/sysinfo/sysinfo_windows.go

Source group: `group-035652-b200ad049725`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/sysinfo/README.md`
- **Purpose:** Tiny package-level note: `SysInfo` models kernel feature support.
- **Important symbols/config:** None; conceptual anchor only.
- **Dependencies:** None.
- **Integration role:** Documentation cue for the surrounding `sysinfo` package.
- **Risks:** Very minimal; does not describe platform differences or detection limits.
- **Study notes:** Treat as a high-level intent statement, not behavioral spec.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/sysinfo/numcpu.go`
- **Purpose:** Public `NumCPU()` API that returns usable CPU count with fallback.
- **Important symbols/config:** `NumCPU()` calls platform `numCPU()` and falls back to `runtime.NumCPU()` when result `<= 0`.
- **Dependencies:** Go `runtime`; per-OS `numCPU()` implementations via build tags.
- **Integration role:** Central CPU-count accessor used to respect affinity-limited CPU availability.
- **Risks:** Fallback may over-report CPUs relative to container/process affinity constraints.
- **Study notes:** Key design: “best effort platform-aware, safe fallback on error.”

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/sysinfo/numcpu_linux.go`
- **Purpose:** Linux-specific CPU count honoring process affinity mask.
- **Important symbols/config:** `unix.SchedGetaffinity(0, &mask)`, `mask.Count()`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Provides accurate online/allowed CPU count for current process in Linux/container environments.
- **Risks:** Returns `0` on syscall failure; caller must fallback (already handled).
- **Study notes:** Good container-awareness pattern vs raw hardware core count.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/sysinfo/numcpu_other.go`
- **Purpose:** Default non-Linux/non-Windows `numCPU()` implementation.
- **Important symbols/config:** Build tag `!linux && !windows`; returns `runtime.NumCPU()`.
- **Dependencies:** Go `runtime`.
- **Integration role:** Keeps API portable without OS-specific syscall logic.
- **Risks:** Ignores affinity constraints on these platforms.
- **Study notes:** Behavior mirrors fallback path from `numcpu.go`.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/sysinfo/numcpu_windows.go`
- **Purpose:** Windows CPU count based on process affinity mask.
- **Important symbols/config:** Lazy-loaded `kernel32` procs `GetCurrentProcess` and `GetProcessAffinityMask`; `bits.OnesCount64(uint64(mask))`.
- **Dependencies:** `golang.org/x/sys/windows`, `math/bits`, `unsafe`.
- **Integration role:** Windows counterpart to Linux affinity-aware counting.
- **Risks:** Affinity mask is cast to 64-bit; may under-represent on large-group CPU topologies. Returns `0` on API failure, relying on fallback.
- **Study notes:** Dynamic proc loading avoids static linking assumptions, but check behavior on >64 CPU/group scenarios.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/sysinfo/sysinfo.go`
- **Purpose:** Defines `SysInfo` capability model and helper logic for cpuset availability and default pids limit.
- **Important symbols/config:**  
  - `SysInfo` fields: AppArmor, Seccomp, cgroup memory/cpu/blkio/cpuset/pids flags, networking toggles, devices cgroup flag.  
  - `IsCpusetCpusAvailable` / `IsCpusetMemsAvailable` use parsed set containment.  
  - `GetDefaultPidsLimit()` -> `4096` when `New(true).PidsLimit`, else `0`.
- **Dependencies:** `go.podman.io/storage/pkg/parsers` for `ParseUintList`.
- **Integration role:** Shared feature contract consumed by higher-level runtime/config validation logic.
- **Risks:** `GetDefaultPidsLimit()` depends on runtime probe each call; cpuset parsing failures propagate as errors that callers must handle.
- **Study notes:** Embedded structs keep API flat while grouping capabilities by resource controller.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/sysinfo/sysinfo_linux.go`
- **Purpose:** Linux capability detection implementation using cgroup mounts, procfs/sysfs checks, and `prctl` probes.
- **Important symbols/config:**  
  - `New(quiet bool)` orchestrates detection.  
  - `findCgroupMountpoints()` via `cgroups.GetCgroupMounts(false)`.  
  - Per-controller checks: `checkCgroupMem`, `checkCgroupCPU`, `checkCgroupBlkioInfo`, `checkCgroupCpusetInfo`, `checkCgroupPids`.  
  - Security probes: AppArmor via `/sys/kernel/security/apparmor`; Seccomp via `PR_GET_SECCOMP` / `PR_SET_SECCOMP`.  
  - Network toggles from `/proc/sys/net/...`.
- **Dependencies:** `github.com/opencontainers/cgroups`, `go.podman.io/common/pkg/cgroups` (v2 mode check), `go.podman.io/storage/pkg/fileutils`, `golang.org/x/sys/unix`, `logrus`, stdlib fs/path/strings.
- **Integration role:** Primary real-world backend populating `SysInfo` for Linux hosts/containers.
- **Risks:**  
  - Cgroup v1-style file checks may not fully map to all cgroup v2 environments.  
  - `checkCgroupPids()` sets `PidsLimit=true` when version check succeeds, without explicit pids controller/file validation.  
  - Missing proc/sys files are interpreted as disabled (may conflate “not present” vs “off”).  
  - Logging behavior depends on `quiet`; noisy diagnostics possible in misconfigured hosts.
- **Study notes:** This is the key file to trace for behavior differences across kernel/cgroup setups; caller expectations around partial capability detection should be reviewed.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/sysinfo/sysinfo_solaris.go`
- **Purpose:** Solaris+cgo feature mapping with mostly static capability assumptions plus limited runtime probes.
- **Important symbols/config:**  
  - Build tag `solaris && cgo`.  
  - cgo block links `-llgrp`; C helper `getLgrpCount()`.  
  - `IsCPUSharesAvailable()` shells out to `/usr/sbin/dispadmin -d` and looks for `FSS`.  
  - `New()` sets Solaris-specific capability defaults.
- **Dependencies:** cgo/C libs, `os/exec`, `bytes`, `strconv`, `strings`.
- **Integration role:** Non-Linux platform implementation to keep API behavior consistent.
- **Risks:**  
  - Uses hex formatting (`FormatInt(..., 16)`) for CPU/lgrp counts in cpuset strings, which may mismatch expected cpuset list formats.  
  - External command dependency (`dispadmin`) can fail silently into `false`.  
  - Capability values are partly hardcoded and may drift from actual platform behavior.
- **Study notes:** Verify downstream consumers tolerate Solaris cpuset string format and static flags.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/sysinfo/sysinfo_unix.go`
- **Purpose:** Stub for non-Linux/non-Solaris/non-Windows targets.
- **Important symbols/config:** Build tag `!linux && !solaris && !windows`; `New()` returns empty `SysInfo`.
- **Dependencies:** None beyond package types.
- **Integration role:** Compile-time portability fallback.
- **Risks:** Feature checks effectively unavailable on these platforms; callers must handle zero-value capabilities.
- **Study notes:** Intent is explicit temporary minimal support.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/sysinfo/sysinfo_windows.go`
- **Purpose:** Windows stub implementation.
- **Important symbols/config:** Build tag `windows`; `New()` returns empty `SysInfo`.
- **Dependencies:** None beyond package types.
- **Integration role:** Allows package compile on Windows while capability detection is unimplemented.
- **Risks:** Any logic relying on populated `SysInfo` may behave as “unsupported” on Windows.
- **Study notes:** Contrast with `numcpu_windows.go` where CPU counting is implemented; capability probing is still TODO-level.

