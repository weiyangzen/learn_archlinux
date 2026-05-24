# Research: sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-spec/specs-go/version.go

Source group: `group-028936-1adbe2dd980e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-spec/specs-go/config.go`

- **Purpose:** Defines the OCI runtime configuration schema (`Spec`) and nearly all platform/resource/security sub-objects used to serialize/deserialize `config.json`.
- **Important symbols/configuration:**  
  - `Spec` root object with cross-platform fields plus platform-specific branches: `Linux`, `Windows`, `Solaris`, `VM`, `ZOS`, `FreeBSD`.  
  - Process/runtime control types: `Process`, `User`, `Root`, `Mount`, `Hooks`, `Scheduler`, `LinuxCapabilities`, `LinuxSeccomp`, `LinuxResources`.  
  - Large enum/constant sets encode allowed values: namespace types, seccomp actions/operators/arches/flags, scheduler policies/flags, memory-policy modes/flags, I/O priority classes, FreeBSD sharing modes.  
  - JSON tags and `platform:"..."` tags are key compatibility metadata; pointer fields (`*T`) represent optional values.
- **Dependencies:** Only direct import is `os` for `os.FileMode` in device structs; otherwise this file is self-contained type definitions.
- **Integration role:** Serves as the canonical typed contract between containerd/runtime code and OCI bundle config files. Runtime components map these structs to kernel/container runtime operations (namespaces, cgroups, seccomp, mounts, hooks, Windows/VM isolation settings).
- **Risks:**  
  - Mostly declarative schema: no validation logic, so invalid combinations can pass decoding and fail later at runtime.  
  - Many stringly-typed knobs (`Type`, seccomp names, schema strings, mount options) are typo-prone.  
  - Deprecated fields remain present (`Hooks.Prestart`, `LinuxMemory.Kernel`), creating migration/behavior ambiguity.  
  - Cross-platform fields coexist in one struct; consumers must enforce platform gating correctly.
- **Study notes:**  
  - Treat this as a vendored upstream API surface: avoid local semantic divergence.  
  - Focus review/testing on marshaling behavior, optional pointer semantics, and runtime-side validation paths that consume these types.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-spec/specs-go/state.go`

- **Purpose:** Defines OCI runtime *state* payload types returned/emitted by runtimes, distinct from static config schema.
- **Important symbols/configuration:**  
  - `ContainerState` enum: `creating`, `created`, `running`, `stopped`.  
  - `State`: runtime-visible container state (`Version`, `ID`, `Status`, `Pid`, `Bundle`, `Annotations`).  
  - `ContainerProcessState`: exec/process state with passed FD names (`Fds`) and nested container `State`.  
  - `SeccompFdName` constant (`"seccompFd"`) standardizes seccomp-notify FD naming.
- **Dependencies:** No imports; pure data-model declarations.
- **Integration role:** Contract for state exchange across runtime tooling and APIs (status queries, exec process state handoff, seccomp notify FD mapping).
- **Risks:**  
  - No compile-time restriction beyond string enum type; invalid status strings can still appear if inputs are unchecked.  
  - `Pid` uses `omitempty`; absent/zero PID handling must be interpreted carefully by consumers.  
  - `Metadata` is opaque string, so interoperability depends on external conventions.
- **Study notes:**  
  - Verify all state producers keep `ociVersion` synchronized with `version.go`.  
  - Check downstream code for strict handling of state transitions and unknown `Fds` names.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-spec/specs-go/version.go`

- **Purpose:** Publishes the OCI spec version supported by this vendored package.
- **Important symbols/configuration:**  
  - Semantic components: `VersionMajor=1`, `VersionMinor=3`, `VersionPatch=0`, `VersionDev=""`.  
  - `Version` is built via `fmt.Sprintf("%d.%d.%d%s", ...)`, yielding `1.3.0` here.
- **Dependencies:** Imports `fmt` only.
- **Integration role:** Source of truth for `ociVersion` fields in config/state payloads and compatibility checks in runtime code.
- **Risks:**  
  - Version constant can drift from actual implemented behavior if vendor updates are partial.  
  - `VersionDev` suffix supports dev builds; mismatched expectations across components can affect strict version comparisons.
- **Study notes:**  
  - When upgrading vendor, confirm this version aligns with upstream runtime-spec and any containerd compatibility guards.

