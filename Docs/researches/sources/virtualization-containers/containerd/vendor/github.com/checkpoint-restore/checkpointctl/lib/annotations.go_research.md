# Research: sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/checkpointctl/lib/annotations.go

Source group: `group-028699-a1fe2e08eff6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/checkpointctl/lib/annotations.go`

### Purpose
Defines a stable set of annotation key constants (`org.criu.checkpoint.*`) used to label container checkpoint artifacts with engine/runtime/image/host metadata.

### Important symbols / configuration
- Engine/container identity:
  - `CheckpointAnnotationEngine`, `CheckpointAnnotationEngineVersion`
  - `CheckpointAnnotationName`
  - `CheckpointAnnotationPod`, `CheckpointAnnotationPodID`, `CheckpointAnnotationNamespace`
- Image lineage:
  - `CheckpointAnnotationRootfsImageName`
  - `CheckpointAnnotationRootfsImageUserRequested`
  - `CheckpointAnnotationRootfsImageSha`
  - `CheckpointAnnotationRootfsImageID`
  - `CheckpointAnnotationRawImageName`
- Runtime/host compatibility:
  - `CheckpointAnnotationRuntimeName`, `CheckpointAnnotationRuntimeVersion`
  - `CheckpointAnnotationCriuVersion`, `CheckpointAnnotationConmonVersion`
  - `CheckpointAnnotationHostArch`, `CheckpointAnnotationHostKernel`
  - `CheckpointAnnotationCgroupVersion`
  - `CheckpointAnnotationDistributionName`, `CheckpointAnnotationDistributionVersion`

### Dependencies
- No imports; pure constant definitions.

### Integration role
- Serves as shared schema keys for checkpoint metadata producers/consumers (e.g., checkpoint creation tooling and restore/inspection paths) to avoid string drift.
- Vendor placement suggests containerd-side consumers can parse metadata produced by checkpointctl/CRIU ecosystem consistently.

### Risks
- Any key rename is breaking for backward compatibility across archived checkpoints.
- Similar key names increase risk of mis-assignment (`*Name` vs `*ID` vs `*UserRequested`).
- Comment typo: distribution-name comment starts with “Version” wording; low runtime impact but documentation ambiguity.

### Study notes
- Treat these constants as protocol-level API.
- When auditing restore failures, distribution/kernel/cgroup/CRIU annotations are likely first compatibility signals.

---

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/checkpointctl/lib/metadata.go`

### Purpose
Provides checkpoint metadata model types, canonical archive/dump filenames, and JSON read/write helpers for checkpointctl-compatible container checkpoint directories.

### Important symbols / configuration
- Archive/file layout constants:
  - Core dumps: `ConfigDumpFile`, `SpecDumpFile`, `StatusDumpFile`, `NetworkStatusFile`
  - Structure: `CheckpointDirectory`, `CheckpointVolumesDirectory`
  - Artifacts: `DevShmCheckpointTar`, `RootFsDiffTar`, `DeletedFilesFile`
  - Logs: `DumpLogFile`, `RestoreLogFile`
  - Pod/containerd specifics: `PodOptionsFile`, `PodDumpFile`, `StatusFile`
  - CRIU pages prefixes: `PagesPrefix`, `AmdgpuPagesPrefix`
- Data models:
  - `ContainerConfig` (reduced Podman checkpoint metadata shape)
  - `Spec` (annotations-only minimal struct)
  - `ContainerdStatus` (lifecycle + exit/process fields)
  - `KubernetesCheckpoint`, `KubernetesContainerCheckpointMetadata` (checkpoint accounting)
- IO helpers:
  - `ReadContainerCheckpointSpecDump`, `ReadContainerCheckpointConfigDump`, `ReadContainerCheckpointDeletedFiles`, `ReadContainerCheckpointStatusFile`
  - `WriteJSONFile` (indent + `0600` perms)
  - `ReadJSONFile` (path join + unmarshal wrapper)
- Utility:
  - `ByteToString` (binary units: KiB/MiB/GiB...)

### Dependencies
- Stdlib: `encoding/json`, `fmt`, `os`, `path/filepath`, `time`
- External: `github.com/opencontainers/runtime-spec/specs-go` (`spec.Spec`)

### Integration role
- Central adapter between filesystem checkpoint bundles and in-memory structs used by inspection/management commands.
- Acts as compatibility layer across ecosystems (Podman-style config, containerd status, Kubernetes checkpoint metadata).

### Risks
- Schema drift risk: structs are partial/reduced copies; upstream format changes can silently drop fields.
- `ReadJSONFile` strictly fails on malformed JSON; no recovery/fallback path.
- `StatusFile` vs `StatusDumpFile` naming can be confused by callers.
- `ByteToString` assumes non-negative values; negative sizes produce misleading output.
- `WriteJSONFile` overwrites target file directly (no atomic temp+rename), so interruption can leave partial writes.

### Study notes
- Verify which call sites choose `StatusFile` vs `StatusDumpFile`; that distinction likely maps to containerd-only vs generic checkpoint formats.
- `Spec` type here is minimal and separate from OCI `spec.Spec`; watch for import/type confusion in readers.

