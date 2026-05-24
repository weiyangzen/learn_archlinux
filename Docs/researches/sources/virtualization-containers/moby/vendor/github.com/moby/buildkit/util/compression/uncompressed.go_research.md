# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/compression/uncompressed.go

Source group: `group-033652-4e6bd0f98977`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `attrs.go`
- **Purpose**: Parses user-supplied compression attributes (`map[string]string`) into a typed `Config`.
- **Important symbols/config**
  - Attribute keys: `compression`, `force-compression`, `compression-level`.
  - `ParseAttributes(attrs)`:
    - Resolves compression type via `Parse(...)`, defaults to `Default` (`Gzip`).
    - `force-compression`: empty string means `true`; otherwise parsed via `strconv.ParseBool`.
    - `compression-level`: parsed as base-10 int64, then cast to `int`.
- **Dependencies**: `strconv`, `github.com/pkg/errors`, and package-level `Type`/`Config` APIs (`Parse`, `New`, `SetForce`, `SetLevel`).
- **Integration role**: Entry-point adapter from stringly-typed build/export options into strongly-typed compression behavior used by the rest of the package.
- **Risks**
  - `int64 -> int` cast may truncate on narrow platforms (unlikely in typical BuildKit targets, but implicit).
  - Error messages include raw input values; useful for debugging but exposes exact input.
- **Study notes**
  - `force-compression=""` semantic is intentional CLI-friendly shorthand.
  - Unknown `compression` values fail early through `Parse`.

### `compression.go`
- **Purpose**: Core abstraction and shared utilities for layer compression formats, media-type conversion, and compression detection.
- **Important symbols/config**
  - Interfaces/types: `Type`, `Compressor`, `Decompressor`, `Finalizer`, `Config`.
  - Concrete types: `Uncompressed`, `Gzip`, `EStargz`, `Zstd` (`Nydus` added under build tag in another file).
  - `Default = Gzip`.
  - Parsing helpers: `parse(string)`, `fromMediaType(string)`.
  - Media-type maps: `toDockerLayerType`, `toOCILayerType`, plus Docker zstd suffix constant.
  - Detection:
    - `DetectLayerMediaType(...)` and `detectCompressionType(...)` inspect bytes/footer (`estargz` footer, gzip magic, zstd magic).
  - Conversion:
    - `convertLayerMediaType`, `ConvertAllLayerMediaTypes`.
  - Shared decompression path: `decompress(...)` dispatches estargz-aware or generic containerd decompressor.
- **Dependencies**
  - Containerd content/images/compression packages, stargz snapshotter, OCI spec, digest, BuildKit logging/io helpers.
- **Integration role**
  - Central contract used by per-format files (`gzip.go`, `zstd.go`, `estargz.go`, etc.).
  - Bridges Docker vs OCI media-type ecosystems during export/import.
- **Risks**
  - `DetectLayerMediaType` only returns uncompressed/gzip(estargz) paths; zstd detection exists in `detectCompressionType` but not handled in that switch, so zstd callers receive error.
  - Map-based detection loop over signatures is currently safe (distinct prefixes), but map iteration order is nondeterministic in Go.
  - Unknown media types are passed through with warning in conversion, which can hide incompatibilities until later.
- **Study notes**
  - `EStargz` is treated as gzip media type for descriptor typing but distinguished by footer/content checks.
  - `Type.OnlySupportOCITypes()` is key for higher-level manifest/export logic.

### `estargz.go`
- **Purpose**: Implements `Type` behavior for eStargz, including losless tar-to-eStargz conversion, metadata finalization, and eStargz detection/caching.
- **Important symbols/config**
  - `EStargzAnnotations`: TOC digest + uncompressed size annotation keys.
  - Cache label: `buildkit.io/compression/estargz`.
  - `estargzType.Compress(...)`:
    - Requires requested media type resolving to `Gzip`.
    - Streams via `io.Pipe` + goroutine.
    - Uses `estargz.NewWriterLevel`, `AppendTarLossLess`, `Close` for TOC digest.
    - Parallel blob metadata computation via `calculateBlobInfo()`.
    - Returns `Finalizer` that writes `labels.LabelUncompressed` into content store and returns annotations.
  - `Is(...)`: verifies footer + TOC-only tail tar entry, caches boolean in content labels.
  - `NeedsComputeDiffBySelf()` returns `true`; `OnlySupportOCITypes()` returns `true`.
- **Dependencies**
  - Containerd content/images/labels/compression, stargz snapshotter estargz, OCI descriptors, digest, tar/gzip primitives.
- **Integration role**
  - Enables lazy-pull-friendly eStargz generation while maintaining reproducible tar semantics (`AppendTarLossLess`).
  - Supplies required labels/annotations consumed by downstream snapshotters/runtimes.
- **Risks**
  - Concurrency path (`io.Pipe` + goroutine + shared `cInfo/writeErr`) is correctness-sensitive; finalize before complete write yields explicit error.
  - `Is(...)` returns `(false, nil)` when `cs.Info` fails, potentially masking store-read issues.
  - Comment notes inability to losslessly handle input tar containing `stargz.index.json`.
- **Study notes**
  - `calculateBlobInfo()` computes both compressed digest and uncompressed diffID by teeing and decompressing stream.
  - eStargz is logically gzip media type with extra structure/signals.

