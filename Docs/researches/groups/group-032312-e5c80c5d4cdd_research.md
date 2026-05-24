### FILE: `sources/virtualization-containers/moby/api/docs/v1.21.md`

- **Purpose:** Canonical Docker Engine REST API reference for API version `v1.21`, covering containers, images, misc daemon endpoints, exec, volumes, and networks.
- **Important symbols/configuration:** Versioned URL prefix (`/v1.21/...`), daemon socket defaults (`unix:///var/run/docker.sock`), hijacked stream protocol (`101 UPGRADED`, raw multiplexed frames), and extensive `HostConfig` container runtime knobs (CPU/memory/cgroup/network/security/logging).
- **Key protocol details:** Several endpoints are streaming or connection-hijacking (`attach`, `logs`, `stats`, image pull/push/build output), not plain request/response JSON.
- **Security-sensitive knobs:** `Privileged`, `CapAdd/CapDrop`, bind mounts, `Devices`, `SecurityOpt`, registry auth headers (`X-Registry-Auth`, `X-Registry-Config`), CORS daemon flag.
- **Dependencies/external contracts:** Linux kernel cgroups/networking behavior, logging drivers (`json-file`/`journald` for logs endpoint), registry APIs/auth, tar archive semantics for build/archive/load/save endpoints.
- **Integration role:** Acts as a stable contract layer between Docker clients/SDKs/orchestrators and daemon behavior; also documents client workflows (`docker run` sequence) and backward-compatibility expectations.
- **Compatibility notes:** Includes deprecated `POST /containers/{id}/copy` (replaced by archive APIs), legacy fields (`ExecDriver`, `LxcConf`) and older event schema.
- **Risk areas:**  
  - Hijacked/multiplexed streams are easy to mis-handle in proxies and custom clients.  
  - `POST` body handling and `Content-Length` requirements can cause subtle client bugs.  
  - Auth material in headers and permissive daemon binding/CORS can expose host risk.  
  - API-version mismatch yields `400`; unversioned paths may silently use max supported version.
- **Study notes:** Focus on endpoint families by data plane type: CRUD JSON, streaming JSON, raw-stream hijack, and tar transfer. Map container lifecycle endpoints to `docker run` sequence for operational understanding.

### FILE: `sources/virtualization-containers/moby/api/docs/v1.22.md`

- **Purpose:** Successor API reference for `v1.22`, preserving `v1.21` surface while adding new runtime/network/event capabilities and richer metadata.
- **Important additions vs v1.21:** `POST /containers/{id}/update`, `detachKeys` support in start/attach/exec create, expanded `HostConfig` (`Tmpfs`, blkio per-device limits, `OomScoreAdj`, `ShmSize`), richer network config during container create/connect, and enhanced `events` typing (`Type`, `Action`, `Actor`).
- **Container model evolution:** List/inspect responses add more network and mount detail (`NetworkID`, mount `Name/Driver/Propagation`, `State.Dead`), improving observability for tooling.
- **Image/build/auth evolution:** `build` gains `shmsize`; pull/push docs clarify cancellation on HTTP close; `X-Registry-Auth` examples include token-based auth.
- **Daemon info evolution:** `/info` adds architecture/OSType, running/stopped/paused counts, plugin lists, and system status; `/version` includes `BuildTime` and current API version.
- **Network API evolution:** Better list filters (`type=custom|builtin`), richer inspect output, IPv6/IPAM options in create/connect, forced disconnect option.
- **Dependencies/external contracts:** Same core dependencies as v1.21, with stronger coupling to network plugin/IPAM drivers and event consumers expecting structured envelopes.
- **Integration role:** Transitional compatibility layer for clients upgrading from pre-1.22 while enabling finer runtime control and more machine-parseable telemetry/events.
- **Risk areas:**  
  - Mixed event schemas (`status/from` legacy + `Type/Action/Actor` newer) can break parsers assuming one shape.  
  - New resource controls (`update`, blkio limits, shm sizing) require daemon/kernel support; invalid combos return runtime/validation errors.  
  - `detachKeys` customization introduces UX inconsistency if clients and operators assume defaults.
- **Study notes:** For upgrade analysis, track schema deltas endpoint-by-endpoint (containers list/inspect, events, networks, exec inspect) and test client deserialization against both v1.21 and v1.22 payload shapes.
