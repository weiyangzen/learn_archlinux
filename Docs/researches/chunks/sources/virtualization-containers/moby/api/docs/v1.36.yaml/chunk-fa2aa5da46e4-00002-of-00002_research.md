## Chunk Notes: `sources/virtualization-containers/moby/api/docs/v1.36.yaml` (262144–347742)

### Purpose
This chunk defines a large mid/late portion of Docker Engine API v1.36, covering resource management and swarm orchestration endpoints: `Volume`, `Network`, `Plugin`, `Node`, `Swarm`, `Service`, `Task`, `Secret`, `Config`, `Distribution`, and experimental `Session`.

### Important Symbols / Configuration
- Path groups and operation IDs:
  - Volumes: `VolumeCreate`, `VolumeInspect`, `VolumeDelete`, `VolumePrune`
  - Networks: `NetworkList/Inspect/Create/Delete/Connect/Disconnect/Prune`
  - Plugins: full lifecycle (`PluginPull`, `PluginEnable/Disable/Upgrade/Create/Push/Set`, etc.)
  - Swarm stack: `Node*`, `Swarm*`, `Service*`, `Task*`, `Secret*`, `Config*`
  - Registry lookup: `DistributionInspect`
  - Experimental transport: `Session`
- Strong reuse of `$ref` models: `ErrorResponse`, `Volume`, `Network`, `Plugin`, `Node`, `Swarm`, `Service`, `Task`, `Secret`, `Config`, `ServiceSpec`, `SwarmSpec`, `IdResponse`.
- Common API patterns:
  - `filters` passed as JSON-encoded `map[string][]string` query string.
  - Update endpoints require `version` query parameter for conflict avoidance.
  - `X-Registry-Auth` header used for private registry/plugin pulls.
  - Log/session endpoints may return `101` and hijack/upgrade connection (`application/vnd.docker.raw-stream`).

### Dependencies
- Depends on engine subsystems: volume/network drivers, plugin runtime, swarm manager, task scheduler, secret/config stores, registry client.
- Cross-resource coupling:
  - Services consume networks, secrets, configs.
  - Tasks are service runtime artifacts.
  - Plugin privilege retrieval feeds plugin pull/upgrade flows.
  - Distribution inspect depends on registry auth and remote manifest availability.

### Integration Role
This is a core contract file for API clients/SDK generation and CLI behavior mapping. It defines expected request/response schemas, status codes, and transport behavior for cluster-level operations and runtime observability.

### Risks / Edge Cases
- Transport complexity: `logs` and `/session` use connection hijacking/upgrade, easy to mishandle in clients.
- Destructive operations (`prune`, `force` delete/disconnect/leave) can remove in-use resources or destabilize swarm.
- Swarm precondition errors (`503 not part of a swarm`) are frequent branch conditions for clients.
- Optimistic concurrency: stale `version` on updates can fail writes.
- Filter encoding is error-prone (JSON-in-query).
- Notable schema inconsistency in chunk: `/swarm/join` shows `RemoteAddrs` as `type: string` while example is array-like; client generators should validate against upstream model definitions.

### Study Notes
- Track repeated “update + version” pattern as a reusable client helper.
- Build a matrix of endpoints requiring swarm membership vs standalone daemon use.
- Pay special attention to log streaming framing and HTTP upgrade semantics.
- Compare this spec slice with adjacent API versions for compatibility drift (especially swarm and plugin fields).
