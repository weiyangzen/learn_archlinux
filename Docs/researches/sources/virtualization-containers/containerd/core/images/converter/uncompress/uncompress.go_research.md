# Research: sources/virtualization-containers/containerd/core/images/converter/uncompress/uncompress.go

Source group: `group-028379-c9b976950a0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/core/images/converter/uncompress/uncompress.go`

### Purpose
Implements a `converter.ConvertFunc` (`LayerConvertFunc`) that rewrites compressed image layers (gzip/zstd variants) into uncompressed tar layers, producing a new content blob + updated OCI descriptor media type/size/digest.

### Important Symbols / Configuration
- `LayerConvertFunc(ctx, cs, desc) (*ocispec.Descriptor, error)`
  - Early-exits with `nil, nil` if descriptor is not a layer or already uncompressed.
  - Reads source blob from `content.Store`, decompresses stream, writes new blob via `content.OpenWriter`.
  - Uses ref format: `convert-uncompress-from-<digest>`.
  - Calls `w.Truncate(0)` to clear possibly stale interrupted writer state.
  - Copies decompressed bytes; commits with inherited labels except `containerd.io/uncompressed`.
  - Returns new descriptor with:
    - `Digest = w.Digest()`
    - `Size = bytes copied`
    - `MediaType = convertMediaType(...)`
- `IsUncompressedType(mt string) bool`
  - Recognizes already-uncompressed Docker/OCI layer media types.
- `convertMediaType(mt string) string`
  - Maps compressed Docker/OCI media types (gzip/zstd, including deprecated non-distributable forms) to uncompressed equivalents.
  - Falls back to original media type if unknown.

### Dependencies
- containerd core:
  - `core/content` (blob info/read/write/commit)
  - `core/images` (layer/media-type helpers/constants)
  - `core/images/converter` (function interface)
- containerd packages:
  - `archive/compression` (`DecompressStream`)
  - `labels` (`LabelUncompressed`)
- `errdefs` (`IsAlreadyExists`)
- OCI spec descriptor/media-type constants (`ocispec`)

### Integration Role
This is a low-level building block in image conversion pipelines: it converts layer payload format and descriptor metadata so downstream consumers/manifest writers can publish an uncompressed variant image layout while preserving relevant source labels.

### Risks / Edge Cases
- `labelsMap := info.Labels; delete(labelsMap, ...)` mutates the original map reference; if shared elsewhere this may cause side effects.
- `newR.Close()` and `w.Close()` are called both explicitly and via `defer`; usually harmless but redundant and can complicate error paths.
- Commit handles `AlreadyExists`, but digest collision assumptions rely on content-store semantics.
- Unknown compressed media types are decompressed but media type may remain unchanged (fallback path), which could cause metadata/payload mismatch in unusual cases.

### Study Notes
- The function intentionally returns `(nil, nil)` for “no conversion needed”; callers must treat nil descriptor as “unchanged”.
- Descriptor size is updated from streamed output (`io.Copy` count), not from content metadata lookup.
- Label handling keeps distribution-source lineage while dropping the uncompressed marker, suggesting this converter defines the resulting blob as canonical output rather than retaining original hint labels.

