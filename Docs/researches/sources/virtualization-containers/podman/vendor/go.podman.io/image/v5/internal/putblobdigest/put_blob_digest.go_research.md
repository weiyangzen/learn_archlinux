# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/putblobdigest/put_blob_digest.go

Source group: `group-035685-fafd6413ec8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/putblobdigest/put_blob_digest.go`

**Purpose**
- Provides a small helper (`Digester`) to ensure blob digest availability during stream upload/read paths.
- Reuses an existing digest when present, otherwise computes a `digest.Canonical` digest while the stream is consumed.

**Important symbols / behavior**
- `type Digester`
  - `knownDigest digest.Digest`: pre-supplied digest (or empty).
  - `digester digest.Digester`: active hasher state (or `nil`).
- `newDigester(stream, knownDigest, validDigest)`
  - Internal constructor.
  - If `validDigest == true`: no hashing wrapper, just stores known digest.
  - Else: creates canonical digester and wraps stream with `io.TeeReader` to hash bytes as they are read.
- `DigestIfUnknown(stream, blobInfo)`
  - Trusts any non-empty `blobInfo.Digest` algorithm.
  - Computes canonical only when no digest is provided.
- `DigestIfCanonicalUnknown(stream, blobInfo)`
  - Requires provided digest to be canonical; otherwise computes canonical digest.
- `Digest()`
  - Returns computed digest if hashing was active; else returns stored known digest.
  - Must be called only after full successful read of returned stream.

**Dependencies**
- Standard lib: `io` (`TeeReader`, `Reader`).
- OCI digest lib: `github.com/opencontainers/go-digest`.
- Podman image type: `go.podman.io/image/v5/types` (`BlobInfo`).

**Integration role**
- Intended for blob push/put codepaths where content may be streamed once.
- Enforces “caller must consume returned reader” contract so digest calculation stays synchronized with actual bytes sent/read.

**Risks / sharp edges**
- If caller reads original stream instead of wrapped reader, computed digest is wrong/unset.
- If stream is not fully read (or errors mid-read), `Digest()` may reflect partial hashing.
- `DigestIfUnknown` accepts non-canonical existing digests; downstream code must tolerate algorithm variance.
- No internal validation that supplied `knownDigest` matches stream content.

**Study notes**
- This is a lightweight “lazy hash” adapter pattern around `io.Reader`.
- Canonicalization policy is split intentionally:
  - “any known digest is fine” vs
  - “canonical digest required.”
- Correctness is mostly enforced by call-site discipline rather than runtime checks.

