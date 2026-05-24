# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/converter/converter.go

Source group: `group-033655-7fd9a0f7b8c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/converter/converter.go`

### Purpose
Implements BuildKit layer/blob conversion for container image content: recompressing layers to a target compression format and optionally rewriting tar timestamps for reproducibility. It returns a `containerd/images/converter.ConvertFunc` only when conversion is actually needed.

### Important Symbols / Configuration
- `New(...)` / `NewWithRewriteTimestamp(...)`
  - Entry points deciding whether conversion is needed.
  - Skip conversion if `NeedsConversion` is false and rewritten timestamp annotation already matches.
- `conversion` struct
  - Holds target compression config, decompressor/compressor/finalizer, optional `rewriteTimestamp`, and immutable diffID set (`immDiffIDs`).
- `convert(...)`
  - Core pipeline:
    1. Open content store writer.
    2. Decompress source blob.
    3. Optionally rewrite tar header times via `tarconverter`.
    4. Recompress into target format.
    5. Compute new uncompressed digest (`diffID`), commit with labels, build new descriptor.
- `rewriteTimestampInTarHeader(epoch)`
  - Clamps `ModTime`, `AccessTime`, `ChangeTime` to `epoch` if later.
- `onceWriteCloser`
  - Guards compressor close from double-close side effects.
- `labelRewrittenTimestamp = "buildkit/rewritten-timestamp"`
  - Annotation used to detect whether epoch rewrite was already applied.

### Dependencies
- `containerd` content/image conversion APIs (`content.Store`, converter function type, labels).
- BuildKit utilities:
  - `compression` (type detection, compressor/decompressor/finalizer),
  - `tarconverter` (stream tar header mutation),
  - `bklog`, `identity`, `iohelper`, `pools`.
- OCI descriptor/digest packages:
  - `ocispecs.Descriptor`, `go-digest`.

### Integration Role
This file is the bridge between BuildKit’s layer-processing logic and containerd’s content store descriptors. It ensures produced descriptors have updated media type, digest, size, and required annotations (especially uncompressed digest), and supports deterministic timestamp normalization workflows.

### Risks / Edge Cases
- Immutable layer guard: if original diffID is in `immDiffIDs`, conversion work may already have happened, but function returns original descriptor to avoid forbidden rewrite.
- Correctness relies on label/annotation consistency (`LabelUncompressed`, rewritten timestamp).
- Timestamp rewrite only affects entries after epoch (not full normalization of all metadata).
- Buffered/compressed writer flush/close ordering is critical; errors here could leave incomplete blobs.
- `NeedsConversion` decision plus annotation check can skip work; mismatched upstream assumptions could preserve old blobs.

### Study Notes
- Trace digest flow carefully:
  - `origDiffID` hashes decompressed original stream (before tar mutation),
  - `diffID` hashes effective uncompressed output stream (after optional mutation).
- Compare behavior with and without `rewriteTimestamp` to understand reproducibility semantics.
- Review how `compression.Finalizer` annotations are consumed downstream (e.g., estargz/zstd metadata cases).

