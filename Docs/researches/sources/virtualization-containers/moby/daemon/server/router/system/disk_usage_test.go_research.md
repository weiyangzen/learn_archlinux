# Research: sources/virtualization-containers/moby/daemon/server/router/system/disk_usage_test.go

Source group: `group-032658-498e68341ac8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [backend.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/server/router/system/backend.go)
- **Purpose:** Defines interface contracts the `system` router depends on; no runtime logic.
- **Important symbols:** `Backend` (info/version/disk/events/auth), `ClusterBackend` (swarm info), `BuildBackend` (build cache disk usage), `StatusProvider` (swarm status header).
- **Dependencies/config:** Ties API types (`system`, `swarm`, `events`, `registry`) to daemon-side backend abstractions (`backend`, `buildbackend`, `filters`).
- **Integration role:** Acts as inversion-of-control seam between HTTP routing layer and daemon subsystems.
- **Risks:** Interface growth can break implementers; event subscription API uses `chan any`, so type-safety is deferred to runtime.
- **Study notes:** Map each interface method to handlers in `system_routes.go` to understand request flow and compatibility shaping points.

### [disk_usage.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/server/router/system/disk_usage.go)
- **Purpose:** Defines response structs for `/system/df` compatibility across API versions.
- **Important symbols:** `legacyDiskUsage` (pre-1.52 shape), `diskUsageCompat` (embeds both legacy and `system.DiskUsage` for transition behavior).
- **Dependencies/config:** Uses API summary types (`image`, `container`, `volume`, `build.CacheRecord`) and `system.DiskUsage`.
- **Integration role:** Data model used by `getDiskUsage` to emit legacy-only, mixed, or new-format responses depending on version/query flags.
- **Risks:** Dual-schema responses increase client/parser ambiguity during migration windows.
- **Study notes:** Pay attention to `omitzero` tags and how empty slices are normalized in handler logic (`nonNilSlice`).

### [disk_usage_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/server/router/system/disk_usage_test.go)
- **Purpose:** Verifies legacy image `VirtualSize` backfill behavior used for old API clients.
- **Important symbols:** `TestDiskUsageVirtualSize` with subtests for `<1.44` wrapped behavior, `>=1.44` raw behavior, and empty image list handling.
- **Dependencies/config:** Uses `compat.Wrap` field injection/omission helpers plus JSON marshal/unmarshal assertions (`gotest.tools`).
- **Integration role:** Guards compatibility contract expected by legacy consumers of disk usage image summaries.
- **Risks:** Test exercises wrapper behavior in isolation, not full `getDiskUsage` handler path/version gating.
- **Study notes:** Good reference for how compatibility wrappers mutate JSON without changing core structs.

### [system.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/server/router/system/system.go)
- **Purpose:** Declares router state and route registration for system-level endpoints.
- **Important symbols:** `systemRouter` fields (`backend`, `cluster`, `builder`, `features`, `collectSystemInfo`), `NewRouter`, `Routes`.
- **Dependencies/config:** Registers OPTIONS, ping, events, info, version, disk usage, auth endpoints via `router.New*Route`.
- **Integration role:** Composition root for this API slice; injects backends and feature function used downstream by handlers.
- **Risks:** Shared dependencies are optional (`cluster`, `builder` may be nil), so handler nil-guarding must stay correct.
- **Study notes:** `collectSystemInfo` singleflight is keyed by API version to cache per-version compatibility shaping.

### [system_routes.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/server/router/system/system_routes.go)
- **Purpose:** Implements all HTTP handlers for system router endpoints, including heavy API-version compatibility logic.
- **Important symbols/config:**
  - `pingHandler` sets cache headers, optional `Builder-Version`, and `Swarm` status.
  - `getInfo` version-gates fields (`Runtimes.Status`, `Containerd`, `FirewallBackend`, `DiscoveredDevices`, `NRI`, legacy registry/commit extras).
  - `getDiskUsage` parses `type`, `verbose`, applies API 1.52 transitional behavior, merges backend + builder usage via `errgroup`.
  - `getEvents` handles `since/until`, filter parsing, streaming content negotiation (`jsonl`, `ndjson`, json-seq), legacy event field backfill.
  - `postAuth` decodes auth payload and returns registry identity token.
  - Helpers: `nonNilSlice`, `invalidRequestError`, `backFillLegacy`.
- **Dependencies:** `httputils`, `versions`, `compat`, `filters`, `timestamp`, `contenttype`, `errgroup`, backend/buildbackend, event/auth/registry API types.
- **Integration role:** Central translation layer from daemon internals to stable/legacy Docker API wire contracts.
- **Risks:**
  - `getInfo` ignores singleflight callback error (`info, _, _ := ...`), which can hide backend failures.
  - `getDiskUsage` can dereference `s.builder` if client requests build-cache type while builder is nil.
  - Compatibility branches are dense and version-fragile; TODO indicates legacy field removal timing sensitivity.
  - `backFillLegacy` default returns `&ev` (pointer-to-pointer), which is unusual and worth validating.
- **Study notes:** Read this file alongside API version history; most complexity is intentional client-compat behavior rather than core business logic.

