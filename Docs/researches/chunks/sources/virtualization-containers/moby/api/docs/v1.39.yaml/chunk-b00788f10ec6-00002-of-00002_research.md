## `sources/virtualization-containers/moby/api/docs/v1.39.yaml` (chunk `b00788f10ec6-00002-of-00002`)

- **Purpose**
  - This chunk defines a large middle/late portion of Docker Engine API v1.39 OpenAPI paths: image lifecycle, system introspection, exec, volumes, networks, plugins, swarm, services/tasks, secrets/configs, distribution inspect, and experimental session bootstrapping.

- **Important symbols / configuration**
  - `operationId` is the key client-contract surface (`ImageCreate`, `ImagePush`, `SystemEvents`, `ServiceUpdate`, etc.), used by SDK/codegen.
  - Reused auth and typing patterns:
    - `X-Registry-Auth` header for image/plugin/service registry operations.
    - `filters` query as JSON-encoded `map[string][]string` across list/prune/event endpoints.
    - `version` query for optimistic concurrency in update endpoints (`nodes`, `services`, `secrets`, `configs`, `swarm`).
  - Streaming/hijack semantics:
    - `101` upgrade + raw stream for logs/session-like endpoints.
    - `application/vnd.docker.raw-stream` and `application/x-tar` for binary/stream workflows.
  - Mode/driver constraints embedded in docs:
    - Many endpoints return `503` when node is not in swarm mode.
    - Service/task logs only supported for `json-file` or `journald`.
    - `/session` is explicitly experimental.

- **Dependencies**
  - Heavy `$ref` dependency on shared `#/definitions/*` schemas (`ErrorResponse`, `ServiceSpec`, `SwarmSpec`, `Network`, `Plugin`, `Task`, etc.).
  - Cross-reference dependency on the API authentication section and stream format docs (attach/hijack behavior).
  - Runtime dependency on daemon feature state (swarm membership, experimental mode, logging driver, installed plugins/drivers).

- **Integration role**
  - Acts as a compatibility contract between Docker daemon and clients (CLI, SDKs, orchestrators, tooling).
  - Encodes full resource lifecycles:
    - Create/list/inspect/update/delete/prune patterns for multiple resource families.
    - Multi-step flows (`exec create -> start -> resize -> inspect`, swarm init/join/leave/update/unlock).
  - Provides protocol-level behavior critical for client implementation (HTTP status diversity, binary streams, connection-close cancellation behavior).

- **Risks / sharp edges**
  - Response code heterogeneity (`200/201/204/101`) can cause client bugs if success handling is too narrow.
  - Auth and secret-bearing APIs increase leakage risk if headers/body logging is not sanitized.
  - JSON-encoded `filters` in query params are error-prone (escaping/type mismatches).
  - Update endpoints requiring `version` can fail with write conflicts if clients do stale reads.
  - Stream/hijack endpoints need custom HTTP handling; generic REST clients often break here.
  - Behavior can differ by daemon mode/config (swarm vs non-swarm, plugin availability, experimental toggle).

- **Study notes**
  - Study by workflow group, not by endpoint order:
    - Image import/export/load/push/tag/prune/distribution.
    - Swarm control plane (`/swarm`, `/nodes`, `/services`, `/tasks`, `/secrets`, `/configs`).
    - Network/volume/plugin resource management.
  - Track “only mutable fields” rules: secrets/configs update is effectively label-only.
  - Pay attention to explicit cancellation semantics (“operation canceled if HTTP connection closes”) for long-running pull/push operations.
