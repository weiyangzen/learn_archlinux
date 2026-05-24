# Research: sources/virtualization-containers/moby/daemon/internal/libcontainerd/types/types_windows.go

Source group: `group-032469-efae4960f3fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [types.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/internal/libcontainerd/types/types.go)

- **Purpose**: Defines the cross-platform abstraction layer between Moby daemon internals and containerd runtime objects/events.
- **Important symbols/configuration**:
  - `EventType` constants (`exit`, `oom`, `exec-started`, etc.) define normalized daemon event vocabulary.
  - `EventInfo` carries event payload (`ContainerID`, `ProcessID`, `Pid`, `ExitCode`, `ExitedAt`, `Error`).
  - `Backend` interface exposes callback contract: `ProcessEvent(...)`.
  - Core runtime interfaces: `Client`, `Container`, `Task`, `Process`.
  - `StdioCallback` abstracts stdio attach behavior via `cio.DirectIO`.
- **Dependencies**:
  - `containerd/v2/client` for runtime objects (`ExitStatus`, `Status`, `ProcessInfo`, container opts/version).
  - `containerd/v2/pkg/cio` for IO wiring.
  - OCI runtime spec (`specs-go`) for container/process specs.
  - `context`, `syscall`, `time` from stdlib.
- **Integration role**:
  - This is the contract package used by higher daemon layers so they can operate against libcontainerd without binding directly to platform/runtime-specific concrete types.
  - Enables consistent lifecycle operations: create/start/exec/pause/resume/kill/delete/stats/checkpoint/resource update.
- **Risks**:
  - Heavy use of `any` (`runtimeOptions`, stats/resources platform adapters elsewhere) weakens compile-time guarantees.
  - Event handling correctness depends on backend implementations honoring `ProcessEvent` semantics.
  - Attach path warns about single reader; misuse can cause IO races/duplication.
- **Study notes**:
  - Treat this file as the “API boundary” for daemon↔containerd interaction.
  - Map each interface method to its concrete implementation package when tracing behavior.

## [types_linux.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/internal/libcontainerd/types/types_linux.go)

- **Purpose**: Linux-specific type bindings for stats/resources/checkpoints under the shared `types` API.
- **Important symbols/configuration**:
  - `Summary` is intentionally empty (`not used on linux`).
  - `Stats` stores `Read` timestamp plus `Metrics any` (expected cgroup v1/v2 metrics structs).
  - `InterfaceToStats(read, v)` wraps raw metrics into `*Stats`.
  - `Resources` is a type alias to `specs.LinuxResources`.
  - `Checkpoints` is empty here.
- **Dependencies**:
  - OCI `specs-go` for Linux resource schema.
  - cgroup metrics types are referenced by comment (not imported directly).
- **Integration role**:
  - Provides Linux compile-time specialization while keeping shared interfaces in `types.go` unchanged.
  - `Resources` alias allows task resource updates to pass OCI-native Linux payloads.
- **Risks**:
  - `Metrics any` can carry unexpected types unless callers enforce the expected cgroup structs.
  - Empty `Summary`/`Checkpoints` indicate feature surface exists but may be no-op or externally implemented.
- **Study notes**:
  - Verify where `InterfaceToStats` is called and what concrete metric type is passed on each cgroup mode.
  - Check how empty checkpoint types are interpreted by higher layers.

## [types_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/internal/libcontainerd/types/types_windows.go)

- **Purpose**: Windows-specific type bindings for process summary, stats, resources, and checkpoint metadata.
- **Important symbols/configuration**:
  - `Summary` is aliased to `options.ProcessDetails` (runhcs shim options package).
  - `Stats` holds `Read` and `HCSStats *hcsshim.Statistics`.
  - `InterfaceToStats(read, v)` performs `v.(*hcsshim.Statistics)` assertion.
  - `Resources` is an empty struct (resource update model differs from Linux path).
  - `Checkpoint`/`Checkpoints` expose named checkpoint list shape (comment notes checkpoint not supported).
- **Dependencies**:
  - `github.com/Microsoft/hcsshim` for Windows container stats.
  - `containerd-shim-runhcs-v1/options` for process detail schema.
- **Integration role**:
  - Adapts Windows runtime/shim data into the same shared daemon-facing interfaces.
  - Preserves cross-platform API compatibility while carrying Windows-native payloads.
- **Risks**:
  - Direct type assertion in `InterfaceToStats` can panic if upstream passes wrong type.
  - Checkpoint structs exist despite “not supported” comment, so callers must not assume functionality from presence alone.
  - Empty `Resources` may mask unsupported/ignored update semantics if not validated upstream.
- **Study notes**:
  - Audit call sites for safe type flow into `InterfaceToStats`.
  - Trace whether checkpoint/resource operations are gated by OS capability checks before invocation.

