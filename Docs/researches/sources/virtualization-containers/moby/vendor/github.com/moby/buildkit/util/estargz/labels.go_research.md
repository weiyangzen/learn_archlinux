# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/estargz/labels.go

Source group: `group-033663-75aebf19a8c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/estargz/labels.go`

**Purpose**
- Builds containerd remote snapshot labels for an eStargz layer set, anchored at `targetIndex` in an OCI descriptor list.
- Returns a `map[string]string` consumed by snapshotter/container runtime paths.

**Important symbols / configuration**
- `SnapshotLabels(ref string, descs []ocispecs.Descriptor, targetIndex int) map[string]string`
- Copies two eStargz annotations from the target descriptor:
  - `estargz.TOCJSONDigestAnnotation`
  - `estargz.StoreUncompressedSizeAnnotation`
- Sets snapshot labels:
  - `containerd.io/snapshot/remote/stargz.reference` = image reference
  - `containerd.io/snapshot/remote/stargz.digest` = target layer digest
  - `containerd.io/snapshot/remote/stargz.layers` = comma-separated digest list from `targetIndex` onward, truncated to satisfy label validation limits.

**Dependencies**
- `github.com/containerd/containerd/v2/pkg/labels` (`Validate`) for label size/format enforcement.
- `github.com/containerd/stargz-snapshotter/estargz` for annotation key constants.
- `github.com/opencontainers/image-spec/specs-go/v1` for OCI descriptors.
- Stdlib: `fmt`, `strings`.

**Integration role**
- Bridges BuildKit/OCI descriptor metadata into containerd stargz remote snapshot metadata.
- The `layers` label is an optimization hint: more listed layers can improve behavior/perf; fewer are acceptable.

**Risks / edge cases**
- Bounds check appears wrong: `if len(descs) < targetIndex` should likely be `<=` for zero-based indexing. As written, `targetIndex == len(descs)` will panic on `descs[targetIndex]`.
- Negative `targetIndex` is not guarded and can panic.
- Missing annotations produce empty-string label values (no explicit validation).
- Layer list truncation on `ctdlabels.Validate` failure is silent; functional but may reduce performance.

**Study notes**
- This code intentionally prioritizes safety against containerd label-size limits over complete layer listing.
- Behavior implies callers must provide valid `targetIndex` and descriptor ordering (target layer followed by related layers).

