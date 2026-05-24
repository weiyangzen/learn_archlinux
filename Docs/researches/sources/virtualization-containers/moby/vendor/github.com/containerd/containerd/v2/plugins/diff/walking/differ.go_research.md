# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/plugins/diff/walking/differ.go

Source group: `group-033202-765dc86865fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/plugins/diff/walking/differ.go`

- **Purpose**
  - Implements a generic filesystem-walking diff plugin (`walkingDiff`) for containerd.
  - Produces an OCI layer blob by comparing `lower` and `upper` mounts, writing tar diff content into `content.Store`, and returning an OCI descriptor.

- **Important symbols and behavior**
  - `type walkingDiff struct { store content.Store }`: holds content backend for produced diff blobs.
  - `NewWalkingDiff(store) diff.Comparer`: constructor exposing this implementation behind `diff.Comparer`.
  - `Compare(ctx, lower, upper, opts...) (ocispec.Descriptor, error)`:
    - Applies `diff.Opt` into `diff.Config`.
    - Inherits `SourceDateEpoch` from context (`epoch.FromContext`) if not explicitly set.
    - Determines compression/media-type strategy:
      - Custom compressor requires explicit `MediaType`.
      - Defaults to `MediaTypeImageLayerGzip` if no custom compressor/media type.
      - Supports uncompressed, gzip, zstd; otherwise returns `ErrNotImplemented`.
    - Mounts lower/upper via temp mounts (`mount.WithTempMount`, `mount.WithReadonlyTempMount`).
    - Creates/uses content writer by reference; truncates when reusing reference.
    - Writes diff via `archive.WriteDiff`, optionally through compression stream.
    - For compressed output, computes and sets uncompressed digest label `containerd.io/uncompressed`.
    - Commits content; tolerates `AlreadyExists`.
    - Ensures uncompressed label exists in store info (updates existing content metadata if missing).
    - Returns descriptor with media type, digest, size.
  - `uniqueRef()`: generates upload reference from `UnixNano` + 3 random bytes (base64).

- **Configuration and labels**
  - `diff.Config` fields materially used: `SourceDateEpoch`, `Compressor`, `MediaType`, `Reference`, `Labels`.
  - `archive.WithSourceDateEpoch(...)` drives reproducible timestamps in produced tar diff.
  - `labels.LabelUncompressed` is critical metadata for compressed layers.

- **Dependencies**
  - Core containerd: `content`, `diff`, `mount`, `archive`, `compression`, `epoch`, `labels`, `errdefs`, `log`.
  - OCI/digest: `ocispec` descriptor/media types and `go-digest` SHA256 digester.
  - Standard library: context, io, errors/fmt, crypto/rand, base64, time.

- **Integration role**
  - Acts as a fallback/general diff backend that does not rely on snapshotter-specific capabilities.
  - Bridges filesystem change detection (`archive.WriteDiff`) with content-addressed layer storage (`content.Store`) and OCI descriptor output expected by image/layer pipelines.

- **Risks and edge cases**
  - `config.Labels` can remain `nil` for uncompressed media type, but later code reads `config.Labels[LabelUncompressed]` when backfilling existing content label; this can panic on nil map access.
  - `compressed.Close()` error is ignored; finalization failures of compressor stream may be lost.
  - `rand.Read` failure in `uniqueRef` is ignored (intentional, low severity uniqueness degradation).
  - Reused `Reference` path truncates writer; callers must ensure safe reference lifecycle.
  - Media-type handling is strict; unknown types fail fast.

- **Study notes**
  - Good example of combining mount lifecycle + content writer lifecycle with deferred cleanup/abort semantics.
  - Shows containerd pattern: commit-by-digest, then read `Info`, then metadata patch via `Update`.
  - Reproducibility hook (`SourceDateEpoch`) is subtle but important for deterministic layer generation.

