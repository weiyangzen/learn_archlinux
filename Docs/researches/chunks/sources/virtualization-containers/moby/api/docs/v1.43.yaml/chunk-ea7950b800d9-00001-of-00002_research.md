## `sources/virtualization-containers/moby/api/docs/v1.43.yaml` (chunk `00001/00002`)

- **Purpose**
  - Canonical Swagger 2.0 spec for Docker Engine API v1.43 (`basePath: /v1.43`).
  - Drives generated API docs and client/server types; prose explicitly states open-schema compatibility and version-prefix behavior.
  - Includes global protocol/media settings, tagged doc navigation structure, schema definitions, and the first large block of path operations.

- **Important symbols/configuration**
  - Root API metadata: `swagger: "2.0"`, `schemes: [http, https]`, `produces/consumes`, `info`, deprecation/versioning guidance.
  - Tag taxonomy used by ReDoc navigation (`Container`, `Image`, `Network`, `Volume`, `Swarm`, etc.).
  - Heavy schema core under `definitions`:
    - Container/runtime models: `ContainerConfig`, `HostConfig`, `Resources`, `ContainerState`, `ContainerSummary`, `ContainerCreateResponse`.
    - Storage/mount models: `MountType`, `Mount`, `MountPoint`, `Volume`, `VolumeCreateOptions`, `ClusterVolume*`.
    - Networking models: `NetworkSettings`, `EndpointSettings`, `PortMap`, `IPAM*`, `NetworkingConfig`.
    - Image/system models: `ImageInspect`, `ImageSummary`, `SystemVersion`, `SystemInfo`, `RegistryServiceConfig`, `Runtime`.
    - Swarm/orchestration models: `Node*`, `Task*`, `Service*`, `Swarm*`, `ObjectVersion`, `ClusterInfo`.
  - Container endpoints covered in this chunk include list/create/inspect/top/logs/changes/export/stats/resize/start/stop/restart/kill/update/rename (rename is truncated mid-parameter block).

- **Dependencies and external coupling**
  - Swagger/OpenAPI 2.0 tooling and ReDoc markdown rendering assumptions.
  - Docker daemon runtime behavior, platform-specific semantics (Linux vs Windows), cgroup v1/v2 differences, OCI runtime concepts.
  - References to OCI image-spec, RFC3339/RFC4648/RFC4632, kernel docs, and Swarm/BuildKit-related semantics.

- **Integration role**
  - Central contract layer between Docker CLI/SDKs and daemon HTTP API.
  - `x-go-name`, `x-nullable`, enum/default choices indicate direct influence on Go type generation and wire compatibility.
  - Definitions are reused across many endpoints, so schema changes propagate widely (containers, images, swarm, system).

- **Risks / sharp edges observed**
  - Large mixed lifecycle surface (active + deprecated fields), high drift risk versus daemon behavior.
  - Platform-conditional fields can mislead cross-platform clients if assumed universal.
  - Nullable/default/omitted semantics are subtle (`x-nullable`, omitted fields, sentinel values like `-1`).
  - Some examples appear fragile/stale (e.g., malformed example key `DeviceIDs"`), so examples are not always safe as strict fixtures.
  - Open-schema model requires tolerant client parsing; strict decoders may break on added properties.

- **Study notes for next pass**
  - Continue with chunk 2 focusing on remaining `paths` and cross-checking response/request reuse of shared definitions.
  - Build a map of: endpoint → primary schema(s) → platform/deprecation caveats.
  - Pay extra attention to container lifecycle ops and streaming endpoints (`logs`, `stats`) where wire format/behavior is easy to mis-handle.
