# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/build/disk_usage.go

Source group: `group-037341-e74cc881d905`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [build.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/build/build.go)
- **Purpose**: Defines minimal build-result and builder-selection API types shared across Moby Engine API and clients.
- **Important symbols/configuration**:
  - `type BuilderVersion string`: version selector abstraction.
  - `const BuilderV1 = "1"`: legacy daemon builder.
  - `const BuilderBuildKit = "2"`: BuildKit-backed builder.
  - `type Result struct { ID string }`: successful build image identifier payload.
- **Dependencies**: No imports; pure type declarations.
- **Integration role**: Acts as a stable contract type for API request/response plumbing where builder backend selection and build output ID are exchanged.
- **Risks**:
  - Stringly-typed version values (`"1"`, `"2"`) are easy to misuse if hardcoded elsewhere.
  - Adding new builder versions requires coordinated client/server handling to avoid silent fallback or rejection.
- **Study notes**:
  - Track call sites that serialize/deserialize `BuilderVersion`.
  - Confirm how unknown builder values are validated in API handlers.

### [cache.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/build/cache.go)
- **Purpose**: Models build-cache records and prune-report responses for build cache lifecycle APIs.
- **Important symbols/configuration**:
  - `CacheRecord`: metadata for one cache entry (`ID`, `Parents`, usage flags, `Size`, timestamps, `UsageCount`).
  - `CachePruneReport`: response model for `POST "/build/prune"` with deleted cache IDs and reclaimed bytes.
  - Notable tag: `Parents []string 'json:" Parents,omitempty"'` includes a leading space in JSON key.
- **Dependencies**: Imports `time` for `CreatedAt` and optional `LastUsedAt`.
- **Integration role**: Shared schema between daemon cache accounting/pruning internals and external API consumers (CLI, SDKs, tooling).
- **Risks**:
  - The `Parents` JSON tag appears malformed (`" Parents"`), potentially causing wire-format mismatch for strict consumers.
  - `LastUsedAt *time.Time` requires nil-safe handling; absent values may represent never-used records.
  - `int64`/`uint64` size semantics must remain consistent across API boundaries.
- **Study notes**:
  - Verify whether the space in `Parents` tag is intentional legacy compatibility or vendored typo.
  - Check prune endpoint implementations for ordering/meaning of `CachesDeleted`.

### [disk_usage.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/build/disk_usage.go)
- **Purpose**: Generated swagger model for aggregate build-cache disk usage reporting.
- **Important symbols/configuration**:
  - `DiskUsage` fields: `ActiveCount`, `Items []CacheRecord`, `Reclaimable`, `TotalCount`, `TotalSize`.
  - `json:",omitempty"` tags across fields.
  - Header marks it as generated: “DO NOT EDIT.”
- **Dependencies**: Depends on `CacheRecord` type from same package.
- **Integration role**: API-facing summary object for build cache usage endpoints; composes per-record details plus totals for UI/CLI reporting and cleanup decisions.
- **Risks**:
  - Manual edits will be overwritten on swagger regeneration.
  - Aggregate fields can drift from `Items` if producer logic is inconsistent.
  - `omitempty` can hide zero-values, which may affect clients expecting explicit zeros.
- **Study notes**:
  - Locate swagger spec source that generates this model for authoritative changes.
  - Validate invariants in producers (`TotalCount == len(Items)` where applicable, reclaimable logic alignment).

