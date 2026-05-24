# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/nydus-snapshotter/pkg/label/label.go

Source group: `group-033239-354410f6bd91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nydus-snapshotter/pkg/label/label.go`

### Purpose
Defines label keys and small helper predicates used by `nydus-snapshotter` to classify layers/snapshots and pass behavior hints through containerd snapshot labels/annotations.  
It also preserves backward-compatible exported names by re-exporting containerd snapshotter symbols.

### Important symbols / configuration
- Compatibility re-exports:
  - `AppendLabelsHandlerWrapper = snpkg.AppendInfoHandlerWrapper`
  - `CRIImageRef`, `CRIImageLayers`, `CRILayerDigest`, `CRIManifestDigest` mapped to containerd label constants.
- Core label keys (string constants), including:
  - Pull/targeting: `TargetSnapshotRef`
  - Nydus layer typing: `NydusDataLayer`, `NydusMetaLayer`, `NydusRefLayer`, `NydusTarfsLayer`
  - Block-device metadata: `NydusImageBlockInfo`, `NydusLayerBlockInfo`
  - Registry auth passthrough: `NydusImagePullSecret`, `NydusImagePullUsername`
  - Execution/behavior hints: `NydusProxyMode`, `NydusSignature`, `TarfsHint`, `OverlayfsVolatileOpt`, `NydusIndexAlternative`
  - Stargz marker: `StargzLayer`
- Predicates (presence-based):
  - `IsNydusDataLayer`, `IsNydusMetaLayer`, `IsTarfsDataLayer`, `IsNydusProxyMode`, `HasTarfsHint`

### Dependencies
- Single external dependency: `github.com/containerd/containerd/v2/pkg/snapshotters` (aliased `snpkg`).
- No internal state, no I/O, pure constant + map lookup logic.

### Integration role
- Acts as shared label vocabulary between:
  - image builders (setting labels),
  - snapshotter logic (interpreting labels),
  - containerd pull/prepare flow.
- The wrapper/constant aliases reduce breakage when containerd naming changes, keeping older consumers compiling.

### Risks
- Semantic drift risk: hardcoded string keys must match producers/consumers exactly.
- Presence-only checks ignore value content; malformed value still treated as enabled if key exists.
- Security-sensitive labels (`pullsecret`, `pullusername`) are plain annotations; downstream handling must avoid logging/leakage.
- Vendor coupling: behavior depends on imported containerd constants staying compatible.

### Study notes
- All helper checks are `_, ok := labels[key]`; in Go this is safe even for `nil` maps (returns `ok=false`).
- This file is a contract layer: correctness mostly depends on cross-component agreement on label keys and when they are set.

