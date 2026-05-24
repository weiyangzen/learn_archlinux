## `sources/virtualization-containers/moby/api/docs/v1.46.yaml` (chunk `00001-of-00002`)

### Purpose
Defines Docker Engine API v1.46 as a Swagger 2.0 contract used for:
- Published API docs (ReDoc/GitHub-flavored Markdown descriptions)
- Client/server type generation
- Versioned API behavior (`basePath: /v1.46`)

This chunk covers global metadata, tag taxonomy, a large portion of `definitions`, and the start of `paths` (container endpoints), ending mid-example under `/containers/{id}/stats`.

### Important symbols / configuration
- Top-level protocol contract:
  - `swagger: "2.0"`, `schemes: [http, https]`
  - `produces/consumes`: JSON + plain text defaults
  - API versioning and non-versioned path deprecation behavior documented in `info.description`
- Documentation structure controls:
  - Ordered `tags` (Container, Image, Network, Volume, Exec, Swarm objects, Plugin, System)
  - `operationId` naming convention (`NounVerb`)
- Strong schema graph under `definitions`:
  - Core container/image/network models: `ContainerConfig`, `HostConfig`, `Resources`, `Mount`, `NetworkSettings`, `ImageInspect`, `ImageSummary`, `SystemInfo`, `SystemVersion`
  - Swarm/service models: `SwarmSpec`, `TaskSpec`, `ServiceSpec`, `Node`, `ClusterInfo`, `ClusterVolume*`
  - Cross-cutting response/error objects: `ErrorResponse`, `IdResponse`, `ContainerCreateResponse`, `ServiceCreateResponse`, etc.
- Compatibility/generation hints:
  - Extensive `x-go-name`, `x-nullable`, `allOf`, and `additionalProperties`
  - Many explicit deprecations with target removals (often around v1.50 or older legacy fields)

### Dependencies
- Internal schema dependencies via `$ref` across most models.
- Downstream consumers:
  - ReDoc/OpenAPI tooling
  - Moby/Docker client-server codegen pipeline
- External standards referenced in field semantics:
  - RFC 3339 timestamps, RFC 4648 encoding, OCI image/runtime specs, Linux cgroups/kernel mount propagation docs.

### Integration role
This file is effectively the API source-of-truth between Docker Engine daemon and clients. In this chunk, it defines:
- Data contracts for container creation/inspection/runtime status
- Image/network/volume/swarm object representations
- Initial container endpoints (`/containers/json`, `/containers/create`, `/containers/{id}/json`, `/top`, `/logs`, `/changes`, `/export`, `/stats`) and their response/error behavior

### Risks / sharp edges
- Backward-compat complexity:
  - Large deprecated surface retained for compatibility; clients must tolerate old + new fields.
- Open schema model:
  - `additionalProperties` and documented “server may add properties” requires tolerant decoders.
- Platform variance:
  - Linux/Windows behavior diverges in many fields; some options are mutually exclusive or ignored by runtime/OS.
- Documentation/spec consistency risk:
  - Mixed timestamp formats (`dateTime` vs `date-time`) and occasional example anomalies can break strict generators.
  - Examples include at least one likely typo (`DeviceIDs"` key in sample payload).
- Partial chunk caveat:
  - `/containers/{id}/stats` example is truncated; complete endpoint details require chunk `00002-of-00002`.

### Study notes
- Read this file as a contract graph, not sequential prose:
  - Start from `paths` operation -> follow `$ref` chains into `definitions`.
- Track deprecations and version notes carefully when writing clients.
- Prefer permissive parsing in tooling/tests (unknown fields, nullable variations, platform-specific omissions).
- For behavior understanding, pair endpoint docs with model definitions (`ContainerConfig` + `HostConfig` + `NetworkingConfig` are the core create/inspect triad).
