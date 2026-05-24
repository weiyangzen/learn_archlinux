# Research: sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-spec/specs-go/version.go

Source group: `group-035427-096a4909d2f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.go` — OCI Runtime Configuration Schema (`specs.Spec` and related types)

- **Purpose**: Defines the full in-memory/JSON schema for `config.json` in OCI bundles. It is a type contract, not an enforcement layer.
- **Important symbols/config**:
  - Root object: `Spec` (`ociVersion`, `process`, `root`, `mounts`, `hooks`, platform blocks like `linux`, `windows`, `vm`, `freebsd`, etc.).
  - Process/runtime behavior: `Process`, `User`, `LinuxCapabilities`, `POSIXRlimit`, `Scheduler`, `LinuxIOPriority`, `CPUAffinity`.
  - Isolation/resources: `Linux`, `LinuxResources`, `LinuxSeccomp`, namespace/device/cgroup structs, memory/cpu/blockio/rdma/hugepage structs.
  - Cross-platform blocks: `Solaris`, `Windows`, `VM`, `ZOS`, `FreeBSD` and their subordinate types.
  - Security-sensitive enums/constants: seccomp actions/operators/architectures, scheduler policies/flags, namespace types.
- **Dependencies**:
  - Direct stdlib dependency: `os` (`os.FileMode` for device mode fields).
  - Heavy internal dependency graph across types in the same package via pointers/slices/maps and JSON tags.
- **Integration role**:
  - Central model consumed by runtimes/orchestrators (here, vendored into Podman) for marshal/unmarshal and for passing OCI-compatible settings across components.
  - `platform:"..."` struct tags indicate intended OS scope for fields (metadata for consumers/tooling; not automatic runtime validation by Go itself).
- **Risks / gotchas**:
  - No intrinsic validation of incompatible combinations, units, ranges, or platform misuse; callers must validate.
  - Extensive optional pointer fields (`*int64`, `*bool`, etc.) make “unset vs zero” semantics easy to mishandle.
  - Deprecated fields (`Hooks.Prestart`, `LinuxMemory.Kernel`) may still appear; compatibility handling is required.
  - Security-critical defaults (capabilities/seccomp/device rules) depend on higher-level policy, not this file.
- **Study notes**:
  - Read this as a schema map: start at `Spec`, then follow platform-specific branches.
  - Track JSON keys carefully; these are the wire contract.
  - For behavior, pair with OCI runtime-spec docs and runtime-specific validation/execution code.

## `state.go` — OCI Runtime State and Process-State Schema

- **Purpose**: Defines runtime state payloads (`state` command output and process-state metadata).
- **Important symbols/config**:
  - Lifecycle enum: `ContainerState` with `creating`, `created`, `running`, `stopped`.
  - Runtime state struct: `State` (`ociVersion`, `id`, `status`, `pid`, `bundle`, `annotations`).
  - FD naming constant: `SeccompFdName = "seccompFd"`.
  - Exec/process state: `ContainerProcessState` (`fds`, `pid`, `metadata`, nested `state`).
- **Dependencies**:
  - No imports; pure type/constant definitions in `specs` package.
- **Integration role**:
  - Shared contract between OCI runtimes and clients/tools for querying container/process status and passing out-of-band FDs (notably seccomp notify).
- **Risks / gotchas**:
  - State transitions are not enforced here; consumers must handle invalid/stale transitions.
  - `pid` may be omitted/0 depending on state timing; code must not assume presence.
  - FD name/index coupling (`Fds[]` vs `SCM_RIGHTS` order) is protocol-sensitive and error-prone.
- **Study notes**:
  - Treat `State` as observable runtime snapshot, not desired configuration.
  - When debugging exec/seccomp flows, track `ContainerProcessState.Fds` and `SeccompFdName` together.

## `version.go` — Spec Version Declaration for This Vendored Package

- **Purpose**: Publishes the OCI spec version supported by these Go types.
- **Important symbols/config**:
  - Version components: `VersionMajor = 1`, `VersionMinor = 3`, `VersionPatch = 0`, `VersionDev = ""`.
  - Computed string: `Version = fmt.Sprintf("%d.%d.%d%s", ...)` → currently `1.3.0`.
- **Dependencies**:
  - Stdlib `fmt` only.
- **Integration role**:
  - Used by callers to set/report `ociVersion` consistently with the vendored schema set.
- **Risks / gotchas**:
  - Vendored copy can drift from upstream runtime-spec; verify before assuming latest OCI behavior/features.
  - `VersionDev` suffix handling matters for pre-release/dev branches.
- **Study notes**:
  - Check this file first when reconciling feature availability across runtimes and OCI docs.

