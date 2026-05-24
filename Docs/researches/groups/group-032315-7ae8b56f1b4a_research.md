## FILE: `sources/virtualization-containers/moby/api/docs/v1.26.yaml`

### Purpose
Swagger 2.0/OpenAPI contract for Docker Engine API `v1.26` (`basePath: /v1.26`).  
It is the canonical source for:
- Generated API docs (ReDoc-oriented descriptions/tags).
- Client/server type generation (noted in header comments).
- Behavioral contract for Docker CLI-equivalent operations.

### Important symbols and configuration
- Top-level protocol/config:
  - `swagger: "2.0"`, `schemes: [http, https]`
  - `produces/consumes`: JSON + plain text defaults.
  - Version locking guidance in `info.description` (versioned URLs required/deprecated unversioned access).
- Documentation structure:
  - Curated `tags` ordering drives ReDoc nav (`Container`, `Image`, `Network`, `Volume`, `Exec`, `Secret`, `Swarm`, `Node`, `Service`, `Task`, `Plugin`, `System`).
- Shared schema layer (`definitions`):
  - Core runtime objects: `Config`, `HostConfig`, `Resources`, `Mount`, `MountPoint`, `Port`, `RestartPolicy`.
  - Cluster/swarm objects: `Node`, `SwarmSpec`, `TaskSpec`, `ServiceSpec`, `EndpointSpec`.
  - Error/utility objects: `ErrorResponse`, `IdResponse`, `ImageDeleteResponse`.
  - Plugin and secret models included.
- API surface (`paths`):
  - Full lifecycle endpoints for containers/images/networks/volumes/plugins/swarm/services/tasks/secrets/system.
  - Streaming/hijack semantics explicitly documented for attach/logs.
  - Registry auth headers repeatedly used: `X-Registry-Auth`, `X-Registry-Config`.
  - Optimistic concurrency pattern appears in several updates via `version` query parameter.

### Dependencies
- Depends on Swagger/OpenAPI 2.0 tooling and vendor extensions (`x-nullable`, `x-go-name`, `x-displayName`, `x-logo`).
- Tight semantic dependency on Docker daemon behavior (stream multiplexing, swarm state, cgroups/resource controls).
- External integration assumptions:
  - Registry auth encoding (base64 JSON).
  - Linux/Windows capability differences.
  - ReDoc markdown rendering.

### Integration role in repository
- Central interface contract between Moby daemon handlers and generated/consuming clients.
- Acts as compatibility boundary for API version `1.26`; changes here impact docs, SDK generation, and wire compatibility expectations.
- Organizes behavior consistently across object domains (CRUD + inspect/list/logs/prune/update patterns).

### Risks and quality observations
- High drift risk: very large spec with many examples and OS-conditional fields.
- Notable inconsistencies visible in this snippet:
  - `ProgressDetail.message` typed as `integer` (likely inconsistent with textual message usage).
  - `Secret.Spec` references `ServiceSpec` (likely suspicious; may be intended `SecretSpec`).
  - `ServiceUpdateResponse` schema uses `Warnings` but example shows `Warning`.
  - `Plugin` schema uses `Enabled`, example uses `Active`.
  - `/build` `buildargs` query param typed `integer` despite JSON-map description.
  - Several `TODO` descriptions and historical/deprecated fields indicate potential stale areas.
- Swagger 2.0 limitations for streaming/hijack behavior mean behavior is partly documented textually, not strongly typed.

### Study notes
- Best reading strategy:
  1. Start with shared `definitions` (`Config`/`HostConfig`/`Resources`) since reused widely.
  2. Map endpoint families by tag and operationId naming (`NounVerb` convention).
  3. Track update endpoints requiring `version` for conflict safety.
  4. Treat examples as informative, but validate against schema and daemon code when discrepancies appear.
- For migration/maintenance work, prioritize consistency checks between schema, examples, and actual handlers for the mismatch hotspots above.
