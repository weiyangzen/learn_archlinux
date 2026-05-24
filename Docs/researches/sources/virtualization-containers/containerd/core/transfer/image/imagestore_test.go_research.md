# Research: sources/virtualization-containers/containerd/core/transfer/image/imagestore_test.go

Source group: `group-028422-5443fb36f9bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/core/transfer/image/imagestore.go`

**Purpose**
- Implements `image.Store`, a transfer plugin component that can act as both image source/lookup and destination/store for containerd image transfer workflows.
- Handles image naming/reference resolution (primary name + extra references), platform filtering for content traversal, unpack configuration, and protobuf `Any` serialization for transfer RPC boundaries.

**Important symbols / configuration**
- `init()` registers plugin mapping: `transfertypes.ImageStore` -> `Store`.
- `Store` fields:
  - Naming/reference: `imageName`, `extraReferences []Reference`
  - Metadata/filter behavior: `imageLabels`, `platforms`, `allMetadata`, `manifestLimit`, `labelMap`
  - Post-transfer behavior: `unpacks []transfer.UnpackConfiguration`
- `Reference` flags drive prefix/reference behavior:
  - `IsPrefix`, `AllowOverwrite`, `AddDigest`, `SkipNamedDigest`.
- Option constructors:
  - `WithImageLabels`, `WithPlatforms`, `WithManifestLimit`, `WithAllMetadata`
  - `WithNamedPrefix`, `WithDigestRef`, `WithExtraReference`, `WithUnpack`.
- `ImageFilter(...)` composes handler pipeline:
  - label mapping via `images.SetChildrenMappedLabels`
  - platform gating via `images.FilterPlatforms` or `remotes.FilterManifestByPlatformHandler` when `allMetadata=true`
  - optional `images.LimitManifests`.
- `Store(...)` core write logic:
  - Two branches:
    - Annotation-driven (`io.containerd.import.ref-source=annotation`): resolve name from descriptor annotations.
    - Non-annotation branch: uses explicit `imageName` and concrete extra refs (+digest when configured).
  - Adds GC labels (`containerd.io/gc.bref.image`, `containerd.io/gc.expire`) to extra refs when a primary image exists.
  - Upsert-like behavior: `Create`, then `Update` on already-exists, retry create if concurrent delete occurs.
- Serialization:
  - `MarshalAny`/`UnmarshalAny` map Store state to/from `transfertypes.ImageStore`.
  - Helpers: `referencesToProto`, `referencesFromProto`, `unpackToProto`, `unpackFromProto`.
- `Lookup(...)` supports exact names only; prefix lookups on export are explicitly `ErrNotImplemented`.

**Dependencies**
- containerd subsystems: `core/images`, `core/content`, `core/remotes`, `core/transfer`, `core/streaming`, `core/images/archive`.
- API/proto types: `api/types`, `api/types/transfer`.
- OCI/platform libs: `ocispec`, `platforms`.
- Error/type helpers: `errdefs`, `typeurl`.
- Go stdlib: `maps`, `time`, `fmt`, `context`.

**Integration role**
- Sits on transfer path between descriptor traversal and image metadata persistence.
- Encodes policy for “what image references get created” during import/export.
- Ensures auxiliary references are GC-linked to primary image lifecycle when applicable.

**Risks / edge cases**
- Annotation handling mutates `desc.Annotations` by deleting `io.containerd.import.ref-source`; callers reusing descriptor map may observe side effects.
- Prefix lookup not implemented in `Lookup`; export flows requiring prefix expansion must handle this upstream.
- `SkipNamedDigest` semantics are intentionally branch-specific; easy to misread unless tests/docs are consulted.
- GC expire label uses current time; behavior depends on collector timing and could be surprising if misunderstood.
- Name resolution relies on annotation correctness and prefix cleanup (`archive.AddRefPrefix` / `FilterRefPrefix`); malformed refs silently drop to empty -> potential `ErrNotFound`.

**Study notes**
- Read `imageName(...)` carefully: precedence is containerd annotation first, then OCI ref annotation; cleanup behavior differs by source.
- Key design distinction: annotation branch resolves per-descriptor refs; non-annotation branch records top-level references directly.
- The upsert loop is concurrency-aware and worth reusing as a pattern for eventually-consistent metadata stores.

---

### FILE: `sources/virtualization-containers/containerd/core/transfer/image/imagestore_test.go`

**Purpose**
- Validates reference resolution/storage semantics (`TestStore`) and retrieval semantics (`TestLookup`) for `Store`.
- Provides an in-memory `images.Store` test double (`simpleImageStore`) to exercise create/update/get behavior and error paths.

**Important symbols / configuration**
- `TestStore` table-driven scenarios cover:
  - Prefix matching, overwrite behavior, tag-only annotation expansion.
  - Digest reference generation (`AddDigest`) and suppression (`SkipNamedDigest`).
  - Annotation-source vs no-annotation behavior split.
  - Primary image + extra reference combinations.
  - Error conditions: unresolved refs and no references -> `ErrNotFound`.
- GC label assertions:
  - Primary image should not receive GC back-reference labels.
  - Extra refs get `gc.bref.image` + RFC3339 `gc.expire` only when primary exists.
- `TestLookup` covers:
  - Single/multiple exact references.
  - References-only mode.
  - Prefix reference rejection -> `ErrNotImplemented`.
- `simpleImageStore`:
  - Mutex-protected map.
  - Implements `Get/List/Create/Update/Delete` with containerd-style `errdefs`.
  - No filter support in `List`; ignores fieldpaths in `Update`.

**Dependencies**
- Uses `testing`, `context`, `errors`, `sort`, `sync`, `time`.
- containerd: `core/images`, `errdefs`.
- OCI/digest: `ocispec`, `go-digest`.

**Integration role**
- Acts as executable spec for nuanced reference policy, especially digest/prefix behavior and GC label lifecycle coupling.
- Guards against regressions in import annotation handling and export lookup limitations.

**Risks / test gaps**
- In-memory store does not model backend filtering/index behavior or transactional race complexity beyond simple create/update retry.
- `ImageFilter`, proto marshal/unmarshal helpers, and `UnpackPlatforms` are not directly tested here.
- Prefix lookup remains unimplemented by design; no forward-compat test for future implementation contract.

**Study notes**
- The comment and case `ImageNameWithPrefixAddDigestSkipNamed` is crucial: `SkipNamedDigest` only suppresses digest refs in annotation-resolved branch, not no-annotation branch.
- Tests encode expected name order in `TestStore` (not sorted), so implementation append order is part of effective contract.
- Useful starting point for understanding behavior changes: extend this table first before touching `Store(...)` logic.

