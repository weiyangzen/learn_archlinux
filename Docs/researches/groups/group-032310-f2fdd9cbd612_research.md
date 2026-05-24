## `sources/virtualization-containers/moby/api/docs/v1.13.md`
- **Purpose**: Earliest snapshot here of Docker Remote API contract for containers, images, and daemon-level operations; establishes hijacked stream behavior for `attach`/`pull`.
- **Important symbols/configuration**:
  - Core container lifecycle endpoints (`/containers/create|start|stop|restart|kill|wait|attach|copy|export`).
  - Stream multiplex framing for non-TTY attach (`8-byte header + payload`, stream types `0/1/2`).
  - Image transfer primitives (`/images/create`, `/images/(name)/get`, `/images/load`) plus tarball format (`VERSION`, `json`, `layer.tar`, optional `repositories`).
  - Build via `POST /build` using tar context and `X-Registry-Config`.
- **Dependencies**:
  - HTTP/1.1 over Docker socket (`unix:///var/run/docker.sock`), optional TCP daemon bind.
  - JSON payloads and newline-streamed JSON progress for pull/push/build.
  - Base64 auth headers (`X-Registry-Auth`), websocket attach (RFC 6455), tar archives.
- **Integration role**: Baseline reference for legacy client behavior (`docker run` flow, start-then-attach, pull-on-404 handling).
- **Risks**:
  - Historical/legacy doc (`draft = true`) and stale fields (e.g., `Ghost`, `PortMapping`) can mislead modern integrations.
  - Several examples contain minor JSON/typing issues; not safe as copy-paste truth.
  - CORS guidance (`--api-enable-cors`) and hijack semantics are version-sensitive.
- **Study notes**:
  - Treat as compatibility archaeology, not modern API design guidance.
  - Good anchor for understanding why Docker SDKs still carry stream-demux logic.

## `sources/virtualization-containers/moby/api/docs/v1.14.md`
- **Purpose**: Incremental API evolution from v1.13 with broader filtering and stronger host/runtime config expression.
- **Important symbols/configuration**:
  - Path normalization to `(id or name)` across container endpoints.
  - `GET /containers/json` adds `filters` (`exited`, `status`).
  - `POST /containers/create` documents `RestartPolicy`.
  - Host config examples include `CapAdd`/`CapDrop`.
- **Dependencies**:
  - Same transport/auth/tar mechanics as v1.13.
  - Unix-only caveat made explicit for `top`.
- **Integration role**: First clearer step toward richer scheduling/policy control in API payloads, while preserving old lifecycle flow.
- **Risks**:
  - Schema still transitional: some host config split between create/start patterns.
  - Example content has minor formatting errors; implementations should trust daemon behavior/tests over docs text.
- **Study notes**:
  - Key migration marker: endpoint identity expansion (`id` -> `id or name`) plus restart policy support.

## `sources/virtualization-containers/moby/api/docs/v1.15.md`
- **Purpose**: Major expansion of runtime configurability and remote execution primitives.
- **Important symbols/configuration**:
  - `POST /containers/create` now carries extensive `HostConfig` (binds, dns, devices, caps, network mode, restart policy).
  - New container TTY resize endpoint (`GET /containers/.../resize` in this version).
  - New image export endpoint variant `GET /images/get?names=...` (multi-repo tar export).
  - New exec lifecycle: `POST /containers/.../exec`, `POST /exec/(id)/start`, `POST /exec/(id)/resize`.
- **Dependencies**:
  - Same raw-stream attach semantics reused by exec start.
  - Heavy reliance on host kernel/container runtime capabilities (devices/cgroups/network mode).
- **Integration role**: Bridges “container as unit” and “process-in-container” workflows via exec APIs; enables richer orchestration control.
- **Risks**:
  - Version-specific behavior change candidates (e.g., resize method later changes).
  - Complex HostConfig surface raises portability issues across drivers/platforms.
- **Study notes**:
  - This version is a turning point where daemon API starts resembling modern orchestration control planes.

## `sources/virtualization-containers/moby/api/docs/v1.16.md`
- **Purpose**: Stabilization and refinement of v1.15 features plus observability growth.
- **Important symbols/configuration**:
  - Container resize switched to `POST /containers/.../resize` with explicit restart-needed note.
  - `POST /containers/.../start` now primarily body-less; `HostConfig` body accepted only for backward compatibility.
  - `POST /build` adds `pull` query flag.
  - `GET /events` adds server-side `filters`.
  - New `GET /exec/(id)/json` (Exec Inspect) for exec state introspection.
  - `GET /info` example expanded with host/daemon identity fields (`NCPU`, `MemTotal`, `Labels`, `DockerRootDir`, etc.).
- **Dependencies**:
  - Event filtering and exec inspect rely on daemon maintaining richer runtime metadata.
- **Integration role**: Important migration checkpoint for clients decoupling create-time config from start-time config and adding exec observability.
- **Risks**:
  - Backward compatibility duality around `start` body can produce ambiguous client behavior.
  - Method-change on resize (`GET` -> `POST`) is a concrete compatibility trap.
- **Study notes**:
  - Strong version-negotiation example: same logical operation, different HTTP shape across close API versions.

## `sources/virtualization-containers/moby/api/docs/v1.17.md`
- **Purpose**: Adds runtime telemetry/management endpoints and clarifies connection-upgrade semantics for hijacked streams.
- **Important symbols/configuration**:
  - New `GET /containers/.../stats` live resource stream.
  - New `POST /containers/.../rename`.
  - `attach`/`logs` explicitly document `101 UPGRADED` + `Upgrade: tcp` handshake behavior (fallback `200`).
  - Build docs moved under Images section (`POST /build`) with `dockerfile` parameter for alternate build instruction file path.
  - `HostConfig` includes `ReadonlyRootfs` and `SecurityOpt`; events include `exec_create`, `exec_start`, `oom`.
- **Dependencies**:
  - Streaming clients/proxies must handle HTTP upgrade correctly.
  - Stats/events consumers depend on continuous JSON stream parsing and backpressure handling.
- **Integration role**: Stronger fit for monitoring/orchestration stacks (stats/events/rename) and proxy-aware transport handling.
- **Risks**:
  - Proxy/network middleware incompatibility with upgrade/hijack remains a common failure mode.
  - Security/runtime options (`ReadonlyRootfs`, `SecurityOpt`) are host-policy dependent and can fail silently across environments.
- **Study notes**:
  - v1.17 is a key inflection for operational tooling: not just lifecycle control, but ongoing telemetry + event richness.
