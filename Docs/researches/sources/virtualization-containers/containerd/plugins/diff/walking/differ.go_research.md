# Research: sources/virtualization-containers/containerd/plugins/diff/walking/differ.go

Source group: `group-028566-48f26ceb0514`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/plugins/diff/walking/differ.go`

### Purpose
Implements `diff.Comparer` (`walkingDiff`) for containerd by generating a filesystem layer diff via directory walking, then writing that tar stream into a `content.Store` as an OCI descriptor.

### Important Symbols / Configuration
- `type walkingDiff struct { store content.Store }`
- `NewWalkingDiff(store)` returns the comparer implementation.
- `Compare(ctx, lower, upper, opts...)`:
  - Applies `diff.Opt` into `diff.Config`.
  - Propagates reproducibility timestamp from `epoch.FromContext(ctx)` into `SourceDateEpoch` if unset.
  - Resolves compression behavior from `config.MediaType` / `config.Compressor`.
  - Mounts `lower` and `upper` via temp mounts and calls `archive.WriteDiff(...)`.
  - Writes result to content store writer (`content.WithRef`, `content.WithDescriptor`).
  - Commits content and ensures `containerd.io/uncompressed` label is present.
  - Returns OCI descriptor `{MediaType, Size, Digest}`.
- `uniqueRef()` creates upload refs from `UnixNano + 3 random bytes (base64)`.

### Dependencies
- containerd core: `content`, `diff`, `mount`
- archive pipeline: `archive`, `archive/compression`
- metadata/time: `epoch`, `labels`
- OCI/digests: `ocispec`, `go-digest`
- error/logging: `errdefs`, `log`
- stdlib: `context`, `io`, `crypto/rand`, `time`, etc.

### Integration Role
This is the generic fallback diff plugin that does not rely on snapshotter-specific filesystem tricks. It bridges mount sets -> tar diff stream -> content store blob + OCI descriptor, and standardizes labels used by downstream image/content workflows.

### Risks / Edge Cases
- Custom compressor requires explicit `MediaType`; otherwise hard error.
- Unsupported media types return `ErrNotImplemented`.
- `compressed.Close()` return value is ignored; close/flush errors could be missed.
- Label backfill path can write `containerd.io/uncompressed` from `config.Labels[...]`; in uncompressed mode this may be empty if not set.
- Randomness read failure in `uniqueRef()` is intentionally ignored (reduced uniqueness, not fatal).
- Commit race handled: `AlreadyExists` is tolerated and reconciled via `store.Info`.

### Study Notes
- Key control points for behavior are `diff.Config` (`MediaType`, `Compressor`, `Reference`, `Labels`, `SourceDateEpoch`).
- Reproducible output support is explicitly wired through `WithSourceDateEpoch`.
- Cleanup semantics are careful: if writer remains “open with error”, it closes and aborts new references to avoid leaked uploads.

