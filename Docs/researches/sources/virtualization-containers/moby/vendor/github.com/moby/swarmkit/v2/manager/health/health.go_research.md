# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/health/health.go

Source group: `group-033804-d35a877b034c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/health/health.go`

**Purpose**
- Implements a lightweight gRPC health-check server for SwarmKit managers.
- Forked/adapted from gRPC health logic to support Swarm manager authorization wrapping (per file header comment).

**Important symbols / configuration**
- `type Server`
  - `mu sync.Mutex`: guards concurrent access.
  - `statusMap map[string]api.HealthCheckResponse_ServingStatus`: per-service health state.
- `NewHealthServer() *Server`
  - Initializes `statusMap`.
- `Check(ctx, in)`
  - If `in.Service == ""`: returns overall server status as `SERVING` unconditionally.
  - If service exists in `statusMap`: returns stored status.
  - Otherwise: returns gRPC `codes.NotFound` (`"unknown service"`).
- `SetServingStatus(service, status)`
  - Inserts/updates service status in `statusMap` under lock.

**Dependencies**
- Internal: `github.com/moby/swarmkit/v2/api` for request/response/status enum types.
- External gRPC: `google.golang.org/grpc/codes`, `google.golang.org/grpc/status`.
- Stdlib: `context`, `sync`.

**Integration role**
- Provides manager-side health RPC behavior expected by SwarmKit API types.
- Supports both global health probe (`Service == ""`) and named service probe (`statusMap` lookup).
- Likely used by manager gRPC server setup where health endpoint must pass through manager auth wrappers.

**Risks / edge cases**
- Global health (`Service == ""`) always reports `SERVING`, independent of per-service states; may mask partial degradation.
- Unknown service returns `NotFound` rather than a health status enum (behavioral choice clients must handle).
- Uses mutex correctly for map safety, but no read/write separation (simple, potentially contention under heavy probe load).
- No lifecycle controls (e.g., shutdown-wide `NOT_SERVING`) beyond explicit per-service updates.

**Study notes**
- Compare behavior with upstream `grpc-go` health semantics to verify intended divergence.
- Track where `SetServingStatus` is called to understand which manager subsystems actually publish health.
- Confirm client expectations for `NotFound` vs explicit non-serving status when service names are absent/mistyped.

