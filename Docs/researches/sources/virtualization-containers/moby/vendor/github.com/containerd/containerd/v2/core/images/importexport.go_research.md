# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/images/importexport.go

Source group: `group-033142-c3052920ea34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/images/annotations.go`
- **Purpose:** Defines containerd-specific OCI descriptor annotation keys used during image graph traversal and image record creation.
- **Important symbols/configuration:**  
  - `AnnotationImageName`: stores image `Name` on an `index.json` descriptor.  
  - `AnnotationManifestSubject`: marks a descriptor as a referrer to a subject manifest; prevents creating a new image record for that descriptor.
- **Dependencies:** None beyond package scope constants.
- **Integration role:** Consumed by label/referrer logic in this package (notably GC label classification in `mediatypes.go` and referrer wiring in `handlers.go`).
- **Risks:** Annotation key changes would silently break interoperability with existing metadata/GC/referrer behavior.
- **Study notes:** Treat these as protocol-like stable keys; grep usage before modifying.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/images/diffid.go`
- **Purpose:** Computes or retrieves a layer’s uncompressed digest (`diffID`) from a blob descriptor.
- **Important symbols/configuration:**  
  - `GetDiffID(ctx, cs, desc)` fast-paths uncompressed media types by returning `desc.Digest`.  
  - Uses `labels.LabelUncompressed` cache in content metadata.  
  - Fallback decompresses stream and hashes canonical digest, then writes label back via `cs.Update`.
- **Dependencies:** `content.Store`, OCI descriptor/media types, `compression.DecompressStream`, `go-digest`, containerd labels/logging.
- **Integration role:** Bridges packed layer blobs and unpacked rootfs identity; supports verification and unpack workflows.
- **Risks:** Full-stream decompression is expensive; label update failure is only warned (not fatal), so repeated recomputation can occur.
- **Study notes:** Subtle lifecycle detail: reader is deferred closed and also explicitly closed before update; worth checking for duplicate-close assumptions in store impls.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/images/handlers.go`
- **Purpose:** Provides the descriptor-walk/dispatch framework and composable handler wrappers for image graph processing.
- **Important symbols/configuration:**  
  - Control errors: `ErrSkipDesc`, `ErrStopHandler`, `ErrEmptyWalk`.  
  - Core traversal APIs: `Walk` (sync DFS-ish), `WalkNotEmpty`, `Dispatch` (parallel via `errgroup` + optional `semaphore`).  
  - Wrappers: `Handlers`, `ChildrenHandler`, `SetReferrers`, `SetChildrenLabels`/`SetChildrenMappedLabels`, `FilterPlatforms`, `LimitManifests`.
- **Dependencies:** `content` provider/manager interfaces, platform matcher/comparer, OCI descriptors, `errdefs`, Go `slices/sort/strings`.
- **Integration role:** Central orchestration layer used by pull/fetch/GC labeling/platform filtering pipelines.
- **Risks:**  
  - `Dispatch` recursion plus concurrency can amplify work if handler expands wide trees.  
  - Label key shaping (`.sha256.` truncation, index suffixing) is easy to misuse and impacts GC reachability.  
  - `LimitManifests` only applies for index media types; callers may assume broader filtering.
- **Study notes:** Understand wrapper order effects; e.g., filtering before labeling changes what gets pinned for GC.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/images/image.go`
- **Purpose:** Defines image metadata model and high-level image graph resolution helpers (manifest/config/platform/size/check/children).
- **Important symbols/configuration:**  
  - `Image` struct (`Name`, `Labels`, `Target`, timestamps) and `Store` interface CRUD.  
  - Delete opts: `SynchronousDelete`, `DeleteTarget`.  
  - Resolution utilities: `Manifest`, `Config`, `Platforms`, `RootFS`, `Check`, `Children`, `ConfigPlatform`, `validateMediaType`.  
  - `Size` sums descriptor sizes using handler composition.
- **Dependencies:** `content.Provider`, platform matching/sorting, OCI spec structs, digest, `errdefs`, logging, JSON parsing.
- **Integration role:** Core read-path abstraction mapping an image target descriptor to platform-specific manifest/config/layers; used by lifecycle and verification flows.
- **Risks:**  
  - Platform-selection semantics are nuanced (descriptor platform vs config-derived platform fallback).  
  - `Check` sets `available=true` even when `missing` is non-empty (caller must inspect `missing`).  
  - Media-type validation intentionally rejects schema1 and mismatched manifest/index payloads.
- **Study notes:** `Manifest` behavior is key to most APIs; trace it first when debugging cross-platform pulls.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/images/importexport.go`
- **Purpose:** Declares minimal interfaces for image tar stream import/export.
- **Important symbols/configuration:**  
  - `Importer.Import(ctx, store, reader) -> root descriptor`  
  - `Exporter.Export(ctx, store, desc, writer)`
- **Dependencies:** `content.Store`/`content.Provider`, OCI descriptor, `io.Reader`/`io.Writer`.
- **Integration role:** Contract boundary for archive format implementations outside this file.
- **Risks:** Interface-only; correctness depends entirely on implementations (streaming errors, descriptor integrity, media type handling).
- **Study notes:** Use as seam for pluggable archive backends and tests with fake content stores.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/images/mediatypes.go`
- **Purpose:** Central media-type constants and classification utilities for manifests, indexes, layers, configs, attestations, and checkpoint artifacts.
- **Important symbols/configuration:**  
  - Docker/OCI/containerd media type constants plus encrypted/in-toto variants.  
  - `DiffCompression` and `parseMediaTypes` for compression inference.  
  - Type predicates: `IsLayerType`, `IsManifestType`, `IsIndexType`, `IsConfigType`, `IsKnownConfig`, `IsAttestationType`, `IsNonDistributable`.  
  - GC label policy: `ChildGCLabels`, `ChildGCLabelsFilterLayers`.
- **Dependencies:** `ocispec`, `errdefs`, basic string/sort utilities.
- **Integration role:** Shared decision engine for traversal, unpack/compression logic, and GC reference labeling across the images package.
- **Risks:**  
  - `parseMediaTypes` sorts suffixes; logic relying on suffix order must be careful.  
  - Unknown/mis-typed media types propagate to `ErrNotImplemented` or generic GC label buckets.  
  - Deprecated non-distributable/legacy handling still present and can confuse policy decisions.
- **Study notes:** `ChildGCLabels` is security/retention-critical; referrer annotation path maps to dedicated `...referrer.sha256.` label namespace.

