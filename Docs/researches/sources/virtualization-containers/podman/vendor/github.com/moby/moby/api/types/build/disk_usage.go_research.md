# Research: sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/build/disk_usage.go

Source group: `group-035338-4b693beeabc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/build/build.go`

- **Purpose:** Defines minimal build API primitives: builder backend selection and successful build result payload.
- **Important symbols/configuration:**  
  - `type BuilderVersion string` selects backend version.  
  - `const BuilderV1 = "1"` (legacy daemon builder).  
  - `const BuilderBuildKit = "2"` (BuildKit-based builder).  
  - `type Result struct { ID string }` returns built image ID.
- **Dependencies:** No imports; only built-in types.
- **Integration role:** Shared API types likely used by client/server request/response handling to choose builder behavior and decode build output.
- **Risks / edge cases:**  
  - Version values are raw strings (`"1"`, `"2"`); callers can pass arbitrary strings unless validated upstream.  
  - `Result.ID` has no metadata (digest/tag/status), so consumers needing richer outcome data must look elsewhere.
- **Study notes:** Track where `BuilderVersion` is parsed/validated in request handling to confirm fallback behavior and error paths.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/build/cache.go`

- **Purpose:** Models build cache records and prune-report response for build cache management APIs.
- **Important symbols/configuration:**  
  - `CacheRecord` fields describe lineage (`ID`, `Parents`), classification (`Type`), provenance (`Description`), state (`InUse`, `Shared`), size/accounting (`Size`, `UsageCount`), and timestamps (`CreatedAt`, `LastUsedAt`).  
  - `CachePruneReport` exposes `CachesDeleted` and `SpaceReclaimed` for prune operations.
- **Dependencies:** Imports `time`; uses `time.Time` and `*time.Time`.
- **Integration role:** Data contract for listing/inspecting cache and reporting prune effects, likely mapped to Engine API endpoints.
- **Risks / edge cases:**  
  - JSON tag on `Parents` is `json:" Parents,omitempty"` (leading space). This can break expected key name (`Parents`) during marshal/unmarshal compatibility checks.  
  - `LastUsedAt` nullable pointer requires nil-safe consumers.  
  - Mixed signed/unsigned size fields across structs (`int64` vs `uint64`) may require careful conversion.
- **Study notes:** Verify whether the `Parents` tag is intentional legacy compatibility or an accidental typo preserved for wire compatibility.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/build/disk_usage.go`

- **Purpose:** Auto-generated swagger model for aggregate build-cache disk usage reporting.
- **Important symbols/configuration:**  
  - `DiskUsage` fields: `ActiveCount`, `Items []CacheRecord`, `Reclaimable`, `TotalCount`, `TotalSize`.  
  - JSON tags use capitalized keys (`"ActiveCount"`, `"Items"`, etc.), matching generated API schema.  
  - Header notes file is generated (`go-swagger`) and should not be manually edited.
- **Dependencies:** Depends on `CacheRecord` type from same package.
- **Integration role:** Response model for system/build cache usage endpoints; bridges cache-record detail and aggregate totals.
- **Risks / edge cases:**  
  - Regeneration risk: manual edits will be lost.  
  - Capitalized JSON field names can differ from idiomatic lowercase Go JSON APIs; clients must match exact schema keys.  
  - Potential consistency issues if `Items` totals do not reconcile with aggregate counters/sizes in upstream producer logic.
- **Study notes:** If behavior changes are needed, locate and modify swagger spec or generation pipeline rather than this file directly.

