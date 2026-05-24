# Research: sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/ginkgo/automaxprocs/cpu_quota_unsupported.go

Source group: `group-035380-d0079c86a3f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `README.md`
- **Purpose:** Documents that this directory is a lightly modified vendored copy of `uber-go/automaxprocs`.
- **Important configuration/context:** Temporary compatibility shim for Go 1.24 container `maxprocs` autodetection behavior; planned removal after Go 1.26 while support for Go 1.24 is dropped.
- **Dependencies:** Conceptual dependency on upstream `uber-go/automaxprocs` behavior and Go runtime `GOMAXPROCS` semantics.
- **Integration role:** Explains why Ginkgo vendors this logic internally instead of relying on platform defaults.
- **Risks:** Technical debt from divergence vs upstream; removal timing tied to toolchain support policy.
- **Study notes:** Track Go version support matrix in this repo before deleting this subtree.

## `automaxprocs.go`
- **Purpose:** Entry-point logic that auto-sets `runtime.GOMAXPROCS` at package init.
- **Important symbols/configuration:** `init() -> Set()`, `_maxProcsKey="GOMAXPROCS"`, `config{procs, minGOMAXPROCS=1, roundQuotaFunc}`.
- **Dependencies:** `os.LookupEnv`, `runtime.GOMAXPROCS`, `CPUQuotaToGOMAXPROCS`, `DefaultRoundFunc`, `CPUQuotaStatus`.
- **Integration role:** Central policy gate: respects explicit `GOMAXPROCS`; otherwise derives value from cgroup quota.
- **Risks:** Global side effect at import time; behavior depends on import order and environment; errors from quota discovery propagate from `Set()`.
- **Study notes:** `Set()` is intentionally no-op when quota undefined or env var already set.

## `cgroup.go`
- **Purpose:** Minimal abstraction for cgroup file access in Linux (`CGroup` path + param readers).
- **Important symbols/configuration:** `CGroup.path`, `ParamPath`, `readFirstLine`, `readInt`.
- **Dependencies:** `os.Open`, `bufio.Scanner`, `filepath.Join`, `strconv.Atoi`.
- **Integration role:** Shared low-level reader used by cgroup v1 quota logic.
- **Risks:** Only first-line parsing; scanner token-size defaults; parse failures bubble up as hard errors.
- **Study notes:** `io.ErrUnexpectedEOF` used to signal empty files distinctly.

## `cgroups.go`
- **Purpose:** Builds cgroup v1 subsystem map and computes CPU quota from CFS files.
- **Important symbols/configuration:** subsystem constants (`cpu`, `cpuacct`, etc.), param names (`cpu.cfs_quota_us`, `cpu.cfs_period_us`), proc paths.
- **Dependencies:** `parseCGroupSubsystems`, `parseMountInfo`, `MountPoint.Translate`, `CGroup.readInt`.
- **Integration role:** Implements `CPUQuota()` for v1, feeding `CPUQuotaToGOMAXPROCS`.
- **Risks:** Requires accurate mountinfo/cgroup parsing; missing `cpu` subsystem yields “undefined quota” (not error); only supports CFS-style v1 files.
- **Study notes:** `CPUQuota()` returns tuple `(quota, defined, err)` with `defined=false` on unset/missing cases.

## `cgroups2.go`
- **Purpose:** cgroup v2 detection and CPU quota extraction from `cpu.max`.
- **Important symbols/configuration:** `_cgroupv2FSType="cgroup2"`, mountpoint `/sys/fs/cgroup`, `cpu.max`, default period `100000`, quota sentinel `"max"`, `ErrNotV2`.
- **Dependencies:** `parseMountInfo`, `parseCGroupSubsystems`, filesystem read of `cpu.max`, string/int parsing.
- **Integration role:** Preferred query path in Linux; used first by `newQueryer()` before fallback to v1.
- **Risks:** Strict format expectations (`1` or `2` fields); period `0` treated as error; assumes canonical v2 mountpoint path.
- **Study notes:** Detects v2 via subsystem ID `0` in `/proc/self/cgroup` plus mountinfo check.

## `cpu_quota_linux.go`
- **Purpose:** Linux-specific conversion from cgroup quota to effective `GOMAXPROCS`.
- **Important symbols/configuration:** `CPUQuotaToGOMAXPROCS(minValue, round)`, `queryer` interface, injectable vars `_newCgroups2/_newCgroups/_newQueryer`.
- **Dependencies:** `newQueryer()`, `DefaultRoundFunc`, `ErrNotV2`, v1/v2 `CPUQuota()` implementations.
- **Integration role:** Bridge between quota readers and runtime-setting policy in `Set()`.
- **Risks:** Floor-rounding may underutilize fractional quota; min clamp may hide very low quota realities; queryer selection errors stop auto-configuration.
- **Study notes:** Injection variables strongly suggest testability hooks for mocking environment behavior.

## `cpu_quota_unsupported.go`
- **Purpose:** Non-Linux stub for API compatibility.
- **Important symbols/configuration:** build tag `!linux`; `CPUQuotaToGOMAXPROCS` returns `(-1, CPUQuotaUndefined, nil)`.
- **Dependencies:** none beyond shared type definitions.
- **Integration role:** Ensures package compiles cross-platform while disabling quota logic.
- **Risks:** Silent no-op on unsupported OS may surprise callers expecting explicit error.
- **Study notes:** Combined with `Set()`, this results in effectively unchanged `GOMAXPROCS` outside Linux.

## `errors.go`
- **Purpose:** Defines custom parse/translation error types for cgroup and mount parsing.
- **Important symbols/configuration:** `cgroupSubsysFormatInvalidError`, `mountPointFormatInvalidError`, `pathNotExposedFromMountPointError`.
- **Dependencies:** `fmt.Sprintf`.
- **Integration role:** Provides clearer error diagnostics from parsing and mount path translation layers.
- **Risks:** Errors are string-only (no typed fields exported), so external matching is limited unless using concrete types within package.
- **Study notes:** Useful when investigating failures on unusual `/proc` formats (containers/WSL/custom kernels).

## `mountpoint.go`
- **Purpose:** Parses `/proc/*/mountinfo` lines into structured `MountPoint` and translates paths from mount-root space.
- **Important symbols/configuration:** field index constants, optional-field separator `-`, `NewMountPointFromLine`, `Translate`, `parseMountInfo`.
- **Dependencies:** `strings.Split/SplitN`, `strconv.Atoi`, `filepath.Rel/Join`, `bufio.Scanner`, `os.Open`.
- **Integration role:** Core infrastructure used by both cgroup v1 and v2 discovery.
- **Risks:** Parsing complexity around optional fields and embedded spaces; malformed lines abort entire parse; translation rejects non-descendant paths.
- **Study notes:** The `SplitN` re-parse is explicitly to handle mountinfo edge cases (e.g., WSL super options with spaces).

## `runtime.go`
- **Purpose:** Shared runtime-level enums and default rounding policy.
- **Important symbols/configuration:** `CPUQuotaStatus` enum (`Undefined`, `Used`, `MinUsed`), `DefaultRoundFunc = floor`.
- **Dependencies:** `math.Floor`.
- **Integration role:** Status signaling used by quota conversion and caller policy decisions.
- **Risks:** Floor rounding biases downward; small quotas can become zero before min clamp (handled upstream with min=1 in `Set()`).
- **Study notes:** Keep status semantics in mind when adding logging/observability around auto-tuning.

## `subsys.go`
- **Purpose:** Parses `/proc/*/cgroup` subsystem lines and builds lookup map.
- **Important symbols/configuration:** separators `:` and `,`, `CGroupSubsys{ID, Subsystems, Name}`, `parseCGroupSubsystems`.
- **Dependencies:** `os.Open`, `bufio.Scanner`, `strings.SplitN`, `strconv.Atoi`.
- **Integration role:** Supplies subsystem-to-path mapping for both v1 and v2 selection logic.
- **Risks:** Parse strictness can fail on unexpected line formats; map keyed by subsystem means later entries overwrite earlier ones if duplicated.
- **Study notes:** v2 detection relies on parsed entry with `ID == 0`; this file is foundational for that branch decision.

