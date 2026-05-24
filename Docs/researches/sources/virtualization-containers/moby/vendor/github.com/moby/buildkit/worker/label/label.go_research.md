# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/worker/label/label.go

Source group: `group-033714-fa71aebdf1b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/worker/label/label.go`

### Purpose
Defines a canonical set of BuildKit worker label keys under a shared prefix (`org.mobyproject.buildkit.worker.`). This centralizes string constants so other packages can consistently publish and read worker metadata.

### Important symbols / configuration
- `prefix`: base namespace for all worker labels.
- Label key constants:
  - `Executor`: executor type (`"oci"` or `"containerd"`).
  - `Snapshotter`: containerd snapshotter name (`"overlay"`, `"native"`, etc.).
  - `Hostname`
  - `Network`: `"cni"` or `"host"`.
  - `ApparmorProfile`
  - `SELinuxEnabled`: `"true"` / `"false"` as string values.
  - `OCIProcessMode`: OCI process mode (`"sandbox"` / `"no-sandbox"`).
  - `ContainerdUUID`
  - `ContainerdNamespace`

### Dependencies
- No imports; pure constant definitions.
- Semantic dependency on BuildKit/containerd conventions for label values.

### Integration role
Acts as a shared contract between worker producers (that set labels) and consumers (that schedule/filter/inspect workers). Because this file is vendored, it mirrors upstream BuildKit API surface used by Moby’s BuildKit integration.

### Risks
- Value typing is string-based (including booleans), so callers can mis-format values without compile-time checks.
- Any key drift from upstream naming would break interoperability across components expecting exact label strings.
- Comments document expected values but do not enforce them.

### Study notes
- Treat these as protocol constants, not just local strings.
- When tracing worker selection behavior, search for these constants’ usages to map how capabilities/config are propagated.
- For compatibility debugging, verify both key names and exact string value domains (`"true"` vs `true`, `"cni"` vs other network modes).

