# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/build/disk_usage.go

Source group: `group-027750-25c965556e27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/build/build.go`

- **Purpose:** Defines minimal build API primitives: builder backend selection and successful build result payload.
- **Important symbols/configuration:**
  - `type BuilderVersion string`
  - `BuilderV1 = "1"` (legacy daemon builder)
  - `BuilderBuildKit = "2"` (BuildKit-backed builder)
  - `type Result struct { ID string }` (built image identifier)
- **Dependencies:** No imports; pure type/constant declarations.
- **Integration role:** Shared API type surface for build request/response handling, especially selecting build engine behavior and returning image ID on success.
- **Risks/quirks:** Builder version is raw string-typed; callers can pass arbitrary values unless validated elsewhere.
- **Study notes:** This file is a compatibility boundary: string constants likely map to Engine API query/options semantics.

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/build/cache.go`

- **Purpose:** Models build cache records and prune response payloads for build cache management endpoints.
- **Important symbols/configuration:**
  - `CacheRecord` fields cover identity, lineage (`Parents`), metadata (`Type`, `Description`), lifecycle (`CreatedAt`, `LastUsedAt`, `UsageCount`), sharing/in-use flags, and size.
  - `CachePruneReport` includes `CachesDeleted []string` and `SpaceReclaimed uint64` for `POST /build/prune`.
- **Dependencies:** Imports `time`; uses `time.Time` and `*time.Time`.
- **Integration role:** Core DTOs for reporting cache inventory/usage and prune outcomes across daemon/API clients.
- **Risks/quirks:** JSON tag on `Parents` is `json:" Parents,omitempty"` (leading space). This can break expected JSON key matching (`"Parents"` vs `" Parents"`), causing serialization/deserialization interoperability issues.
- **Study notes:** `LastUsedAt` pointer implies nullable timestamp semantics; consumers must handle missing last-use data safely.

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/build/disk_usage.go`

- **Purpose:** Generated schema type representing aggregate build cache disk usage statistics.
- **Important symbols/configuration:**
  - `DiskUsage` fields: `ActiveCount`, `Items []CacheRecord`, `Reclaimable`, `TotalCount`, `TotalSize`.
  - Swagger-oriented comments/examples and JSON tags (`omitempty`).
- **Dependencies:** Depends on `CacheRecord` from same package.
- **Integration role:** API response model for build cache/system usage reporting, combining per-record details with aggregate counters/sizes.
- **Risks/quirks:** Marked generated (`go-swagger`, “DO NOT EDIT”); manual edits are unstable and likely overwritten.
- **Study notes:** Field names use capitalized JSON keys (e.g., `ActiveCount`), so downstream consumers should not assume snake_case/lowercase conventions.

