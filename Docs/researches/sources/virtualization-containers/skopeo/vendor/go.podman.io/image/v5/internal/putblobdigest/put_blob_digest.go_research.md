# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/putblobdigest/put_blob_digest.go

Source group: `group-037495-c2c4c253cb84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/putblobdigest/put_blob_digest.go`

### Purpose
Utility for blob-upload paths to ensure a digest is available with minimal overhead:
- Reuse a provided digest when already present/acceptable.
- Otherwise compute a canonical digest (`sha256` in OCI terms via `digest.Canonical`) while streaming data.

### Important symbols / configuration
- `type Digester struct`
  - `knownDigest digest.Digest`: cached pre-known digest (or empty).
  - `digester digest.Digester`: active hash state when computation is required.
- `newDigester(stream, knownDigest, validDigest) (Digester, io.Reader)`
  - Core constructor.
  - If `validDigest == true`, no hashing wrapper is added.
  - Else wraps stream with `io.TeeReader(..., res.digester.Hash())` to hash as bytes are consumed.
- `DigestIfUnknown(stream, blobInfo)`
  - Accepts any non-empty `blobInfo.Digest` algorithm as valid.
- `DigestIfCanonicalUnknown(stream, blobInfo)`
  - Requires canonical algorithm; non-canonical digest triggers recomputation.
- `Digester.Digest()`
  - Returns computed digest if hashing happened, else the known one.
  - Contract: call only after fully reading returned stream.

### Dependencies
- Standard library: `io` (`Reader`, `TeeReader`).
- OCI digest lib: `github.com/opencontainers/go-digest`.
- Podman image types: `go.podman.io/image/v5/types` (`BlobInfo`).

### Integration role
- Sits in blob-put/upload flow as a stream adapter.
- Decouples callers from digest decision logic (trust provided digest vs recompute).
- Preserves streaming behavior (no full buffering) and supports integrity metadata propagation downstream.

### Risks / gotchas
- Caller must consume **returned** reader, not original stream; otherwise digest may be wrong/unset.
- `Digest()` before full successful read can produce incomplete/invalid result.
- For `DigestIfUnknown`, non-canonical but non-empty digests are trusted; this may preserve weaker/legacy algorithms unless caller chooses canonical-only path.
- Empty/invalid upstream digest handling depends on `blobInfo.Digest` semantics outside this file.

### Study notes
- This pattern is an efficient “lazy hash-on-read” design using `TeeReader`.
- Two policy entry points reflect different trust models:
  - “any known digest is fine”
  - “must be canonical.”
- Good file to trace when investigating blob integrity mismatches during copy/push operations.

