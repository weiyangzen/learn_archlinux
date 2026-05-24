# Research: sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-tools/generate/generate.go

Source group: `group-035429-f6435e20da09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-tools/generate/config.go`

- **Purpose**: Internal lazy-initialization helpers for `Generator.Config` and nested OCI spec branches (`Process`, `Linux.Resources.CPU`, `Windows.Resources.Memory`, etc.), preventing nil dereferences in mutator methods.
- **Important symbols/configuration**:
  - `initConfig*` method family creates missing structs/maps/slices on demand.
  - Only exported helper here is `InitConfigLinuxResourcesCPU()`; most others are package-private plumbing.
  - Initializes map-backed fields like `Annotations`, `Linux.Sysctl`, `Linux.TimeOffsets`, `Linux.Resources.Unified`.
- **Dependencies**: `github.com/opencontainers/runtime-spec/specs-go` (`rspec`) types only.
- **Integration role**: This file is the safety layer used by setters in `generate.go`; almost every public mutator calls one of these initializers first.
- **Risks**:
  - Mutators implicitly materialize optional spec sections, which can change serialization shape (field appears vs omitted).
  - No synchronization; concurrent mutation of one `Generator` is unsafe.
- **Study notes**:
  - Read this file first to understand invariant: “public setters can assume target subtree exists after init call.”
  - Cross-check with `Save()` behavior in `generate.go` (it may prune empty Linux object back to `nil`).

## FILE: `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-tools/generate/generate.go`

- **Purpose**: Main OCI runtime-spec builder/editor API (`Generator`) with constructors, serialization, and a large set of per-field mutation helpers for Linux/Windows/Solaris/VM/process/seccomp/capabilities/mounts/hooks.
- **Important symbols/configuration**:
  - `Generator{Config, HostSpecific, envMap}` is the core state.
  - `New(os string)` seeds OS-specific defaults (Linux includes namespaces, mounts, caps, seccomp profile; Windows and FreeBSD have different baselines).
  - `ExportOptions{Seccomp bool}` controls full-spec vs seccomp-only export.
  - `Namespaces` lists accepted namespace strings; `mapStrToNamespace` validates/maps them.
  - `UnlimitedPidsLimit = -1` signals unlimited PID cgroup limit.
  - `SetupPrivileged(true)` grants all caps and disables seccomp/AppArmor/SELinux labels in config.
- **Dependencies**:
  - Stdlib: `encoding/json`, `fmt`, `io`, `os`, `slices`, `strings`.
  - External: `runtime-spec/specs-go`, `moby/sys/capability`, runtime-tools `seccomp` parser, runtime-tools capability validator.
- **Integration role**:
  - Acts as a reusable spec-manipulation library vendored into Podman’s tree.
  - Bridges CLI/runtime configuration intent into a concrete OCI `config.json` model.
- **Risks**:
  - `Save()` mutates in-memory state (`g.Config.Linux=nil` when marshaled Linux object is `{}`), which is a side effect during serialization.
  - `createEnvCacheMap` stores full `KEY=VAL` strings as map keys, while updates look up by `KEY`; this can cause duplicate env entries instead of replace for preexisting env from template/default.
  - `removeFunc` does O(1) unordered removal; ordering of capability arrays can change.
  - Capability drop loops with swap-delete may skip duplicate adjacent/swap-in values if duplicates already exist in loaded configs.
  - Privileged setup intentionally weakens confinement (seccomp/LSM clearing), high security impact if toggled incorrectly.
  - Some fields/methods retain deprecated OCI fields (explicit `nolint` markers), implying compatibility debt.
- **Study notes**:
  - For behavior debugging, trace pattern: public setter -> `initConfig*` -> direct struct mutation.
  - Audit callers that rely on env replacement semantics and on deterministic capability ordering.
  - Review `seccomp` helper package to understand rule merge/removal semantics beyond this wrapper.

