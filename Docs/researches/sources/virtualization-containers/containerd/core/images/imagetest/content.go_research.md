# Research: sources/virtualization-containers/containerd/core/images/imagetest/content.go

Source group: `group-028380-854c5fd956ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/core/images/imagetest/content.go`

**Purpose**
- Provides test-only builders and mutators for image graph content (index/manifest/config/layers) backed by a temporary containerd local content store.
- Keeps an in-memory `Content` tree alongside stored blobs so tests can reason about descriptors and expected sizes.

**Important symbols / configuration**
- `type Content`: test model node (`Descriptor`, `Labels`, `Size`, `Children`).
- `type ContentStore`: wraps `content.Store` plus `context.Context` and `*testing.T`; all helpers fail fast via `t.Fatal`.
- Constructors/builders:
  - `NewContentStore(...)` uses `local.NewLabeledStore(tempDir, newMemoryLabelStore())`.
  - `Index(...)`, `Manifest(...)`, `Blob(...)`, `RandomBlob(...)`, `JSONObject(...)`.
- Tree mutation/traversal:
  - `Walk(c, fn)` recursively applies `fn` and returns updated tree.
  - `AddPlatform`, `LimitChildren`, `StripLayers`.
- Content generator pattern:
  - `type ContentCreator func(ContentStore) Content`
  - `SimpleManifest(layerSize)`, `SimpleIndex(manifests, layerSize)`.
- Label backend:
  - `memoryLabelStore` implements `local.LabelStore` (`Get`, `Set`, `Update`) with mutex + map.

**Dependencies**
- Containerd: `core/content`, `core/images`, `plugins/content/local`.
- OCI/image: `opencontainers/go-digest`, `ocispec v1`.
- Stdlib: `bytes`, `context`, `encoding/json`, `math/rand`, `sync`, `testing`.

**Integration role**
- Central fixture utility for `imagetest` package: builds realistic descriptor DAGs and corresponding content-store state for image-related tests.
- Supports scenario composition (e.g., stripped layers, limited index children, platform-tagged descriptors) while preserving test-controlled size metadata.

**Risks / caveats**
- `RandomBlob` is deterministic (`seed = n`), so “random” data repeats for same size.
- `Blob` ref is only digest string (`TODO` notes missing random component); potential writer ref collisions in concurrent/complex tests.
- `StripLayers` deletes blobs from store and sets `Size.Content=0`; callers must rely on returned tree to avoid stale expectations.
- `Walk` rewrites children recursively; non-recursive mutations like `LimitChildren` only affect one level.
- `memoryLabelStore.Get` returns underlying map reference (no copy), so external mutation can bypass locking discipline.

**Study notes**
- This file models two parallel truths in tests: actual stored bytes vs. synthetic `Content.Size` accounting; tests must keep both aligned through helpers.
- Size aggregation semantics (including duplicate-count behavior) are implemented in `size.go`, not here.

---

### FILE: `sources/virtualization-containers/containerd/core/images/imagetest/size.go`

**Purpose**
- Defines size-accounting structure and recursive calculators for `imagetest.Content` trees.

**Important symbols / configuration**
- `type Size` fields:
  - `Manifest`: descriptor-reported size sum.
  - `Content`: stored-blob size sum.
  - `Unpacked`: per-snapshotter unpacked usage.
  - `Uncompressed`: uncompressed tar-stream estimate.
- `type ContentSizeCalculator func(Content) int64`.
- Calculators:
  - `SizeOfManifest(Content) int64`
  - `SizeOfContent(Content) int64`

**Dependencies**
- No imports; depends on `Content` type from same package.

**Integration role**
- Used by tests to compute expected totals from the synthetic content tree created in `content.go`.
- Makes accounting behavior explicit and reusable across test cases.

**Risks / caveats**
- Both recursive calculators intentionally do **not** deduplicate shared blobs/descriptors; DAGs with reused content will be overcounted relative to unique-store accounting.
- Correctness depends on `Content.Size` being maintained accurately by builders/mutators.

**Study notes**
- This module is minimal by design: it encodes “structural sum” semantics, not real store usage semantics.  
- `Unpacked`/`Uncompressed` are data holders only in this file; no calculators here for those dimensions.

