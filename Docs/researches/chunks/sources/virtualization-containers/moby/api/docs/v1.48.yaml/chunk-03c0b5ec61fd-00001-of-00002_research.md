## `sources/virtualization-containers/moby/api/docs/v1.48.yaml` (chunk 1/2)

### Purpose
This file is the Swagger 2.0 contract for Docker Engine API `v1.48` (`basePath: /v1.48`), used for both documentation (ReDoc) and generated client/server types.  
This chunk is mostly the `definitions` catalog (schema layer), not endpoint `paths`.

### Important symbols / configuration
- Global API contract:
  - `swagger: "2.0"`, `schemes: http|https`, `consumes/produces: application/json,text/plain`.
  - Versioning guidance: version-prefixed URLs preferred; unprefixed usage deprecated.
  - Open-schema behavior explicitly documented (clients must tolerate unknown fields).
- Documentation/navigation structure:
  - `tags` define major API domains: Container, Image, Network, Volume, Exec, Swarm, Node, Service, Task, Secret, Config, Plugin, System.
- Strong use of schema reuse:
  - Extensive `$ref` graph across reusable definitions (`HostConfig`, `ContainerConfig`, `NetworkSettings`, `TaskSpec`, `ServiceSpec`, `SystemInfo`, etc.).
- Vendor extensions shaping generated code/serialization:
  - `x-go-name`, `x-nullable`, `x-omitempty`.
- Notable model clusters in this chunk:
  - Container runtime: `Mount`, `Resources`, `HostConfig`, `ContainerState`, `ContainerInspectResponse`, `ContainerStatsResponse`.
  - Images/OCI: `ImageInspect`, `ImageSummary`, `OCIDescriptor`, `OCIPlatform`, `DistributionInspect`.
  - Networking: `EndpointSettings`, `PortMap`, `Network`, `IPAM`, `NetworkAttachmentConfig`.
  - Swarm orchestration: `SwarmSpec`, `TaskSpec`, `ServiceSpec`, `Node`, `ClusterVolume*`.
  - System/daemon telemetry: `SystemVersion`, `SystemInfo`, `RegistryServiceConfig`, `Runtime`, `ContainerdInfo`.

### Dependencies
- Internal dependency model is heavy on `$ref` to shared definitions; correctness depends on cross-definition consistency.
- External standards/specs referenced directly in descriptions:
  - RFC 3339 timestamps, RFC 4648 base64/base64url, OCI image/runtime specs, Linux cgroups/kernel docs.
- Behavioral coupling to Docker internals (swarmkit, containerd, runtimes, storage/network/log drivers), though expressed as API schema only.

### Integration role
- Acts as the canonical API compatibility surface between Docker daemon and clients.
- Drives docs UX (tags, descriptions, examples) and codegen shape for strongly typed consumers.
- Encodes backward/forward compatibility rules (nullable/omitted fields, deprecations, experimental fields).

### Risks
- High deprecation churn:
  - Multiple fields marked deprecated with planned removal around API `v1.49`/`v1.50`.
- Platform-conditional semantics:
  - Many Linux-only/Windows-only/cgroup-version-specific fields can be omitted or null.
- Experimental contracts:
  - Multi-platform image fields (`Descriptor`, `Manifests`) explicitly unstable.
- Mutual exclusivity constraints are text-only in many places (not always machine-enforced by schema), increasing client misuse risk.
- Open-schema policy means strict decoders can break if they reject unknown fields.

### Study notes
- Treat this as a schema graph first: start from top-level response objects and trace `$ref`.
- Track “deprecated”, “experimental”, and “omitted when empty” markers as compatibility hotspots.
- Pay attention to duplicated concepts with context-specific variants (`ContainerConfig` vs `ImageConfig`, `Resources` vs swarm `Limit/ResourceObject`).
- Chunk ends mid-definition (`ImageManifestSummary`), so endpoint/path operations and remaining schemas are in chunk 2.
