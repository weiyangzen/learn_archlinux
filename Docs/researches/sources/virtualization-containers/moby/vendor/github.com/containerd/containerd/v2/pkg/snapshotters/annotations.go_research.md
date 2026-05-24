# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/snapshotters/annotations.go

Source group: `group-033197-146b38c4aad5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/snapshotters/annotations.go`

**Purpose**
- Adds image metadata annotations to OCI layer descriptors during unpack so snapshotters (especially remote/lazy ones) receive useful labels.
- Preserves backward-compatible CRI-prefixed label keys even though they are intended for broader (non-CRI) use.

**Important symbols / configuration**
- Label constants:
  - `TargetRefLabel` = image reference
  - `TargetManifestDigestLabel` = manifest digest
  - `TargetLayerDigestLabel` = current layer digest
  - `TargetImageLayersLabel` = comma-separated list of image layer digests (for parallel prep hints)
- `AppendInfoHandlerWrapper(ref string)`: higher-order wrapper around an `images.Handler`.
  - On manifest descriptors, iterates child descriptors.
  - For each layer child, initializes annotations map if needed, then injects all four labels.
  - Uses suffix slice `children[i:]` when building `TargetImageLayersLabel`, so each layer gets itself + following layers.
- `getLayers(...)`: builds digest CSV while repeatedly validating candidate label value via provided validator (`labels.Validate` in caller).
  - Stops at first size/validation failure and logs omission at debug level.

**Dependencies**
- `github.com/containerd/containerd/v2/core/images`: media-type checks, handler abstraction.
- `github.com/containerd/containerd/v2/pkg/labels`: label validation/size constraints.
- `github.com/containerd/log`: debug logging when layer list truncates.
- OCI descriptors from `github.com/opencontainers/image-spec/specs-go/v1`.

**Integration role**
- Sits in unpack/handler pipeline; enriches descriptors before snapshotter-facing operations.
- Bridges image graph metadata into snapshotter label channel, enabling remote snapshotters to resolve content externally and potentially optimize prefetch/parallelization.

**Risks / edge cases**
- `TargetImageLayersLabel` may be truncated due to label limits; behavior is best-effort (performance impact, not correctness per comments).
- Relies on descriptor media-type classification (`IsManifestType` / `IsLayerType`); uncommon media types may bypass annotation.
- Debug-only logging may hide truncation in production unless debug logs are enabled.
- Label keys retain legacy `cri` naming, which may confuse readers but is intentional compatibility behavior.

**Study notes**
- This file is a thin compatibility/metadata adapter, not snapshotter logic itself.
- Key design choice: “annotate layer descriptors at manifest handling time” and enforce label constraints early.
- To understand full path, next useful files are unpack flow call sites that apply `AppendInfoHandlerWrapper`, and snapshotter implementations that read these specific label keys.

