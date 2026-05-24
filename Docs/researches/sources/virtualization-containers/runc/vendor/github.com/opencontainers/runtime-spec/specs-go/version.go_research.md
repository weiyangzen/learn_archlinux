# Research: sources/virtualization-containers/runc/vendor/github.com/opencontainers/runtime-spec/specs-go/version.go

Source group: `group-037122-46418d65f04e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.go` (OCI runtime spec schema surface)

- **Purpose**: Defines the bulk of OCI runtime configuration types (`Spec`, `Process`, `Linux`, `Windows`, `VM`, `FreeBSD`, etc.) used to serialize/deserialize `config.json`-style container specs.
- **Important symbols/configuration**:
  - `Spec` is the top-level document, with cross-platform fields plus platform-specific blocks (`Linux`, `Windows`, `Solaris`, `VM`, `ZOS`, `FreeBSD`).
  - Heavy use of `json` tags + `omitempty`; pointer fields distinguish “unset” vs “explicit zero” for many resource/security knobs.
  - Security-critical structures: `LinuxCapabilities`, `LinuxSeccomp`, device cgroup rules, namespace settings, hooks.
  - Resource model coverage: CPU/memory/pids/block I/O/network/rdma/hugepages/intel RDT/mempolicy.
  - Lifecycle hooks include deprecated `Prestart` and newer split (`CreateRuntime`, `CreateContainer`, `StartContainer`).
- **Dependencies**:
  - Direct imports: `os` (for `os.FileMode` in device structs).
  - Intra-package dependencies: many enums/constants and sibling structs in same `specs` package; this file is the core type graph.
- **Integration role**:
  - Acts as the typed contract between runtime tooling (like runc) and OCI bundle JSON.
  - Vendor copy in `runc` means runtime behavior depends on this schema version and field set.
- **Risks / pitfalls**:
  - Platform tags (`platform:"linux"` etc.) are metadata only; invalid cross-platform combinations can still be constructed unless validated elsewhere.
  - Deprecated/legacy fields (`Prestart`, memory `Kernel`) may be silently ignored by newer kernels/runtimes.
  - Pointer + `omitempty` semantics can cause subtle policy drift (unset vs explicit zero/false).
  - Free-form string fields for capabilities, seccomp names, mount options, namespace paths rely on external validation.
- **Study notes**:
  - Read this as a schema, not behavior; enforcement happens in runtime code.
  - Map each security/resource field to kernel/runtime enforcement path when auditing.
  - Track spec evolution points here first (new enums/fields usually appear in this file).

## `state.go` (runtime state payload types)

- **Purpose**: Defines OCI state exchange objects for container lifecycle/status reporting (`State`) and exec/process state passing (`ContainerProcessState`).
- **Important symbols/configuration**:
  - `ContainerState` enum-like strings: `creating`, `created`, `running`, `stopped`.
  - `State` includes `ociVersion`, container `id`, `status`, host `pid`, bundle path, annotations.
  - `SeccompFdName = "seccompFd"` names the seccomp notify FD in process-state FD arrays.
  - `ContainerProcessState` carries FD name mapping (`Fds`), pid, metadata, and embedded `State`.
- **Dependencies**:
  - No imports; relies on types/constants in same package.
- **Integration role**:
  - Used for runtime CLI/API state output and for passing structured state during process exec/notify flows.
  - Bridges runtime internals with OCI-compatible external consumers.
- **Risks / pitfalls**:
  - `Status` is string-backed; unknown values may appear if producers/consumers drift versions.
  - `Pid` can be omitted/zero depending on lifecycle stage; consumers must not assume presence.
  - FD-name/index mapping in `ContainerProcessState.Fds` is positional and error-prone if reordered.
- **Study notes**:
  - Treat these as protocol payloads; verify compatibility at producer/consumer boundaries.
  - For seccomp-notify integrations, confirm `SeccompFdName` matching is exact.

## `version.go` (spec version constants)

- **Purpose**: Declares the runtime-spec version supported by this vendored package and composes it into a version string.
- **Important symbols/configuration**:
  - `VersionMajor = 1`, `VersionMinor = 3`, `VersionPatch = 0`, `VersionDev = ""`.
  - `Version` is computed via `fmt.Sprintf("%d.%d.%d%s", ...)`, yielding `1.3.0`.
- **Dependencies**:
  - Direct import: `fmt`.
- **Integration role**:
  - Provides canonical `ociVersion` value used by state/spec structures and compatibility checks.
  - Anchors this vendored copy to OCI Runtime Spec 1.3.0 semantics.
- **Risks / pitfalls**:
  - Vendor lag risk: runtime may parse fields beyond what this version advertises, or miss newer spec additions.
  - `VersionDev` suffix handling can affect strict version comparisons if non-empty in dev branches.
- **Study notes**:
  - When auditing compatibility bugs, compare this value with upstream `runtime-spec` and runtime validation logic.
  - Version constant updates are low-effort but high-impact for interoperability signaling.

