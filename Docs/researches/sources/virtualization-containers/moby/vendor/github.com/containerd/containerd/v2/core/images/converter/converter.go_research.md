# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/images/converter/converter.go

Source group: `group-033144-a8c7656b7e70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/images/converter/converter.go`

**Purpose**
- Public entrypoint for image conversion (`Convert`) plus option wiring.
- Bridges high-level client APIs (`leases`, `content`, `images`) with a pluggable descriptor conversion pipeline.

**Important symbols / configuration**
- `convertOpts`: runtime knobs:
  - `layerConvertFunc` (`ConvertFunc`) for blob/layer transformation.
  - `docker2oci` toggles Docker media-type normalization.
  - `indexConvertFunc` override for full manifest/index conversion strategy.
  - `platformMC` (`platforms.MatchComparer`) for platform filtering.
- Options:
  - `WithLayerConvertFunc`
  - `WithDockerToOCI` (note: sets `docker2oci=true` regardless of input `v`)
  - `WithPlatform`
  - `WithIndexConvertFunc`
- `Client` interface: minimal containerd client contract (`WithLease`, `ContentStore`, `ImageService`).

**Dependencies**
- containerd core: `content`, `images`, `leases`
- platform matching: `github.com/containerd/platforms`
- context management via `context.Context`

**Integration role**
- Creates lease scope before conversion to keep content reachable during writes.
- Loads source image by `srcRef`, converts target descriptor recursively, then creates/updates destination image record.
- Handles rename/update semantics:
  - `dstRef != srcRef`: delete existing destination ref best-effort, then create.
  - same ref: update in place.

**Risks / edge cases**
- `WithDockerToOCI(v bool)` ignores `v`; passing `false` still enables conversion if option is used.
- `defer done(ctx)` ignores lease release error.
- Best-effort delete before create may hide stale-state issues if delete fails for non-NotFound reasons.

**Study notes**
- This file is orchestration-only; conversion logic lives in `default.go` (or custom `indexConvertFunc`).
- To understand behavior changes, inspect custom layer converters injected via `WithLayerConvertFunc`.

---

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/images/converter/default.go`

**Purpose**
- Default recursive converter implementation for OCI/Docker image graphs.
- Rewrites manifests/index/config/layers, updates GC labels, and maintains config diffID correctness after layer changes.

**Important symbols / configuration**
- `ConvertFunc`: core callback signature `(ctx, content store, descriptor) -> new descriptor or nil`.
- `DefaultIndexConvertFunc(...)`: builds `defaultConverter`.
- `IndexConvertFuncWithHook(...)`: same converter plus `ConvertHooks` (`PostConvertHook`) for post-processing each descriptor.
- `defaultConverter` state:
  - `layerConvertFunc`, `docker2oci`, `platformMC`
  - `diffIDMap` + `diffIDMapMu` to map old->new layer diffIDs for config fixups.
- Recursive dispatcher: `convert` routes by media type to:
  - `convertLayer`
  - `convertManifest`
  - `convertIndex`
  - `convertConfig`
- Utility functions:
  - `readJSON` / `writeJSON` for content-store backed JSON rewrite.
  - `ConvertDockerMediaTypeToOCI`
  - `ClearGCLabels`
  - `clearDockerV1DummyID`
  - `DualConfig` preserving unknown JSON fields.

**Dependencies**
- containerd: `content`, `images`, `log`
- OCI/image ecosystem: `ocispec`, `go-digest`
- concurrency: `sync`, `golang.org/x/sync/errgroup`
- encoding: `encoding/json`, `bytes`, `fmt`, `strings`

**Integration role**
- Works on descriptors in content store, writing new blobs and returning updated descriptors.
- Maintains containerd GC references (`containerd.io/gc.ref.content.*`) when child digests change.
- Platform pruning is applied at index level via `platformMC`.
- Config rewrite aligns `rootfs.diff_ids` with converted layers, preventing rootfs/config mismatch.

**Risks / edge cases**
- Concurrency/closure sensitivity in goroutine loops (`i`, descriptor vars captured in closures). Correctness depends on Go range semantics/version.
- `convertConfig` updates only when `rootfs.type=="layers"` and known diffID mappings exist; unconventional configs may remain untouched.
- `ClearGCLabels` removes by matching value prefix-pattern; broad label maps could have unintended deletions if keys share prefix convention.
- Hook (`PostConvertHook`) can override descriptors; unsafe hook logic can break digest/media-type consistency.
- Annotation stripping for Docker media types is intentional but may surprise callers expecting annotation retention.

**Study notes**
- Key invariant: if layer bytes change and diffID changes, config `rootfs.diff_ids` must be rewritten.
- `writeJSON` computes digest from marshaled bytes; field ordering/serialization stability matters for reproducibility.
- For deeper tracing, follow where `layerConvertFunc` is implemented in adjacent converter/compression/encryption code paths.

