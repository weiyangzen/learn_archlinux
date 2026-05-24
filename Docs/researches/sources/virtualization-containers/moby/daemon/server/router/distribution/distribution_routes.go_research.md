# Research: sources/virtualization-containers/moby/daemon/server/router/distribution/distribution_routes.go

Source group: `group-032651-ca60e368b4eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/server/router/distribution/backend.go`
- **Purpose:** Defines the router-to-daemon abstraction for registry lookups.
- **Important symbols/config:**
  - `type Backend interface`
  - `GetRepositories(context.Context, reference.Named, *registry.AuthConfig) ([]distribution.Repository, error)`
- **Dependencies:**
  - `github.com/distribution/reference` for validated image naming types.
  - `github.com/docker/distribution` for registry repository client objects.
  - `github.com/moby/moby/api/types/registry` for auth config shape.
- **Integration role:** Lets HTTP route code stay transport-focused while backend implementation handles endpoint/auth/repository resolution.
- **Risks:**
  - Interface is narrow but returns live `distribution.Repository` clients, so behavior/error semantics are pushed to implementations and can vary.
- **Study notes:**
  - Find concrete `Backend` implementer to understand mirror ordering, auth fallback, and retry behavior.

### `sources/virtualization-containers/moby/daemon/server/router/distribution/distribution.go`
- **Purpose:** Declares and wires the distribution router and its single API route.
- **Important symbols/config:**
  - `distributionRouter { backend Backend; routes []router.Route }`
  - `NewRouter(backend Backend) router.Router`
  - Route: `GET /distribution/{name:.*}/json`
  - API gate: `router.WithMinimumAPIVersion("1.30")`
- **Dependencies:**
  - `github.com/moby/moby/v2/daemon/server/router` route framework.
- **Integration role:** Entry point exposing distribution-inspection endpoint to daemon API router registry.
- **Risks:**
  - Only one route; any behavior changes concentrate in handler and backend.
  - Regex `{name:.*}` is permissive; strict validation is deferred to handler parsing.
- **Study notes:**
  - Check router framework for how errors map to HTTP responses and version-negotiation behavior.

### `sources/virtualization-containers/moby/daemon/server/router/distribution/distribution_routes.go`
- **Purpose:** Implements request handling for distribution inspect: parse image reference, resolve repositories, fetch manifest, return descriptor/platform metadata.
- **Important symbols/config:**
  - `getDistributionInfo(...)` main handler.
  - `fetchManifest(ctx, distrepo, namedRef)` manifest/descriptor/platform extraction.
  - Auth header decode via `registry.AuthHeader`; invalid auth is intentionally ignored.
  - Schema1 rejection via `distributionpkg.DeprecatedSchema1ImageError`.
  - Explicit mapping of reference-format errors to `errdefs.InvalidParameter`.
- **Dependencies:**
  - Docker distribution APIs (`Repository`, `Tags`, `Manifests`, `Blobs`).
  - Reference parsing (`reference.ParseAnyReference`, typed refs).
  - OCI types (`ocispec.Descriptor`, `ocispec.Platform`).
  - Moby HTTP/error helpers (`httputils`, `errdefs`).
  - Manifest types: `manifestlist` (multi-platform), `schema2` (single-platform).
- **Integration role:**
  - Bridges daemon HTTP API to remote registry metadata lookup.
  - Produces `registry.DistributionInspect` with digest/mediaType/size/platforms for client-facing inspect output.
- **Risks:**
  - `GetRepositories` is called upfront and comment notes it may connect to all endpoints even if first usable one suffices (latency/resource cost).
  - If all repo attempts fail, only `lastErr` is returned; if repo list is empty, `lastErr` stays `nil` (potential silent success/no response path depending on caller behavior).
  - Platform extraction for schema2 depends on config blob fetch+unmarshal; failures are swallowed, yielding partial platform data.
  - Digest-only/canonical path sets only digest initially; size/mediaType rely on subsequent manifest fetch.
- **Study notes:**
  - Compare with pull endpoint iteration logic referenced in TODO (`distribution/pull.go`) for potential optimization parity.
  - Trace `httputils.WriteJSON` and router error handling to confirm response behavior for nil/partial error paths.
  - Verify how `distributionpkg.MediaTypeDockerSchema1*` constants align with current registry compatibility policies.

