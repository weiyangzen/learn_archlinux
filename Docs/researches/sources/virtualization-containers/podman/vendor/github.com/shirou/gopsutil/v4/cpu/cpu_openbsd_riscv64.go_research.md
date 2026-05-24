# Research: sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_openbsd_riscv64.go

Source group: `group-035472-0ac1533b1c9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu.go`
- **Purpose:** Cross-platform core API/types (`TimesStat`, `InfoStat`) plus CPU percent math shared by all OS backends.
- **Important symbols/config:** `lastCPUPercent` cache + mutex; `PercentWithContext`; `calculateBusy`; Linux-specific guest-time subtraction in `getAllBusy`; `init()` preloads last snapshots.
- **Dependencies:** `internal/common` (`Sleep`, `Invoker`), `runtime`, `math`, `sync`, `time`.
- **Integration role:** Front-door logic; delegates raw counters to OS-specific `TimesWithContext` and converts deltas into usage percentages.
- **Risks:** Global mutable cache can surprise callers using `Percent(0, ...)` from multiple subsystems; init-time sampling errors are ignored; mismatch in CPU list lengths returns hard error.
- **Study notes:** Percent is delta-based, not instantaneous; `interval<=0` means “since last call” semantics.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_aix.go`
- **Purpose:** Thin AIX wrappers exposing contextless `Times`/`Info`.
- **Important symbols/config:** Build tag `aix`; delegates to `*WithContext`.
- **Dependencies:** `context`.
- **Integration role:** API compatibility layer.
- **Risks:** None beyond backend behavior.
- **Study notes:** Real logic is split by cgo/non-cgo files.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_aix_cgo.go`
- **Purpose:** AIX implementation via `perfstat` cgo bindings.
- **Important symbols/config:** `TimesWithContext`, `InfoWithContext`, `CountsWithContext`; `logical` uses `NCpusCfg`, physical uses `OnlineVCpus`.
- **Dependencies:** `github.com/power-devops/perfstat`.
- **Integration role:** Preferred AIX backend when cgo enabled.
- **Risks:** “Physical” count maps to virtual CPU semantics in LPAR contexts; perfstat availability/permissions.
- **Study notes:** Time values are copied directly from perfstat fields (not shell parsing).

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_aix_nocgo.go`
- **Purpose:** AIX fallback without cgo, parsing command outputs (`sar`, `prtconf`).
- **Important symbols/config:** Header/value alignment workaround for `sar -u -P ALL`; unit normalization for MHz/GHz/KHz.
- **Dependencies:** `internal/common` invoker, `strconv`, `strings`.
- **Integration role:** Keeps AIX support in pure-Go builds.
- **Risks:** Fragile parsing against locale/output format changes; hardcoded line offsets can break on OS version differences.
- **Study notes:** Returns `ErrNotImplementedError` on unexpected output shape instead of partial data.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_darwin.go`
- **Purpose:** macOS CPU times/info/counts using Mach + sysctl.
- **Important symbols/config:** `ClocksPerSec` from `SC_CLK_TCK`; `perCPUTimes` via `HostProcessorInfo`; `allCPUTimes` via `HostStatistics`; `InfoWithContext` aggregates multiple `machdep.cpu.*` keys.
- **Dependencies:** `internal/common` system libs, `golang.org/x/sys/unix`, `go-sysconf`, `unsafe`.
- **Integration role:** Primary Darwin backend; calls arch-specific `getFrequency()`.
- **Risks:** Unsafe pointer/slice handling and Mach memory deallocation correctness are critical; sysctl keys differ across Apple silicon vs Intel generations.
- **Study notes:** Flags are merged from `features`, `leaf7_features`, and `extfeatures`.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_darwin_arm64.go`
- **Purpose:** Apple Silicon frequency detection through IOKit/CoreFoundation.
- **Important symbols/config:** Process-lifetime library handles (`sync.Once`), scans `AppleARMIODevice` for `pmgr`, reads `voltage-states5-sram`.
- **Dependencies:** `internal/common` IOKit/CoreFoundation wrappers, `encoding/binary`, `unsafe`.
- **Integration role:** Supplies Darwin `getFrequency()` on `darwin && arm64`.
- **Risks:** Heavily implementation-dependent on private registry property layout; byte-offset assumptions may fail on future SoCs.
- **Study notes:** Intentional non-closing of libs avoids known crash/leak lifecycle issue (referenced upstream issue).

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_darwin_fallback.go`
- **Purpose:** Non-arm64 Darwin `getFrequency()` using `hw.cpufrequency`.
- **Important symbols/config:** Converts Hz to MHz.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Intel/mac fallback frequency provider.
- **Risks:** Rated/static frequency only (does not reflect turbo or throttling).
- **Study notes:** Simple, low-risk fallback path.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_dragonfly.go`
- **Purpose:** DragonFly BSD implementation for times/info/count.
- **Important symbols/config:** Parses `/var/run/dmesg.boot`; sysctl raw buffers mapped to `cpuTimes`; `ClocksPerSec` normalization.
- **Dependencies:** `unix` sysctl, `go-sysconf`, `internal/common`, `unsafe`, regex parsing.
- **Integration role:** OS backend conforming to common API.
- **Risks:** Dmesg parsing regex assumptions; unsafe struct casting requires exact arch struct layout.
- **Study notes:** Skips zeroed per-CPU entries (non-present CPUs).

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_dragonfly_amd64.go`
- **Purpose:** Defines DragonFly amd64 `cpuTimes` memory layout.
- **Important symbols/config:** Five `uint64` fields.
- **Dependencies:** None.
- **Integration role:** ABI contract for unsafe sysctl buffer decode.
- **Risks:** Any kernel layout mismatch breaks parsing silently.
- **Study notes:** Companion file to `cpu_dragonfly.go`.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_fallback.go`
- **Purpose:** Generic stub for unsupported OS targets.
- **Important symbols/config:** Build tag excludes all known supported OSes; `Times/Info` return `ErrNotImplementedError`; `Counts` uses `runtime.NumCPU`.
- **Dependencies:** `internal/common`, `runtime`.
- **Integration role:** Compile-time safety net.
- **Risks:** Consumers may treat empty stats as valid if they ignore error.
- **Study notes:** Ensures package remains buildable on niche platforms.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_freebsd.go`
- **Purpose:** FreeBSD CPU backend with sysctl + dmesg parsing.
- **Important symbols/config:** `parseDmesgBoot` extracts vendor/family/model/flags/core topology; per-cpu via `kern.cp_times`; total via `kern.cp_time`.
- **Dependencies:** `unix`, `go-sysconf`, `internal/common`, regex, `unsafe`.
- **Integration role:** Full FreeBSD implementation.
- **Risks:** Regex/dmesg format dependency; unsafe raw buffer decoding.
- **Study notes:** Returns one `InfoStat` per physical package (`cpuNum`), each carrying shared attributes.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_freebsd_386.go`
- **Purpose:** FreeBSD 386 `cpuTimes` layout.
- **Important symbols/config:** `uint32` fields.
- **Dependencies:** None.
- **Integration role:** Arch-specific ABI decode struct.
- **Risks:** Layout drift risk.
- **Study notes:** Matches 32-bit kernel counters.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_freebsd_amd64.go`
- **Purpose:** FreeBSD amd64 `cpuTimes` layout.
- **Important symbols/config:** `uint64` fields.
- **Dependencies:** None.
- **Integration role:** ABI decode struct.
- **Risks:** Same layout-coupling risk.
- **Study notes:** Used by unsafe casts in FreeBSD backend.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_freebsd_arm.go`
- **Purpose:** FreeBSD ARM `cpuTimes` layout.
- **Important symbols/config:** `uint32` fields.
- **Dependencies:** None.
- **Integration role:** ABI decode struct for ARM32.
- **Risks:** Kernel ABI mismatch risk.
- **Study notes:** Mirrors 32-bit counter width.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_freebsd_arm64.go`
- **Purpose:** FreeBSD ARM64 `cpuTimes` layout.
- **Important symbols/config:** `uint64` fields.
- **Dependencies:** None.
- **Integration role:** ABI decode struct for ARM64.
- **Risks:** Struct compatibility assumptions.
- **Study notes:** Paired with common FreeBSD parser logic.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_linux.go`
- **Purpose:** Linux implementation for times/info/counts with broad architecture handling.
- **Important symbols/config:** `parseStatLine` for `/proc/stat`; `InfoWithContext` parser for `/proc/cpuinfo`; `finishCPUInfo` overlays max freq from `/sys/.../cpuinfo_max_freq`; `armModelToModelName`; `riscvISAParse`; logical vs physical count heuristics.
- **Dependencies:** `internal/common`, `go-sysconf`, `filepath`, `strconv`, `strings`.
- **Integration role:** Most feature-complete backend; canonical source for Linux CPU metadata and counters.
- **Risks:** Parsing many variant key names across arches; physical-core detection heuristic may miscount on exotic topologies/containers; silently skips bad stat lines.
- **Study notes:** Time counters converted from jiffies using `ClocksPerSec`; guest/guest_nice are preserved for higher-level Linux-adjusted busy math.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_netbsd.go`
- **Purpose:** NetBSD backend via sysctl MIB calls.
- **Important symbols/config:** `CallSyscall` with `kernCpTime`; per-cpu loop using `hw.ncpu`; minimal `Info` from DMI sysctls.
- **Dependencies:** `internal/common`, `unix`, `go-sysconf`, `unsafe`.
- **Integration role:** NetBSD OS adapter.
- **Risks:** Times are not divided by `ClocksPerSec` in this file (semantic difference vs other OSes); DMI sysctls may be unavailable on some systems.
- **Study notes:** `CountsWithContext` defers to `runtime.NumCPU` rather than sysctl.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_netbsd_amd64.go`
- **Purpose:** NetBSD amd64 `cpuTimes` layout.
- **Important symbols/config:** `uint64` fields.
- **Dependencies:** None.
- **Integration role:** Unsafe decode contract.
- **Risks:** Kernel struct layout coupling.
- **Study notes:** Required by `cpu_netbsd.go`.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_netbsd_arm.go`
- **Purpose:** NetBSD ARM32 `cpuTimes` layout.
- **Important symbols/config:** `uint32` fields.
- **Dependencies:** None.
- **Integration role:** Unsafe decode contract.
- **Risks:** Same ABI drift concerns.
- **Study notes:** 32-bit counterpart.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_netbsd_arm64.go`
- **Purpose:** NetBSD ARM64 `cpuTimes` layout.
- **Important symbols/config:** `uint64` fields.
- **Dependencies:** None.
- **Integration role:** Unsafe decode contract.
- **Risks:** Same ABI drift concerns.
- **Study notes:** 64-bit counterpart.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_openbsd.go`
- **Purpose:** OpenBSD backend using sysctl and CPU online flags.
- **Important symbols/config:** `cpuStats` includes `Flags`; per-cpu path uses `KERN_CPUSTATS` and filters by `CPUSTATS_ONLINE`; total uses `KERN_CPTIME`.
- **Dependencies:** `internal/common`, `unix`, `go-sysconf`, `unsafe`.
- **Integration role:** OpenBSD adapter with online-CPU awareness.
- **Risks:** Unsafe buffer mapping and constants must match kernel headers; `CountsWithContext` uses `runtime.NumCPU` not online count.
- **Study notes:** Includes `Spin` field in struct but does not export it into `TimesStat`.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_openbsd_386.go`
- **Purpose:** OpenBSD 386 `cpuTimes` layout.
- **Important symbols/config:** `uint32` counters including `Spin`.
- **Dependencies:** None.
- **Integration role:** ABI decode support.
- **Risks:** Layout mismatch risk.
- **Study notes:** Aligns with OpenBSD 32-bit counter widths.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_openbsd_amd64.go`
- **Purpose:** OpenBSD amd64 `cpuTimes` layout.
- **Important symbols/config:** `uint64` counters including `Spin`.
- **Dependencies:** None.
- **Integration role:** ABI decode support.
- **Risks:** Same unsafe-layout dependency.
- **Study notes:** Used for total-time sysctl decode.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_openbsd_arm.go`
- **Purpose:** OpenBSD ARM32 `cpuTimes` layout.
- **Important symbols/config:** `uint32` fields.
- **Dependencies:** None.
- **Integration role:** ABI decode support.
- **Risks:** Same.
- **Study notes:** Mirrors other 32-bit OpenBSD layouts.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_openbsd_arm64.go`
- **Purpose:** OpenBSD ARM64 `cpuTimes` layout.
- **Important symbols/config:** `uint64` fields.
- **Dependencies:** None.
- **Integration role:** ABI decode support.
- **Risks:** Same.
- **Study notes:** Mirrors amd64 width.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_openbsd_riscv64.go`
- **Purpose:** OpenBSD riscv64 `cpuTimes` layout.
- **Important symbols/config:** `uint64` fields.
- **Dependencies:** None.
- **Integration role:** ABI decode support for riscv64.
- **Risks:** Same unsafe-layout dependency.
- **Study notes:** Enables riscv64 build support.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_plan9.go`
- **Purpose:** Plan 9 backend using `plan9stats`.
- **Important symbols/config:** Ignores `percpu` (documented BUG); reads CPU type/stats with optional `HOST_ROOT`.
- **Dependencies:** `github.com/lufia/plan9stats`, `internal/common`, `runtime`.
- **Integration role:** Minimal Plan 9 support for times/counts.
- **Risks:** No per-CPU breakdown; `InfoWithContext` unimplemented.
- **Study notes:** Time units already converted to seconds via `Duration.Seconds()`.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_solaris.go`
- **Purpose:** Solaris backend using external tools (`kstat`, `psrinfo`, `isainfo`) with parsers.
- **Important symbols/config:** `kstatSplit`; `parseProcessorInfo` regex with two topology formats (with/without HT); `parseISAInfo` sorts flags.
- **Dependencies:** `invoke.CommandWithContext`, `go-sysconf`, regex/string parsing.
- **Integration role:** Userland-command based Solaris implementation for times/info.
- **Risks:** Command output format fragility and locale sensitivity; partial metric mapping (e.g., swap omitted/unclear).
- **Study notes:** `TimesWithContext` aggregates maps for total mode; per-CPU uses CPU id labels from kstat.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/cpu/cpu_windows.go`
- **Purpose:** Windows backend for times/info/counts using Win32/Nt APIs, registry, SMBIOS, and processor groups.
- **Important symbols/config:** `perfInfo()` chooses `NtQuerySystemInformationEx` group-aware path; `getSystemLogicalProcessorInformationEx`; `getProcessorPowerInformation`; `getSMBIOSProcessorInfo`; logical/physical counts via processor groups and core relationships.
- **Dependencies:** `golang.org/x/sys/windows`, Windows registry, `internal/common` lazy procs, `unsafe`, `syscall`, `math/bits`.
- **Integration role:** High-complexity backend handling >64 CPU group topology and richer metadata assembly.
- **Risks:** Extensive unsafe pointer math and API-contract assumptions; race conditions with CPU hot-add can affect returned sizes; multiple fallbacks may produce partial metadata when some calls fail.
- **Study notes:** Per-core times are derived from NT system perf info (100ns units scaled by `ClocksPerSec`); package-level `InfoStat` gathers vendor/model from registry and family/processor ID from SMBIOS.

