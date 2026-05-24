# Research: sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/checkpointctl/lib/annotations.go

Source group: `group-035127-8b1079d92658`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/checkpointctl/lib/annotations.go`

**Purpose**
- Defines a canonical set of checkpoint annotation keys under the `org.criu.checkpoint.*` namespace.
- Centralizes metadata field names so producers/consumers of checkpoint artifacts use consistent keys.

**Important symbols / configuration**
- Engine/container identity: `CheckpointAnnotationEngine`, `...EngineVersion`, `...Name`.
- Pod context: `...Pod`, `...PodID`, `...Namespace`.
- Rootfs/image provenance: `...RootfsImageName`, `...RootfsImageUserRequested`, `...RootfsImageSha`, `...RootfsImageID`, `...RawImageName`.
- Runtime/host compatibility: `...RuntimeName`, `...RuntimeVersion`, `...CriuVersion`, `...ConmonVersion`, `...HostArch`, `...HostKernel`, `...CgroupVersion`, `...DistributionName`, `...DistributionVersion`.

**Dependencies**
- No imports; pure constant declarations.

**Integration role**
- Acts as a shared schema contract between checkpoint creation and restore/inspection tooling.
- Especially relevant for portability checks (runtime/kernel/cgroup/distro mismatch detection).

**Risks**
- Any string change is a wire-format break for existing checkpoint metadata.
- Comments include a minor wording mismatch near distribution constants (non-functional, but can mislead maintainers).

**Study notes**
- Treat these keys as stable API surface.
- Grouping reflects practical restore constraints: image provenance + host/runtime compatibility are likely first-class validation dimensions.


### FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/checkpointctl/lib/metadata.go`

**Purpose**
- Defines checkpoint-related filenames, reduced metadata structs, and JSON I/O helpers for checkpoint archives/directories.
- Provides small utilities for reading Podman/containerd checkpoint metadata and formatting sizes.

**Important symbols / configuration**
- Archive/layout constants: `ConfigDumpFile`, `SpecDumpFile`, `StatusDumpFile`, `CheckpointDirectory`, `CheckpointVolumesDirectory`, `RootFsDiffTar`, `DeletedFilesFile`, `DumpLogFile`, `RestoreLogFile`, pod files (`PodOptionsFile`, `PodDumpFile`), containerd `StatusFile`, CRIU page prefixes.
- Core structs:
  - `ContainerConfig` (ID/name/image/runtime/timestamps/restored state).
  - `Spec` (annotations map only; reduced representation).
  - `ContainerdStatus` (lifecycle timestamps, exit/pid/reason/message).
  - Kubernetes tracking structs: `KubernetesCheckpoint`, `KubernetesContainerCheckpointMetadata`.
- Read helpers return `(parsedObject, fullPath, error)`:
  - `ReadContainerCheckpointSpecDump`, `...ConfigDump`, `...DeletedFiles`, `...StatusFile`.
- Generic JSON helpers:
  - `WriteJSONFile` uses `json.MarshalIndent` and writes with mode `0600`.
  - `ReadJSONFile` reads and unmarshals with wrapped path-aware error.
- `ByteToString` formats bytes into IEC units (`KiB`, `MiB`, etc.).

**Dependencies**
- Stdlib: `encoding/json`, `fmt`, `os`, `path/filepath`, `time`.
- External: OCI runtime spec type `spec.Spec` from `github.com/opencontainers/runtime-spec/specs-go`.

**Integration role**
- Serves as foundational metadata access layer for checkpointctl logic and likely higher-level commands (inspect/list/restore validation).
- Bridges multiple ecosystems: Podman-style dumps, containerd status file, and Kubernetes checkpoint bookkeeping.

**Risks**
- `ReadJSONFile`/`WriteJSONFile` assume caller-provided directory exists and JSON shape matches structs; no schema/version negotiation.
- `ContainerdStatus` lacks JSON tags; unmarshalling depends on exact exported field-name matching in source JSON.
- File mode `0600` may be too restrictive for multi-user/shared workflows.
- `ByteToString` is display-only; not suitable for machine parsing or localization-sensitive output.

**Study notes**
- The file codifies on-disk contract names; changing constants impacts cross-tool compatibility.
- The “reduced copy” comment on `ContainerConfig` signals intentional drift risk versus upstream Podman schema; version alignment should be monitored.

