# Research: sources/virtualization-containers/moby/daemon/server/router/swarm/cluster_routes.go

Source group: `group-032657-2e3e8bd4b977`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/server/router/swarm/backend.go`
- **Purpose:** Defines the `Backend` interface used by the swarm HTTP router as its daemon-facing abstraction layer.
- **Important symbols/config:** `Backend` includes cluster lifecycle (`Init/Join/Leave/Inspect/Update/Unlock`), service/node/task CRUD, secret/config CRUD, and streaming logs via `ServiceLogs`.
- **Dependencies:** Uses Swarm API types (`api/types/swarm`), router/backend log types (`daemon/server/backend`), and option structs (`daemon/server/swarmbackend`).
- **Integration role:** Acts as the contract between HTTP route handlers and actual swarm manager implementation; enables router package to stay transport-focused.
- **Risks:** Large interface surface can create tight coupling and harder mocking/compat evolution; adding/changing method signatures impacts many handlers/tests.
- **Study notes:** Treat as the capability map for swarm endpoints; useful starting point to understand which operations are expected from daemon internals.

### `sources/virtualization-containers/moby/daemon/server/router/swarm/cluster.go`
- **Purpose:** Declares `swarmRouter`, wires all swarm-related HTTP routes, and exposes them through `router.Router`.
- **Important symbols/config:** `initRoutes()` registers paths for swarm cluster, services, nodes, tasks, secrets, configs; several routes have `WithMinimumAPIVersion` gates (`1.25`, `1.30`).
- **Dependencies:** Depends on generic router package (`daemon/server/router`) and the local `Backend` interface.
- **Integration role:** Central route table for swarm API in daemon server; binds URL + method to handler methods in `cluster_routes.go`.
- **Risks:** Route sprawl and version gates are easy to drift from handler behavior; comments still reference “build router/controller” (stale wording).
- **Study notes:** This file is the quickest inventory of supported swarm API endpoints and API-version exposure policy.

### `sources/virtualization-containers/moby/daemon/server/router/swarm/cluster_routes.go`
- **Purpose:** Implements request handlers for swarm cluster/service/node/task/secret/config endpoints.
- **Important symbols/config:**  
  - Request parsing and validation via `httputils.ReadJSON`, `ParseForm`, query parsing (`version`, booleans, `filters`).  
  - API-version compatibility handling (`versions.LessThan`, legacy network backfill, status support from `1.41`, templating support from `1.37`).  
  - `serviceWithLegacy` supports deprecated `ServiceSpec.Networks` fallback for old clients.
- **Dependencies:** `httputils`, `filters`, `versions`, `compat`, `errdefs`, `swarmbackend` options, registry auth header constants, containerd `log`.
- **Integration role:** Main HTTP-to-backend adaptation layer: converts HTTP shapes into backend option structs and returns JSON/HTTP codes.
- **Risks:**  
  - Extensive version-conditional branching increases regression risk.  
  - Query-param parsing errors are varied; consistency depends on each handler.  
  - Legacy compatibility (`backFillLegacyNetwork`, `serviceWithLegacy`) can hide schema transitions and complicate client behavior.
- **Study notes:** Focus on per-endpoint version gates and option mapping; this file encodes most outward API compatibility logic for swarm.

### `sources/virtualization-containers/moby/daemon/server/router/swarm/helpers.go`
- **Purpose:** Provides shared helper logic for swarm log streaming and service-spec compatibility rewriting.
- **Important symbols/config:**  
  - `swarmLogs`: validates `stdout/stderr`, parses `since`, builds `ContainerLogsOptions`, detects TTY by fetching services/tasks, chooses stream media type (`raw` vs `multiplexed` for API `>=1.42`).  
  - `adjustForAPIVersion`: strips/rewrites unsupported fields for older client API versions (`1.52`, `1.46`, `1.44`, `1.41`, `1.40`), including legacy networks migration behavior.
- **Dependencies:** log streaming (`httputils/logstream`), timestamp parser, API version helper, backend lookup methods, error defs.
- **Integration role:** Cross-cutting compatibility and streaming behavior used by multiple route handlers (service create/update, logs endpoints).
- **Risks:**  
  - `adjustForAPIVersion` mutates spec in place, which can surprise callers if reused.  
  - TTY detection requires backend lookups per selected service/task, potentially expensive for large selectors.  
  - Manual field stripping must track API evolution closely or incompatibilities leak.
- **Study notes:** This is the core backward-compatibility policy implementation; changes here affect many client versions at once.

### `sources/virtualization-containers/moby/daemon/server/router/swarm/helpers_test.go`
- **Purpose:** Unit-tests `adjustForAPIVersion` behavior across several client versions.
- **Important symbols/config:** `TestAdjustForAPIVersion` builds a populated `ServiceSpec` and asserts preservation/removal of fields like `Sysctls`, `Ulimits`, `MaxReplicas`, `Pids`, config runtime target, tmpfs options, swap/swappiness.
- **Dependencies:** Go `testing`, `reflect`, swarm/container/mount API types.
- **Integration role:** Regression guard for compatibility-stripping logic in `helpers.go`.
- **Risks:**  
  - Test acknowledges incomplete negative coverage (“every field” not covered).  
  - Single evolving fixture is mutated through sequential calls; can obscure which call caused a failure.  
  - Does not appear to cover newer branches such as 1.44 security fields or 1.52-specific stripping in depth.
- **Study notes:** Good sanity suite for major compatibility pivots, but extension points are clear if new API gates are added.

