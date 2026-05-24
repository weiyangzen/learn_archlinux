# Research: sources/virtualization-containers/moby/daemon/server/router/network/network_routes.go

Source group: `group-032654-417d7c2f44a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/server/router/network/backend.go`

**Purpose**
Defines the network router’s backend contracts, splitting responsibilities between local daemon networking (`Backend`) and swarm/cluster networking (`ClusterBackend`).

**Important Symbols / Configuration**
- `type Backend interface`
- `type ClusterBackend interface`
- Key capability split:
- `Backend`: local CRUD + connect/disconnect + prune.
- `ClusterBackend`: swarm-aware listing/lookup/create/remove with optional status flags.

**Dependencies**
- API models: `github.com/moby/moby/api/types/network`
- Filter types: `daemon/internal/filters`, `daemon/network` (`dnetwork.Filter`)
- List behavior config: `daemon/server/backend.NetworkListConfig`

**Integration Role**
- Serves as inversion-of-control seam for `networkRouter`.
- Enables route handlers to merge local and cluster views without coupling to concrete daemon/swarm implementations.

**Risks**
- Method overlap (`GetNetworks`, `GetNetworkSummaries`) across both interfaces can drift semantically.
- Mixed return types (`Inspect`, `Summary`, `Network`) increase conversion/consistency burden.
- No explicit ambiguity-resolution API; handlers currently reimplement lookup logic.

**Study Notes**
- Compare implementations behind both interfaces to verify consistent filter semantics.
- Track how `withStatus` and `NetworkListConfig` map to actual backend queries.

---

### FILE: `sources/virtualization-containers/moby/daemon/server/router/network/network.go`

**Purpose**
Constructs and registers HTTP routes for network operations.

**Important Symbols / Configuration**
- `type networkRouter struct { backend, cluster, routes }`
- `NewRouter(b Backend, c ClusterBackend) router.Router`
- `initRoutes()` route table:
- `GET /networks`, `/networks/`, `/networks/{id:.+}`
- `POST /networks/create`, `/{id}/connect`, `/{id}/disconnect`, `/networks/prune`
- `DELETE /networks/{id}`
- API gate: prune route requires minimum API `1.25`.

**Dependencies**
- `daemon/server/router` for route declarations and version guards.

**Integration Role**
- Entry point wiring: injects local+cluster backends and exposes route list to daemon HTTP server.
- Delegates behavior to handlers in `network_routes.go`.

**Risks**
- Route regex differences (`{id:.+}` vs `{id:.*}`) could create edge-case matching inconsistencies.
- Version gating is route-level only here; handlers also perform per-field API compatibility logic.

**Study Notes**
- Validate route matching behavior for empty/encoded IDs.
- Cross-check route versions against handler-level feature stripping (e.g., newer fields).

---

### FILE: `sources/virtualization-containers/moby/daemon/server/router/network/network_routes.go`

**Purpose**
Implements network HTTP handlers, including cross-scope (local + swarm) list/lookup/create/connect/disconnect/delete/prune behavior and API-version compatibility.

**Important Symbols / Configuration**
- Handlers:
- `getNetworksList`, `getNetwork`, `postNetworkCreate`, `postNetworkConnect`, `postNetworkDisconnect`, `deleteNetwork`, `postNetworkPrune`
- Helper/errors:
- `invalidRequestError` (marks invalid parameter)
- `ambiguousResultsError`
- `findUniqueNetwork(term string)`
- Version-sensitive behavior:
- `<1.28`: network list returns `[]network.Inspect`; newer uses `[]network.Summary`.
- `>=1.52`: include network status (`withStatus`).
- `<1.48`: clear `create.EnableIPv4`.
- `<1.54`: clear `connect.EndpointConfig.MacAddress`.
- Filtering:
- Parses `filters` query JSON via `filters.FromJSON`.
- Uses `dnetwork.NewFilter` and `IDAlsoMatchesName = true` for mixed ID/name matching.

**Dependencies**
- HTTP/util: `net/http`, `daemon/server/httputils`, `daemon/internal/versions`
- Network/domain: API `types/network`, `daemon/libnetwork`, `libnetwork/scope`, `daemon/network`
- Backend contracts/config: `daemon/server/backend`, `daemon/server/networkbackend`
- Errors: `errdefs`, `github.com/pkg/errors`

**Integration Role**
- Core adapter between Docker API and backend/cluster network subsystems.
- Merges local and cluster datasets, de-duplicates by ID, and preserves compatibility across API versions.
- Uses `ManagerRedirectError` path to validate/create swarm-scoped networks through cluster manager.

**Risks**
- Multiple ignored errors (`n.cluster.Get...`, `n.backend.Get...` in some paths) may mask partial-failure states.
- Duplicate/complex ambiguity logic exists in both `getNetwork` and `findUniqueNetwork`; maintenance drift risk.
- Local-first precedence for same ID across scopes is policy-heavy and may surprise callers.
- Name/partial-ID resolution can be expensive and subtle; behavior differs between endpoints (`connect` intentionally defers ambiguity checks).
- Swarm status merge logic mutates selected local records; correctness depends on matching IDs.

**Study Notes**
- Follow TODO about moving single-network resolution into backend to reduce handler complexity.
- Audit all call sites for ignored errors and determine intended fail-open vs fail-closed behavior.
- Compare `getNetwork` and `findUniqueNetwork` semantics (ingress exclusion, scope handling, status merge) for consistency.