### `gzip.go`
- **Purpose**: Implements standard gzip `Type`.
- **Important symbols/config**
  - `Compress(...)` returns writer factory using `gzipWriter(comp)`.
  - `NeedsConversion(...)`:
    - Converts if non-layer? no.
    - Converts if current type is not plain gzip or blob is estargz.
  - `NeedsComputeDiffBySelf(...)` true only when custom level is set (containerd differ limitation).
  - `MediaType()`: `ocispecs.MediaTypeImageLayerGzip`.
  - `gzipWriter`: defaults to `gzip.DefaultCompression`, overridden by `Config.Level`.
- **Dependencies**: stdlib `compress/gzip`, containerd content/images, OCI spec, shared `decompress`.
- **Integration role**
  - Default path (`Default = Gzip`) for most layer compression.
  - Explicitly differentiates estargz vs plain gzip in conversion logic.
- **Risks**
  - Compression level validation delegated to `gzip.NewWriterLevel`; bad values fail at writer creation time.
  - estargz detection call can add content-store lookup overhead in conversion checks.
- **Study notes**
  - Gzip path is OCI and Docker compatible (`OnlySupportOCITypes=false`).

### `nydus.go` *(build tag: `nydus`)*
- **Purpose**: Optional Nydus compression backend enabled only when compiled with `-tags nydus`.
- **Important symbols/config**
  - Adds Nydus media type into both media-type conversion maps at `init()`.
  - Overrides `Parse`/`FromMediaType` behavior to recognize `"nydus"` and Nydus media type.
  - `Compress(...)`:
    - Uses `nydusify.Pack`.
    - Finalizer writes `labels.LabelUncompressed` and annotation `LayerAnnotationNydusBlob=true`.
  - `Decompress(...)` via `nydusify.Unpack` through `io.Pipe`.
  - `NeedsConversion(...)`: converts non-layer false; if already verified Nydus blob then false, else true.
  - `OnlySupportOCITypes()` true; `MediaType()` is Nydus blob media type.
  - `Is(...)` requires media type + annotation + content existence.
- **Dependencies**
  - `containerd/nydus-snapshotter/pkg/converter` plus containerd content/images/labels and OCI types.
- **Integration role**
  - Extends base compression framework without touching non-nydus builds; handled via build tags and parse/media-type hooks.
- **Risks**
  - `NeedsConversion`: on `Is(...)` error returns `(true, nil)`, preferring conversion over surfacing error (may hide root cause).
  - `Decompress(...)` does not close `ra` explicitly; relies on unpack/pipe lifecycle.
- **Study notes**
  - Nydus support is compile-time optional and changes package API behavior (`Parse`, `FromMediaType`) under tag.

### `parse.go` *(build tag: `!nydus`)*
- **Purpose**: Non-nydus build shim exposing `Parse` and `FromMediaType` by delegating to internal `parse`/`fromMediaType`.
- **Important symbols/config**
  - `Parse(t string)`, `FromMediaType(mediaType string)` are thin wrappers.
- **Dependencies**: only package-internal helpers.
- **Integration role**
  - Keeps public API stable across build variants; nydus build replaces these wrappers with augmented versions.
- **Risks**
  - None significant; behavior purely delegated.
- **Study notes**
  - Build-tag split is the mechanism for optional codec registration without runtime plugin system.

### `uncompressed.go`
- **Purpose**: Implements no-compression `Type`.
- **Important symbols/config**
  - `Compress(...)`: passthrough writer (`iohelper.NopWriteCloser`).
  - `Decompress(...)`: returns raw content reader (`iohelper.ReadCloser(ra)`).
  - `NeedsConversion(...)`: true only when descriptor is layer type and not already uncompressed.
  - `NeedsComputeDiffBySelf()` false; `OnlySupportOCITypes()` false.
  - `MediaType()`: `ocispecs.MediaTypeImageLayer`.
- **Dependencies**: containerd content/images, BuildKit `iohelper`, OCI spec.
- **Integration role**
  - Baseline codec for already-uncompressed layers and for compression detection fallback.
- **Risks**
  - Raw passthrough means no integrity transformations; correctness depends entirely on upstream layer data.
- **Study notes**
  - Acts as safe default in `detectCompressionType` when signatures/footers are absent.

### `zstd.go`
- **Purpose**: Implements zstd `Type` with configurable level mapping.
- **Important symbols/config**
  - `Compress(...)` uses `zstdWriter(comp)`.
  - `NeedsConversion(...)`: converts if descriptor is layer and current media type is not zstd.
  - `NeedsComputeDiffBySelf()` true.
  - `MediaType()`: `ocispecs.MediaTypeImageLayerZstd`.
  - `toZstdEncoderLevel(level int)` maps integer levels to klauspost encoder presets:
    - `<0` default, `<3` fastest, `<7` default, `<9` better, else best.
- **Dependencies**: `github.com/klauspost/compress/zstd`, containerd content/images, OCI spec, shared `decompress`.
- **Integration role**
  - Provides modern higher-ratio compression option within same `Type` contract.
- **Risks**
  - Coarse level mapping may not match user expectations of exact zstd level semantics.
  - Any non-zstd media type must be converted before use, so mixed-manifest environments need media conversion paths correct.
- **Study notes**
  - Unlike gzip, zstd always reports `NeedsComputeDiffBySelf=true`, indicating tighter coupling to package-managed diff/compress flow.

