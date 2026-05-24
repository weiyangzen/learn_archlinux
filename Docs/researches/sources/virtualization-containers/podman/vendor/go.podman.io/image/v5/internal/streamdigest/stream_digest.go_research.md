# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/streamdigest/stream_digest.go

Source group: `group-035690-804dadd7cd65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/streamdigest/stream_digest.go`

**Purpose**
- Provides `ComputeBlobInfo`, a helper that consumes an input blob stream, persists it to a temp file, computes/finalizes digest metadata, and returns a rewinded reader plus cleanup callback.
- Ensures `inputInfo` is only updated on success (digest/size assignment happens at end).

**Important symbols / behavior**
- `ComputeBlobInfo(sys *types.SystemContext, stream io.Reader, inputInfo *types.BlobInfo) (io.Reader, func(), error)`
- Temp file allocation: `tmpdir.CreateBigFileTemp(sys, "stream-blob")`.
- Digest wrapping: `putblobdigest.DigestIfCanonicalUnknown(stream, *inputInfo)` returns `(digester, wrappedStream)`.
- Data transfer: `io.Copy(diskBlob, stream)`; captured `written` becomes `inputInfo.Size`.
- Rewind before return: `diskBlob.Seek(0, io.SeekStart)`.
- Cleanup closure closes and removes the temp file; caller must invoke it on success path.

**Dependencies**
- Stdlib: `fmt`, `io`, `os`.
- Internal packages:
  - `internal/tmpdir`: temp file placement/policy likely tied to system context.
  - `internal/putblobdigest`: conditional digesting logic based on existing `BlobInfo`.
  - `types`: `SystemContext`, `BlobInfo`.

**Integration role**
- Bridges one-shot streams and downstream code that needs:
  1. Re-readable blob content (`io.Reader` backed by on-disk temp file),
  2. Normalized blob metadata (`Digest`, `Size`) for storage/transport verification.
- Likely used in image copy/push/pull flows where the original stream cannot be replayed and digest may be missing or non-canonical.

**Risks / edge cases**
- Resource lifecycle is caller-sensitive: forgetting returned cleanup leaks temp files.
- Cleanup ignores `Close`/`Remove` errors; failures are silent.
- Potential large disk usage due to unconditional full materialization to disk.
- `inputInfo` pointer is required; nil would panic (no guard here).
- Uses `io.Reader` return type though actual object is seekable file; caller may miss optimization opportunities unless type-asserting.

**Study notes**
- Check callers to confirm cleanup is always deferred immediately after success.
- Review `DigestIfCanonicalUnknown` semantics to understand when digest computation is skipped vs enforced.
- Track how `SystemContext` influences temp directory selection and security/permission behavior.


