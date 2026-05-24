# Research: sources/virtualization-containers/containerd/core/images/converter/converter.go

Source group: `group-028377-50eb0bb844da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/core/images/converter/converter.go`

- **Purpose**: Public orchestration layer for image conversion. It collects options, creates/uses a conversion function, acquires a lease, reads source image metadata, converts target descriptor graph, and writes/updates destination image reference.
- **Important symbols/configuration**:
  - `convertOpts`: runtime config (`layerConvertFunc`, `docker2oci`, `indexConvertFunc`, `platformMC`, `updateManifestFunc`).
  - `Opt` + `With*` helpers: functional options API.
  - `Client` interface: minimal dependency surface (`WithLease`, `ContentStore`, `ImageService`).
  - `Convert(...)`: entrypoint; default platform matcher is `platforms.All`; default converter is `DefaultIndexConvertFunc(...)` unless `updateManifestFunc` is set.
- **Dependencies**:
  - Containerd services: `content.Store`, `images.Store`, `leases`.
  - Platform filtering: `github.com/containerd/platforms`.
  - Descriptor digest typing: `github.com/opencontainers/go-digest`.
- **Integration role**:
  - Bridges high-level image refs (`srcRef`, `dstRef`) with low-level descriptor conversion pipeline from `default.go`.
  - Handles destination image object lifecycle (`Create` vs `Update`) and lease scoping for content operations.
- **Risks / edge cases**:
  - `WithDockerToOCI(v bool)` ignores `v` and always sets `docker2oci=true`; surprising API behavior.
  - `defer done(ctx)` drops returned error; lease cleanup failures are not surfaced.
  - `_ = is.Delete(ctx, dstRef)` intentionally ignores delete errors before create; may hide conflicts/permissions issues.
- **Study notes**:
  - Conversion can be metadata-only (descriptor/media-type changes) or content-transforming depending on hooks/layer converter.
  - `updateManifestFunc` changes default converter selection to `defaultConverter` instance so callback participates in manifest handling.

## `sources/virtualization-containers/containerd/core/images/converter/default.go`

- **Purpose**: Core recursive descriptor conversion engine for layers/manifests/index/config, including Docker↔OCI media-type normalization, platform filtering, config diffID rewrites, GC label maintenance, and optional post-conversion hooks.
- **Important symbols/configuration**:
  - `ConvertFunc`: generic descriptor transformer contract; `nil` return means “unchanged”.
  - `UpdateManifestFunc`: callback after manifest conversion (applies to top-level and index children).
  - `defaultConverter`: stateful converter (`layerConvertFunc`, `docker2oci`, `platformMC`, `diffIDMap`, hooks, manifest callback).
  - `IndexConvertFuncWithHook` / `ConvertHooks.PostConvertHook`: extension points during blob conversion.
  - `convert*` methods:
    - `convertLayer`: delegates to custom layer converter.
    - `convertManifest`: converts layers/config, updates GC labels, tracks old→new diffID mapping.
    - `convertIndex`: platform-prunes manifests and recursively converts entries while preserving order.
    - `convertConfig`: rewrites `rootfs.diff_ids` using `diffIDMap`, then clears legacy dummy `Image` fields.
  - `ReadJSON` / `WriteJSON`: content-store JSON IO utilities preserving labels and producing new digests.
  - `ConvertDockerMediaTypeToOCI`: media-type mapping table.
  - `ClearGCLabels`: removes stale `containerd.io/gc.ref.content*` label references.
- **Dependencies**:
  - Containerd content/images APIs and label conventions.
  - OCI spec descriptors/manifests/index/config (`ocispec`).
  - Concurrency primitives: `sync`, `errgroup`.
  - JSON marshal/unmarshal semantics for preserving unknown fields (`DualConfig`).
- **Integration role**:
  - Implements the `ConvertFunc` used by `Convert(...)` in `converter.go`.
  - Ensures content graph consistency: when descriptors change, matching GC labels and config diff IDs are kept in sync.
  - Supports policy/customization via callbacks rather than hardcoding all conversion logic.
- **Risks / edge cases**:
  - Concurrency-heavy manifest/index conversion updates shared state (`modified`, labels, maps); correctness depends on mutex coverage.
  - `diffIDMap` only updates config when layer conversion changed tar content; custom layer converters must preserve expected diffID semantics.
  - `WriteJSON` always writes new blobs for modified JSON; repeated runs may create many equivalent blobs if content changes frequently.
  - `clearDockerV1DummyID` assumes parseable legacy config objects; malformed JSON fields fail conversion.
- **Study notes**:
  - GC label maintenance is central: whenever child descriptors change/remove, old `gc.ref.content.*` labels are cleared and rewritten.
  - Conversion is intentionally sparse: unchanged objects return `nil`, allowing caller to avoid unnecessary descriptor replacement.
  - Hook ordering matters: type-specific conversion first, then `PostConvertHook`, then Docker/OCI annotation/media-type cleanup logic.

