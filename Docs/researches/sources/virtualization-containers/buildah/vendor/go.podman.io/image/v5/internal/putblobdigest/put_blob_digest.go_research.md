# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/putblobdigest/put_blob_digest.go

Source group: `group-027964-f8f57c16344c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/putblobdigest/put_blob_digest.go`

**Purpose**
- Provides a small helper (`Digester`) to ensure blob uploads have a digest available.
- Reuses an already-known digest when present, or computes a canonical digest (`sha256` via `digest.Canonical`) while the stream is consumed.

**Important symbols / behavior**
- `type Digester`:
  - `knownDigest digest.Digest`: pre-supplied digest (or empty).
  - `digester digest.Digester`: active hasher when digest must be computed.
- `newDigester(stream, knownDigest, validDigest)`:
  - If `validDigest` is true, returns passthrough stream and stores known digest.
  - Else wraps stream with `io.TeeReader(..., res.digester.Hash())` so reads simultaneously feed hash state.
- `DigestIfUnknown(stream, blobInfo)`:
  - Accepts any non-empty `blobInfo.Digest` algorithm as valid.
- `DigestIfCanonicalUnknown(stream, blobInfo)`:
  - Requires non-empty digest **and** canonical algorithm; otherwise recomputes canonical digest.
- `Digest()`:
  - Returns computed digest if hashing was active; otherwise returns recorded known digest.
  - Contract: call only after full successful read of returned stream.

**Dependencies**
- `io`: `Reader`, `TeeReader`.
- `github.com/opencontainers/go-digest`: digest types/algorithms/digester factory.
- `go.podman.io/image/v5/types`: `types.BlobInfo` source of optional digest metadata.

**Integration role**
- Sits in blob-put/upload flow as a stream wrapper.
- Lets upstream code avoid buffering whole blobs: digest is derived incrementally during normal read/upload.
- Enforces caller discipline: must switch to returned reader and fully consume it before `Digest()`.

**Risks / edge cases**
- If caller reads original stream instead of returned stream, digest computation is bypassed.
- Partial/failed stream consumption yields incorrect/incomplete computed digest.
- `DigestIfUnknown` may preserve non-canonical algorithm digests, which may be undesirable in paths expecting canonical normalization.
- No internal validation of supplied known digest correctness against stream bytes.

**Study notes**
- Core pattern is “compute-on-read” via `io.TeeReader`; minimal state and zero extra copy.
- Two policy entrypoints (`Unknown` vs `CanonicalUnknown`) encode digest acceptance rules cleanly.
- Empty digest sentinel is `d != ""`; this is central to branch behavior.

