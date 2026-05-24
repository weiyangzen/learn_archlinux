# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/streamdigest/stream_digest.go

Source group: `group-037500-c312a9f95de9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/streamdigest/stream_digest.go`

**Purpose**
- Implements `ComputeBlobInfo`, which converts an input blob stream into a rewindable on-disk temporary file while computing/filling blob metadata (`Digest`, `Size`).
- Ensures `inputInfo` is only mutated after successful full copy + rewind.

**Important symbols / configuration**
- `ComputeBlobInfo(sys *types.SystemContext, stream io.Reader, inputInfo *types.BlobInfo) (io.Reader, func(), error)`
- `tmpdir.CreateBigFileTemp(sys, "stream-blob")`: temp file creation likely influenced by system context (temp location/policy).
- `putblobdigest.DigestIfCanonicalUnknown(stream, *inputInfo)`: wraps stream with digesting behavior when digest is not already canonical/known.
- `cleanup` closure: closes + removes temp file; caller must invoke on success path.

**Dependencies**
- Stdlib: `io` (`Copy`, `Seek`), `os` (`Remove`), `fmt` (`Errorf`).
- Internal:
  - `internal/tmpdir` for large temp-file placement.
  - `internal/putblobdigest` for digest computation strategy.
  - `types` for `SystemContext` and `BlobInfo`.

**Integration role**
- Acts as a bridge for workflows that need both:
  - streamed ingestion of unknown blob metadata, and
  - a replayable reader for later upload/processing.
- Returns `io.Reader` backed by disk, avoiding one-shot stream limitations.

**Risks / caveats**
- Resource lifecycle is caller-sensitive: forgetting `cleanup()` leaks temp files.
- `cleanup` ignores close/remove errors (best-effort cleanup only).
- Pointer argument can be nil (would panic on dereference); function assumes valid `inputInfo`.
- Large blobs are fully materialized on disk; disk capacity/IO performance can become bottlenecks.
- Returned type is `io.Reader` only, though underlying file supports more; consumers needing seek/type assertions must handle carefully.

**Study notes**
- Error handling is fail-fast with contextual wrapping and immediate cleanup on internal failure.
- Mutation ordering is intentional: digest/size assigned only after copy+rewind succeed, preserving input consistency on error.
- Good candidate to cross-read with callers to verify cleanup discipline and nil-safety guarantees.

