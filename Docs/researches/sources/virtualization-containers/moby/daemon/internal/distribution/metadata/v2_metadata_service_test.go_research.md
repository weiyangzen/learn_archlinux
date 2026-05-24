# Research: sources/virtualization-containers/moby/daemon/internal/distribution/metadata/v2_metadata_service_test.go

Source group: `group-032449-07f51cf7389e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/internal/distribution/metadata/metadata.go`
- **Purpose**: Defines a goroutine-safe metadata KV abstraction (`Store`) and a filesystem-backed implementation (`FSMetadataStore`) used to persist distribution mapping data by `namespace/key`.
- **Important symbols/configuration**:
  - `Store` interface: `Get`, `Set`, `Delete`.
  - `FSMetadataStore`: embeds `sync.RWMutex`, stores under `basePath`.
  - `NewFSMetadataStore`: creates `basePath` with `0700`.
  - `Set`: ensures parent dir with `0755`, writes via `atomicwriter.WriteFile(..., 0644)` for atomic replacement.
- **Dependencies**: stdlib `os`, `filepath`, `sync`; external `github.com/moby/sys/atomicwriter`.
- **Integration role**: Persistence layer for higher-level metadata services (notably v2 layer/digest mapping in the adjacent file).
- **Risks**:
  - `path(namespace,key)` directly joins unvalidated input; callers must ensure no traversal-like values.
  - Permission model is mixed (`basePath` private, but subdirs/files are world-readable by mode bits if filesystem policy permits).
  - Locking is process-local only; no cross-process coordination.
- **Study notes**:
  - Atomic writes protect against partial-file corruption on crashes.
  - `Delete` directly returns `os.Remove` errors (`ENOENT` propagates).

### `sources/virtualization-containers/moby/daemon/internal/distribution/metadata/v2_metadata_service.go`
- **Purpose**: Implements v2 distribution metadata mapping:
  - `DiffID -> []V2Metadata`
  - `Digest -> DiffID`
  with optional credential-scoped HMAC tagging.
- **Important symbols/configuration**:
  - `V2MetadataService` interface and `v2MetadataService` impl.
  - `V2Metadata`: `Digest`, `SourceRepository`, `HMAC`.
  - `maxMetadata = 50`: per-`DiffID` retention cap.
  - Namespaces: `"v2metadata-by-diffid"` and `"diffid-by-digest"`.
  - HMAC helpers:
    - `ComputeV2MetadataHMACKey(authConfig)` derives key from credential subset JSON then digest.
    - `ComputeV2MetadataHMAC` / `CheckV2MetadataHMAC`.
- **Dependencies**: stdlib `crypto/*`, `encoding/*`, `errors`; `registry.AuthConfig`, `layer.DiffID`, `opencontainers/go-digest`.
- **Integration role**: Bridges registry-facing digests and daemon layer diff IDs; supports selecting metadata tied to specific auth context without storing raw credentials.
- **Risks**:
  - `Add` ignores `GetMetadata` errors (treats as empty), which can mask read/corruption issues.
  - `Add` performs two writes (`diffid` list then `digest` index) without transaction; crash/failure can leave inconsistent state.
  - `Remove` updates/deletes only `diffid` metadata file; reverse `digest->diffid` key is not deleted, so stale index entries are possible.
  - HMAC input is concatenated bytes of digest+repo without explicit delimiter; practical ambiguity is low due digest format but structurally worth noting.
- **Study notes**:
  - `store == nil` mode makes `Add/Remove` no-op but `Get*` error, enabling degraded operation.
  - Duplicate prevention uses full struct equality (`oldMeta != metadata`), so same digest with different repo/HMAC is preserved as distinct entry.

### `sources/virtualization-containers/moby/daemon/internal/distribution/metadata/v2_metadata_service_test.go`
- **Purpose**: Validates core behavior of `V2MetadataService` against `FSMetadataStore`.
- **Important symbols/configuration**:
  - `TestV2MetadataService` covers:
    - basic `Add`/`GetMetadata`,
    - retention limit (`min(len, 50)`),
    - non-existent lookup errors for both directions,
    - overwrite behavior for digest-to-diffID mapping.
  - `randomDigest()` generates pseudo-random sha256-like digest strings.
- **Dependencies**: stdlib `testing`, `reflect`, `math/rand`, `encoding/hex`; `layer`, `go-digest`.
- **Integration role**: Regression guard for persistence/mapping semantics expected by distribution flows.
- **Risks/gaps in coverage**:
  - No tests for `Remove` behavior, especially stale reverse index concern.
  - No tests for HMAC helpers (`TagAndAdd`, `CheckV2MetadataHMAC`, key derivation).
  - No fault-injection tests for partial write failure/inconsistent two-key updates.
  - No concurrency tests.
- **Study notes**:
  - Uses temp dir-backed real FS store, so it exercises on-disk JSON and namespace keying.
  - Validates that latest 50 entries are retained (oldest dropped).

