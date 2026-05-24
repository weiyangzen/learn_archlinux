# Research: sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/build/disk_usage.go

Source group: `group-033731-ca68aa1f3b53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/build/build.go`

- **Purpose**: Defines core build API types for selecting builder backend and returning build success identity.
- **Important symbols/config**
  - `type BuilderVersion string`
  - `const BuilderV1 = "1"`: legacy daemon builder.
  - `const BuilderBuildKit = "2"`: BuildKit-backed builder.
  - `type Result struct { ID string }`: build result image ID.
- **Dependencies**: No imports; pure type definitions.
- **Integration role**: Shared contract type between Docker Engine API server/client for build request options and response payloads.
- **Risks**
  - Wire values are stringly-typed (`"1"`, `"2"`); callers must pass exact constants.
  - `Result.ID` is minimal and may not capture richer metadata (digest, warnings, etc.).
- **Study notes**
  - Track where `BuilderVersion` is parsed/validated in request handlers.
  - Compare behavior differences between v1 and BuildKit code paths.

---

## File: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/build/cache.go`

- **Purpose**: Models build cache records and prune response payload for build-cache lifecycle APIs.
- **Important symbols/config**
  - `type CacheRecord` with identity, lineage (`Parents`), usage flags (`InUse`, `Shared`), size, timestamps, and `UsageCount`.
  - `type CachePruneReport` for `POST /build/prune` response: `CachesDeleted`, `SpaceReclaimed`.
- **Dependencies**
  - Imports `time` for `CreatedAt` and `LastUsedAt *time.Time`.
- **Integration role**
  - Used in cache inspection/usage reporting and prune operations; likely consumed by CLI/API clients for cleanup decisions.
- **Risks**
  - `Parents` tag is `json:" Parents,omitempty"` (leading space). This likely serializes as key `" Parents"` instead of `"Parents"`, which can break interoperability/parsing expectations.
  - Mixed pointer/non-pointer times require careful nil handling (`LastUsedAt` may be absent).
- **Study notes**
  - Verify whether the leading-space JSON tag is intentional, inherited bug, or fixed upstream.
  - Check how `UsageCount` and `Shared` are computed across builder backends.

---

## File: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/build/disk_usage.go`

- **Purpose**: Generated swagger model for aggregate build-cache disk usage reporting.
- **Important symbols/config**
  - `type DiskUsage` fields:
    - `ActiveCount`, `TotalCount`
    - `Items []CacheRecord`
    - `Reclaimable`, `TotalSize`
  - JSON field names are PascalCase (`"ActiveCount"`, `"Items"`, etc.) with `omitempty`.
  - Marked generated: “DO NOT EDIT.”
- **Dependencies**
  - Depends on `CacheRecord` from same package.
- **Integration role**
  - API response schema for build cache usage endpoints (system/build disk accounting views).
  - Bridges OpenAPI/swagger generation and runtime payload compatibility.
- **Risks**
  - Manual edits will be overwritten by regeneration.
  - PascalCase JSON keys may differ from typical lowerCamel naming expectations in external consumers.
- **Study notes**
  - Locate the source swagger spec to treat it as canonical.
  - Confirm endpoint(s) returning this model and whether all fields are always populated or backend-dependent.

