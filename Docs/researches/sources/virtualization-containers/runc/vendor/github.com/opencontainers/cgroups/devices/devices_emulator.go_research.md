# Research: sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/devices/devices_emulator.go

Source group: `group-037113-83d2a77b5038`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/devices/devicefilter.go`
- Purpose: Compiles OCI/cgroup device rules into an eBPF `CGroupDevice` program (`asm.Instructions`) plus license string.
- Important symbols/config: `deviceFilter`, `program.init`, `appendRule`, `finalize`, `acceptBlock`, `license = "Apache"`, block labels `block-N`.
- Dependencies: `github.com/cilium/ebpf/asm`, `golang.org/x/sys/unix` BPF constants, `devices/config` rules; relies on local `emulator` for rule normalization.
- Integration role: Used by cgroup v2 path (`setV2`) to enforce device policy via eBPF while preserving cgroup v1 semantics/hardening.
- Risks: Internal consistency checks fail if emulator output is unexpected; wildcard handling assumes only leading policy-switch rule; minor validation error message reports `rule.Major` (likely typo) on minor overflow.
- Study notes: Register usage maps `bpf_cgroup_dev_ctx` fields into `R2..R5`; each rule is a short-circuit match block ending in immediate accept/deny return.

### `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/devices/devices.go`
- Purpose: Package bootstrap wiring.
- Important symbols/config: `init()` assigns `cgroups.DevicesSetV1`, `cgroups.DevicesSetV2`, and `systemd.GenerateDeviceProps`.
- Dependencies: `opencontainers/cgroups`, `opencontainers/cgroups/systemd`.
- Integration role: Side-effect import enables device support across manager implementations.
- Risks: If this package is not imported, device handlers are unset.
- Study notes: Minimal file, but critical for runtime registration.

### `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/devices/devices_emulator.go`
- Purpose: Emulates cgroup v1 device rule semantics, parses `devices.list`, and computes minimal transition rule sets.
- Important symbols/config: `emulator{defaultAllow,rules}`, `Apply`, `allow`, `deny`, `addRule`, `rmRule`, `Transition`, `Rules`, `parseLine`, wildcard guards.
- Dependencies: `devices/config` types and permission set algebra (`Union`, `Difference`, `Intersection`, validity checks).
- Integration role: Core normalization/compatibility engine used by v1 writes, systemd property synthesis, and v2 eBPF rule cleanup.
- Risks: Blacklist reconstruction from `devices.list` is lossy by design; wildcard hole-punching is rejected to avoid unsafe false confidence; behavior depends on precise permission algebra correctness.
- Study notes: Transition algorithm is deterministic (sorted entries) and minimizes disruptive resets unless mode change/unknown blacklist state forces a wildcard reset rule.

### `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/devices/ebpf_linux.go`
- Purpose: Queries existing cgroup-device BPF programs, feature-detects replace support, attaches new filter, and detaches old filters.
- Important symbols/config: `findAttachedCgroupDeviceFilters`, `haveBpfProgReplace` (`sync.Once` cached), `loadAttachCgroupDeviceFilter`, `BPF_F_ALLOW_MULTI`, replace anchor logic.
- Dependencies: `cilium/ebpf`, `cilium/ebpf/link`, raw `unix.Syscall` for `BPF_PROG_QUERY`, `logrus`.
- Integration role: Execution backend for v2 enforcement (`setV2`) after filter bytecode generation.
- Risks: Best-effort `RLIMIT_MEMLOCK` raise may fail silently; inaccessible old programs are skipped (LSM policy), which can obscure full state; detach failures can leave mixed old/new filters; TODO notes fail-open concern on rollback.
- Study notes: Replace path is only used when exactly one old program exists and kernel supports replace semantics.

### `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/devices/systemd.go`
- Purpose: Converts OCI device rules into systemd D-Bus properties (`DevicePolicy`, `DeviceAllow`).
- Important symbols/config: `systemdProperties`, `deviceAllowEntry`, `allowAllDevices`, `groupPrefix`, `findDeviceGroup`, `sdVer` handling (<240 vs >=240).
- Dependencies: `go-systemd/dbus`, `godbus/dbus`, local emulator, `/proc/devices`, filesystem presence checks for old systemd path-based parsing.
- Integration role: systemd cgroup driver bridge when direct cgroup rule writing is mediated by unit properties.
- Risks: systemd lacks blacklist semantics; unsupported `*:minor` rules are temporarily ignored; pre-v240 behavior depends on host device nodes/group names and may drop intended rules.
- Study notes: Always emits reset semantics (`DeviceAllow` empty + `DevicePolicy strict`) before appending computed allow-list.

### `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/devices/v1.go`
- Purpose: Applies device policy on cgroup v1 files with minimal transition writes and post-check validation.
- Important symbols/config: `setV1`, `loadEmulator`, `buildEmulator`, `testingSkipFinalCheck`.
- Dependencies: `cgroups.ReadFile/WriteFile`, local emulator transition logic, `moby/sys/userns`.
- Integration role: v1 enforcement entrypoint registered in `devices.go`.
- Risks: Final precise equality check only reliable for whitelist mode; blacklist validation is mode-only; user namespace short-circuit means no enforcement there.
- Study notes: Transition writes target `devices.allow`/`devices.deny` per computed delta, reducing disruptive policy churn.

### `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/devices/v2.go`
- Purpose: Applies device policy on cgroup v2 via eBPF program generation + attach.
- Important symbols/config: `setV2`, `canSkipEBPFError`, `isRWM`.
- Dependencies: local `deviceFilter` + `loadAttachCgroupDeviceFilter`, `unix.Open` dir FD, `userns` detection.
- Integration role: v2 enforcement entrypoint registered in `devices.go`; governs whether eBPF attach errors are fatal.
- Risks: Error skipping can allow degraded enforcement for permissive allow-only rule sets; `canSkipEBPFError` uses per-rule heuristics and may be conservative/inexact when permissions are split across rules.
- Study notes: Fatality policy is intentionally stricter when any deny rule or partial permission rule exists.

