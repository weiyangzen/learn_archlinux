# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/gha/gha.go

Source group: `group-033538-15a53595320d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/gha/gha.go`

### Purpose
Implements BuildKit remote cache export/import over GitHub Actions Cache (GHA), including:
- Cache layer/index upload and retrieval.
- Scope-based cache keying.
- Optional signature generation and verification for cache index integrity/policy enforcement.

### Important Symbols and Configuration
- `Config`: runtime settings parsed from exporter/importer attrs (`scope`, `token`, `url`, `url_v2`, `repository`, `ghtoken`, `version`, `timeout`) plus `ghatypes.CacheConfig` (sign/verify policy fields are consumed from this embedded config).
- `getConfig(...)`: validates required `token`/`url`, derives API version, parses timeout, fills defaults (`scope=buildkit`, `timeout=10m`).
- `ResolveCacheExporterFunc` / `ResolveCacheImporterFunc`: BuildKit hook factories.
- `exporter.Finalize(...)`: core export path:
  - marshals cache chains,
  - uploads missing layer blobs (`buildkit-blob-1-<digest>`),
  - writes mutable index key (`index-<scope>-1-<hashed-gha-scope>[-sig]`),
  - optionally runs external signer command and uploads signature blob.
- `importer.loadScope(...)`: core import path:
  - loads index,
  - optionally loads/verifies signature,
  - rebuilds `v1.CacheChains`.
- `verifySignature(...)`: policy checks over verifier output:
  - signer presence,
  - timestamp/tlog thresholds,
  - certificate summary field pattern matching (`simplePatternMatch`).

### Dependencies
- BuildKit cache/solver/session/worker internals (`remotecache`, `v1`, `solver`, `worker`).
- GitHub Actions cache client: `github.com/tonistiigi/go-actions-cache` (runtime API + REST API for active key listing).
- OCI/containerd primitives (`ocispecs.Descriptor`, `content`, digest, labels).
- Sigstore/policy verification (`policy-helpers`, `sigstore-go` certificate summary).
- Concurrency/utilities: `errgroup`, `sync`, progress/logging/tracing.

### Integration Role
Acts as BuildKit’s GHA backend adapter:
- Export side translates cache chains into GHA blobs + index metadata.
- Import side reconstructs cache managers from GHA scopes for solver reuse.
- Signature flow is layered on top of existing index format without changing layer blob storage.

### Risks and Edge Cases
- External signing command (`exec.CommandContext`) is config-driven; failures or bad output block signed export.
- Signature verification policy is strict and can fail on threshold or cert-field mismatch; wildcard matcher is intentionally simple (`*`, prefix/suffix/contains only).
- API version detection includes heuristics from URL; misconfiguration may route to wrong endpoint behavior.
- Export layer upload is serialized (`TODO: push parallel`), potentially slow on large caches.
- `ReaderAt` uses `context.TODO()` for download call, so cancellation propagation is weaker there.
- Active key map optimization depends on `repository` + `ghtoken`; otherwise falls back to per-key existence checks.

### Study Notes
- Key namespace versioning is hardcoded via `version = "1"` and reused in blob/index keys.
- Signed and unsigned indexes are explicitly separated by `-sig` suffix in index key.
- Import resolves all available GHA scopes concurrently, then combines cache managers (`solver.NewCombinedCacheManager`).
- Layer annotations carry `DiffID`, size, media type, optional `buildkit/createdat`; missing annotations are treated as hard errors.

