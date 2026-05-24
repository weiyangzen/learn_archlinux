# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/accelerated-container-image/pkg/label/label.go

Source group: `group-033100-82eb3f58cc48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/accelerated-container-image/pkg/label/label.go`

**Purpose**
- Centralizes string constants for containerd/OverlayBD-related labels and annotations.
- Acts as a shared contract so different components (pull/unpack paths, snapshotter, CRI/build tooling, manifest annotations) use identical keys.

**Important symbols / configuration**
- Pull/prepare intent labels:
  - `TargetSnapshotRef` (`containerd.io/snapshot.ref`) distinguishes image-pull prepare from writable-rootfs prepare.
  - `TargetImageRef` tracks source image ref for snapshots.
- OverlayBD manifest annotation keys:
  - `OverlayBDBlobDigest`, `OverlayBDBlobSize`, `OverlayBDBlobFsType`, plus `AccelerationLayer`.
- Trace/debug/config labels:
  - `RecordTrace`, `RecordTracePath`, `ZFileConfig`, `OverlayBDVsize`, `OverlayBDVersion`.
- CRI/remote/turbo OCI:
  - `CRIImageRef`, `DownloadRemoteBlob`, `RemoteLabel`, `RemoteLabelVal`.
  - `TurboOCIDigest`/`TurboOCIMediaType` with legacy aliases `FastOCIDigest`/`FastOCIMediaType`.
- Conversion and snapshot behavior:
  - `LayerToTurboOCI`, `SnapshotType`, `RootfsQuotaLabel`, `SupportReadWriteMode`, `LocalOverlayBDPath`.
- Exported list:
  - `OverlayBDAnnotations` defines the annotation allowlist used by BuildKit save-path filtering (per in-file comment/link).

**Dependencies**
- No runtime imports; dependency is semantic/protocol-level:
  - containerd label namespace conventions (`containerd.io/...`)
  - OverlayBD snapshotter behavior keyed off these labels
  - BuildKit annotation filtering reference in comment.

**Integration role**
- This file is a compatibility boundary: any producer/consumer of these labels across vendorized containerd/BuildKit/snapshotter code must match these exact strings.
- Enables feature toggles and behavior routing entirely through metadata labels rather than direct API branching.

**Risks**
- String-key drift or typos across components will silently break behavior.
- Legacy `FastOCI*` and newer `TurboOCI*` dual keys can cause partial migration bugs.
- Comments note version/propagation constraints (e.g., `TargetSnapshotRef` availability and pull-only propagation), implying edge-case incompatibility across containerd versions/flows.
- `SupportReadWriteMode` accepts mode values (`dir`/`dev`) but value validation is not enforced here.

**Study notes**
- This is effectively a schema definition file; downstream logic must be reviewed to see how each key is interpreted and validated.
- Track deprecation lifecycle for legacy FastOCI keys.
- Confirm where `OverlayBDAnnotations` is consumed in the current vendored BuildKit version to ensure annotation persistence behavior is still aligned.

