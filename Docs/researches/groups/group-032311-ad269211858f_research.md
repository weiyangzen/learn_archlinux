## `sources/virtualization-containers/moby/api/docs/v1.18.md`
- **Purpose**: Reference spec for Docker Engine API v1.18 covering container, image, exec, and daemon-level endpoints, including request/response shapes and status codes.
- **Important symbols/config**: Versioned prefix (`/v1.18/...`), stream-hijack behavior (`101 UPGRADED`, `Upgrade: tcp`), container lifecycle endpoints (`create/start/stop/restart/kill`), `HostConfig` runtime controls (cgroups, networking, capabilities, logging), build/pull/push auth headers (`X-Registry-Auth`, `X-Registry-Config`), and event streaming (`/events`).
- **Dependencies/protocols**: Docker daemon socket (`unix:///var/run/docker.sock` by default), HTTP/REST plus hijacked raw stream transport, websocket attach (RFC 6455), tar streams for build/export/image transfer, Linux kernel features (cgroups, namespaces, capabilities, ip_local_port_range).
- **Integration role**: Baseline “modernized” legacy API used by clients/orchestrators needing stable version pinning and backward-compatible behavior for attach/logs/build workflows.
- **Risks**: Strong footguns in `Privileged`, PID/host namespace modes, bind mounts, signal handling, and force removals; stream framing complexity for non-TTY attach; ambiguous defaults (many booleans false unless set); endpoint behavior tied to logging driver (`json-file`/`journald`).
- **Study notes**: Good anchor version before CPU/CFS/extended resource controls expand in later docs; includes detailed attach multiplex frame format that downstream SDKs must parse correctly.

## `sources/virtualization-containers/moby/api/docs/v1.19.md`
- **Purpose**: Incremental API revision over v1.18 with expanded resource controls and richer metadata while preserving endpoint structure.
- **Important symbols/config**: New/expanded `HostConfig` knobs (`CpuPeriod`, `CpuQuota`, `CpusetMems`, `BlkioWeight`, `OomKillDisable`), `logs?since=...`, stats `stream` toggle and `precpu_stats`, image list `Labels`, search response includes `is_trusted`, exec create adds `User`.
- **Dependencies/protocols**: Same core stack (HTTP + hijack + websocket + tar), but more dependence on kernel scheduler/cgroup capabilities for CPU and OOM controls.
- **Integration role**: Transitional version for clients needing finer runtime governance and better observability without breaking older API patterns.
- **Risks**: Feature availability varies by host kernel/daemon config; `is_trusted` is noted as future-deprecated in favor of `is_automated`; compatibility handling needed if clients assume v1.18 payloads.
- **Study notes**: Primary delta from v1.18 is operational control surface growth and telemetry semantics (`precpu_stats`), not endpoint topology changes.

## `sources/virtualization-containers/moby/api/docs/v1.2.md`
- **Purpose**: Early “Remote API” documentation (draft-era) for foundational container/image operations before later Engine API normalization.
- **Important symbols/config**: Default daemon TCP port `2375`, older schemas (`GET /images/(format)` with `json|viz`, `insert` endpoint, simpler container config), legacy CORS flag (`--api-enable-cors`), older commit parameter naming (`m`).
- **Dependencies/protocols**: REST with hijack for streaming, Docker Hub/registry access, tar stream build path; doc implies older daemon/runtime internals and schema conventions.
- **Integration role**: Historical compatibility reference; useful for understanding schema drift and migration from early Remote API to later versioned Engine APIs.
- **Risks**: Draft quality and outdated fields/semantics can mislead modern client implementations; some endpoints are removed/deprecated later (`images/insert`, `images/viz`), and examples contain inconsistencies/typos.
- **Study notes**: Best treated as migration archaeology. Do not assume request/response formats here match v1.18+ behavior or status code conventions.

## `sources/virtualization-containers/moby/api/docs/v1.20.md`
- **Purpose**: Further API evolution with filesystem archive APIs and broader runtime/build/image metadata controls.
- **Important symbols/config**: Container list filter adds `created` status; `HostConfig` adds `MemorySwappiness`, `GroupAdd`, logging driver includes `gelf`; inspect/exec payloads include `Mounts`; `commit` adds `pause` and `changes`; `/version` includes `Experimental`; event set expands (`import/pull/push/tag/untag` for images).
- **Dependencies/protocols**: New reliance on archive transfer semantics (`HEAD/GET/PUT /containers/.../archive`), base64 path-stat header (`X-Docker-Container-Path-Stat`), tar extraction rules, and permission/read-only filesystem checks.
- **Integration role**: Key bridge toward modern file-copy semantics (deprecates `/copy` in favor of archive endpoints) and richer build auth/config exchange.
- **Risks**: Archive path handling and extraction flags (`noOverwriteDirNonDir`) are easy to misuse; symlink/path expectations and protected FS areas (`/proc`, `/sys`, `/dev`) can cause client errors; mixed old/new endpoints require careful version negotiation.
- **Study notes**: Major functional shift is filesystem APIs and stronger build/registry auth model details; this version is a practical cutoff for clients moving off deprecated `/copy`.
