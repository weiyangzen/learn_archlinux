# Research: sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_openbsd_riscv64.go

Source group: `group-035474-18cfe99adf1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/ex_linux.go`
- **Purpose:** Linux-only “extended” memory view (`ExVirtualMemory`) beyond the common `VirtualMemoryStat`.
- **Important symbols/config:** `ExVirtualMemory` fields for anon/file active/inactive, `Unevictable`, `Percpu`, `KernelStack`; `ExLinux.VirtualMemoryWithContext`.
- **Dependencies:** `context`; JSON marshaling for `String()`; populated via `fillFromMeminfoWithContext` in `mem_linux.go`.
- **Integration role:** Thin adapter exposing Linux extra counters while reusing the main meminfo parser.
- **Risks/study notes:** `String()` ignores marshal errors (acceptable for diagnostics). Accuracy entirely depends on `/proc/meminfo` parsing in shared helper.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/ex_windows.go`
- **Purpose:** Windows-only extended virtual memory metrics not present in base struct.
- **Important symbols/config:** `ExVirtualMemory` (commit/virtual/phys/pagefile totals/avail), `ExWindows.VirtualMemory`.
- **Dependencies:** Win32 APIs via lazy procs: `GlobalMemoryStatusEx`, `GetPerformanceInfo`; `unsafe`.
- **Integration role:** Complements base Windows memory stats with richer capacity/accounting data.
- **Risks/study notes:** Correctly checks API return codes (`0` => error). Assumes ABI struct layouts match Windows docs.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem.go`
- **Purpose:** Cross-platform type definitions for memory/swap and common JSON stringers.
- **Important symbols/config:** `VirtualMemoryStat`, `SwapMemoryStat`, `SwapDevice`, package-global `invoke`.
- **Dependencies:** `internal/common` invoker abstraction; `encoding/json`.
- **Integration role:** Canonical schema consumed by all OS-specific implementations.
- **Risks/study notes:** Large struct includes many OS-specific fields; callers must tolerate zero-value fields on unsupported platforms.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_aix.go`
- **Purpose:** AIX entrypoints and shared wrappers.
- **Important symbols/config:** `VirtualMemory`, `SwapMemory` delegate to context variants; `SwapDevices` unimplemented.
- **Dependencies:** `internal/common.ErrNotImplementedError`.
- **Integration role:** Stable API surface across cgo/non-cgo AIX variants.
- **Risks/study notes:** `SwapDevices` always unsupported on AIX here.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_aix_cgo.go`
- **Purpose:** AIX implementation using `perfstat` (cgo path).
- **Important symbols/config:** `VirtualMemoryWithContext`, `SwapMemoryWithContext`; fixed `pagesize := 4096`.
- **Dependencies:** `github.com/power-devops/perfstat`.
- **Integration role:** Preferred richer AIX backend when cgo is enabled.
- **Risks/study notes:** Hardcoded page size may be brittle if platform page size differs; division for percent assumes nonzero totals.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_aix_nocgo.go`
- **Purpose:** AIX fallback without cgo, parsing `svmon -G`.
- **Important symbols/config:** `callSVMon`, `VirtualMemoryWithContext`, `SwapMemoryWithContext`.
- **Dependencies:** command execution via `invoke.CommandWithContext`; string parsing with `strconv/strings`.
- **Integration role:** Keeps AIX support in pure-Go builds.
- **Risks/study notes:** Parsing is format-sensitive to `svmon` output; assumes 4096-byte pages.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_bsd.go`
- **Purpose:** Shared BSD (`freebsd/openbsd/netbsd`) implementation for swap device listing via `swapctl -lk`.
- **Important symbols/config:** `parseSwapctlOutput`, column constants.
- **Dependencies:** external `swapctl` command.
- **Integration role:** Normalizes per-device swap into `[]*SwapDevice`.
- **Risks/study notes:** Header/row field-count checks use `< usedKiBCol` (index-based), which is off-by-one fragile for malformed short lines.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_darwin.go`
- **Purpose:** macOS virtual/swap memory via sysctl + Mach host stats.
- **Important symbols/config:** `getHwMemsize`, `swapUsage`, `vmStatisticsData`, `VirtualMemoryWithContext`, `SwapMemoryWithContext`.
- **Dependencies:** `golang.org/x/sys/unix`; `internal/common` dynamic system library wrappers.
- **Integration role:** Primary Darwin provider for both RAM and swap.
- **Risks/study notes:** `vm.swapusage` raw size hard-checked to 32 bytes (ABI-sensitive). Uses unsafe pointer casting and symbol lookup (`vm_kernel_page_size`).

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_fallback.go`
- **Purpose:** Stub for unsupported OS build targets.
- **Important symbols/config:** all APIs return `ErrNotImplementedError`.
- **Dependencies:** `internal/common`.
- **Integration role:** Ensures package compiles everywhere with explicit not-implemented behavior.
- **Risks/study notes:** Callers must handle this error path.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_freebsd.go`
- **Purpose:** FreeBSD-specific virtual and swap memory via sysctl/sysctlraw.
- **Important symbols/config:** `VirtualMemoryWithContext`; swap structs `xswdev`/`xswdev11`; version constants.
- **Dependencies:** `common.SysctlUint`, `unix.SysctlRaw`.
- **Integration role:** Handles FreeBSD version differences and multi-swap-device aggregation.
- **Risks/study notes:** Strong dependence on kernel struct versioning; returns error when no swap devices present.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_linux.go`
- **Purpose:** Core Linux memory/swap implementation from `/proc` and `sysinfo`.
- **Important symbols/config:** `fillFromMeminfoWithContext`, `calculateAvailVmem`, `SwapMemoryWithContext`, `parseSwapsFile`.
- **Dependencies:** `/proc/meminfo`, `/proc/vmstat`, `/proc/zoneinfo`, `/proc/swaps`; `unix.Sysinfo`.
- **Integration role:** Central parser reused by base and extended Linux APIs.
- **Risks/study notes:**  
  - Fallback `calculateAvailVmem` uses unsigned arithmetic; `if availMemory < 0` is ineffective for `uint64` and can mask underflow.  
  - `/proc/swaps` and header parsers use index checks that look off-by-one for malformed input.  
  - `vmstat` counters multiplied by `4*1024` assume 4KiB unit semantics.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_netbsd.go`
- **Purpose:** NetBSD RAM and swap retrieval via `uvmexp2` + `swapctl`.
- **Important symbols/config:** `GetPageSizeWithContext`, `VirtualMemoryWithContext`, `SwapMemoryWithContext`.
- **Dependencies:** `unix.SysctlUvmexp`, command `swapctl -sk`.
- **Integration role:** Native NetBSD implementation plus parser for textual swap summary.
- **Risks/study notes:** On `swapctl` execution failure, returns empty stats with `nil` error (silent failure).

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_openbsd.go`
- **Purpose:** OpenBSD RAM and swap via `uvmexp`, syscall-backed buffer cache stats, and `swapctl`.
- **Important symbols/config:** `GetPageSizeWithContext`, `VirtualMemoryWithContext`, `SwapMemoryWithContext`, `Bcachestats` decoding.
- **Dependencies:** `unix.SysctlUvmexp`; `common.CallSyscall`; arch-specific `Bcachestats` layout files.
- **Integration role:** Combines VM counters with buffer cache to populate `Cached/Buffers`.
- **Risks/study notes:** Binary decode depends on exact struct size/endianness constants; `swapctl` command errors are swallowed (returns empty stats nil error).

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_openbsd_386.go`
- **Purpose:** Generated OpenBSD/386 constants and `Bcachestats` layout for syscall decode.
- **Important symbols/config:** `CTLVfs`, `VfsGeneric`, `VfsBcacheStat`, `sizeOfBcachestats`, `Bcachestats`.
- **Dependencies:** Used by `mem_openbsd.go`.
- **Integration role:** Architecture ABI binding layer.
- **Risks/study notes:** Generated file; must stay in sync with kernel headers/tooling.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_openbsd_amd64.go`
- **Purpose:** Generated OpenBSD/amd64 `Bcachestats` ABI mapping.
- **Important symbols/config:** Same constants; amd64-specific `sizeOfBcachestats` and struct shape.
- **Dependencies:** `mem_openbsd.go` binary decode.
- **Integration role:** Required for correct amd64 syscall payload parsing.
- **Risks/study notes:** ABI drift risk if kernel struct changes without regen.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_openbsd_arm.go`
- **Purpose:** Generated OpenBSD/arm `Bcachestats` layout/constants.
- **Important symbols/config:** includes additional fields (`Highflips/Highflops/Dmaflips`) vs amd64.
- **Dependencies:** `mem_openbsd.go`.
- **Integration role:** Arch-specific decode contract.
- **Risks/study notes:** Same regeneration/sync requirements as other generated ABI files.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_openbsd_arm64.go`
- **Purpose:** Generated OpenBSD/arm64 ABI mapping for buffer cache stats.
- **Important symbols/config:** constants + `Bcachestats` with extended fields.
- **Dependencies:** consumed by OpenBSD runtime code.
- **Integration role:** Enables `common.CallSyscall` output to decode safely on arm64.
- **Risks/study notes:** Must match kernel layout exactly.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_openbsd_riscv64.go`
- **Purpose:** Generated OpenBSD/riscv64 `Bcachestats` mapping.
- **Important symbols/config:** same constants/struct family as arm/arm64/386 variant.
- **Dependencies:** `mem_openbsd.go`.
- **Integration role:** RISC-V OpenBSD support for buffer-cache-based memory stats.
- **Risks/study notes:** ABI mismatch would corrupt decoded values.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_plan9.go`
- **Purpose:** Plan 9 memory/swap implementation via `plan9stats`.
- **Important symbols/config:** `ReadMemStats` with `HOST_ROOT`; computes totals/used/free and swap.
- **Dependencies:** `github.com/lufia/plan9stats`; env var `HOST_ROOT`.
- **Integration role:** Provides functional Plan9 backend; `SwapDevices` remains unimplemented.
- **Risks/study notes:** Behavior depends on `HOST_ROOT` correctness; sparse field coverage vs Linux/Windows.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_solaris.go`
- **Purpose:** Solaris memory implementation (minimal), zone-aware; swap device listing via `swap -l`.
- **Important symbols/config:** `zoneName`, `globalZoneMemoryCapacity`, `globalZoneFreeMemory`, `nonGlobalZoneMemoryCapacity`, `parseSwapsCommandOutput`.
- **Dependencies:** commands `zonename`, `prtconf`, `pagesize`, `kstat`, `swap`; `go-sysconf`.
- **Integration role:** Distinguishes global/non-global zones for total memory semantics.
- **Risks/study notes:** Heavy reliance on command output regex/field formats; `SwapMemory` not implemented; parser field-count checks also look off-by-one for malformed rows.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/mem/mem_windows.go`
- **Purpose:** Main Windows provider for virtual memory, swap summary, and per-pagefile device stats.
- **Important symbols/config:** lazy procs (`GlobalMemoryStatusEx`, `GetPerformanceInfo`, `EnumPageFilesW`), `memoryStatusEx`, `performanceInformation`, callback `pEnumPageFileCallbackW`.
- **Dependencies:** `golang.org/x/sys/windows`; PDH performance counter (`\Paging File(_Total)\% Usage`); `unsafe/syscall`.
- **Integration role:** Supplies standard `VirtualMemoryStat`, estimated `SwapMemoryStat`, and enumerated `SwapDevice` list.
- **Risks/study notes:** Swap totals are inferred (`commitLimit - physicalTotal`) plus PDH percentage, so semantics may differ from other OSes. API return checks are correctly defensive.

