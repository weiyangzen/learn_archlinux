# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/streamdigest/stream_digest.go

Source group: `group-027969-cdf6b3b5985f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/streamdigest/stream_digest.go`

### Purpose
`ComputeBlobInfo` converts a one-pass blob stream into a reusable temp-file-backed reader while computing/confirming blob metadata (`Digest`, `Size`). It ensures callers can both consume the blob later and have finalized `BlobInfo`.

### Important Symbols / Behavior
- `ComputeBlobInfo(sys, stream, inputInfo) (io.Reader, func(), error)`
  - Creates temp file via `tmpdir.CreateBigFileTemp`.
  - Defines `cleanup` to `Close()` and `os.Remove()` the temp file.
  - Wraps input stream with `putblobdigest.DigestIfCanonicalUnknown(stream, *inputInfo)`:
    - Reuses known canonical digest when available, otherwise computes digest while streaming.
  - Copies stream to disk (`io.Copy`) and records byte count as `Size`.
  - Rewinds file (`Seek(0, io.SeekStart)`) so returned reader is ready for downstream reads.
  - Mutates `inputInfo` only after successful copy+rewind (digest and size assigned at end).
- Error paths call `cleanup` and return wrapped errors; success path transfers cleanup responsibility to caller.

### Dependencies
- Standard library: `fmt`, `io`, `os`.
- Internal packages:
  - `tmpdir` for large temp file placement policy.
  - `putblobdigest` for digest computation/selection logic.
  - `types` for `SystemContext` and `BlobInfo`.

### Integration Role
This is an adapter between streaming ingress and later blob-processing stages that may need:
- stable local storage (non-seekable source becomes seekable temp file),
- trustworthy digest/size metadata in `types.BlobInfo`,
- deferred cleanup controlled by caller lifecycle.

Likely used in image copy/push/pull paths where input streams can be remote, compressed, or non-repeatable.

### Risks / Edge Cases
- Caller must invoke returned `cleanup`; otherwise temp-file leak.
- Cleanup ignores `Close`/`Remove` errors, so silent residue is possible.
- `io.Reader` return type hides seek capability; downstream must not assume random access unless type-asserted.
- `inputInfo` pointer must be non-nil (not checked).
- Disk-space pressure: full blob materialization can fail for large layers.

### Study Notes
- Mutation ordering is intentional for atomicity of `inputInfo` updates.
- Digest strategy is delegated; verify `DigestIfCanonicalUnknown` semantics when studying trust/canonicality rules.
- Temp-file location policy is external (`SystemContext` + `tmpdir`), relevant for performance and storage isolation.

