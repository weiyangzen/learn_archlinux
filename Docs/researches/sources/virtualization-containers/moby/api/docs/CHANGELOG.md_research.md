# Research: sources/virtualization-containers/moby/api/docs/CHANGELOG.md

Source group: `group-032309-7b490de2d5d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/api/docs/CHANGELOG.md`

- **Purpose**: Canonical API evolution log from `v1.0` to `v1.54`, documenting additions, removals, deprecations, and unversioned behavior changes.
- **Important symbols/configuration**:
  - Endpoint/version markers like `GET /info`, `POST /containers/create`, `GET /_ping`.
  - Repeated deprecation patterns (`KernelMemory*`, legacy image inspect fields, legacy `system/df` fields).
  - Explicit “unversioned” notes that apply across API versions when daemon includes a patch.
- **Dependencies**:
  - Depends on daemon implementation behavior, OCI image spec alignment, BuildKit/containerd/runtime changes, swarm/networking subsystems.
- **Integration role**:
  - Migration map for clients/SDKs choosing feature gates by API version.
  - Primary source for compatibility handling and fallback logic in tooling.
- **Risks**:
  - Large surface area; easy for client authors to miss removals or deprecations.
  - Unversioned changes can break assumptions even when API version is pinned.
  - Experimental fields (`Manifests`, descriptors) may be unstable.
- **Study notes**:
  - Track themes: networking model shifts, image metadata cleanup, streaming/content-type normalization, resource-limit field churn.
  - Build a version-to-feature matrix before implementing client compatibility logic.

---

## FILE: `sources/virtualization-containers/moby/api/docs/README.md`

- **Purpose**: Orientation document for API docs layout and support expectations.
- **Important symbols/configuration**:
  - `../swagger.yaml` identified as latest spec (may include unreleased changes).
  - v1.24-only markdown note; later versions use OpenAPI v2 (Swagger).
  - “best-effort” support statement for old API versions.
- **Dependencies**:
  - Swagger/OpenAPI 2.0 constraints; generated docs pipeline from swagger files.
- **Integration role**:
  - Entry-point guidance for contributors and API consumers selecting authoritative files.
- **Risks**:
  - Spec/implementation drift acknowledged by maintainers.
  - Consumers relying only on swagger may miss edge-case behavior.
- **Study notes**:
  - Use this with `CHANGELOG.md` + per-version docs for full behavior understanding.

---

## FILE: `sources/virtualization-containers/moby/api/docs/v1.0.md`

- **Purpose**: Baseline Docker Remote API v1.0 reference.
- **Important symbols/configuration**:
  - Core endpoints for containers/images/build/auth/info/version/commit.
  - Early transport model: HTTP hijacking for attach/pull/push.
  - Default daemon port note (`2375`) and raw-stream usage.
- **Dependencies**:
  - HTTP/REST semantics plus daemon-side connection hijacking behavior.
  - RFC 6455 referenced for websocket attach.
- **Integration role**:
  - Historical contract for earliest clients and backward-compatibility analysis.
- **Risks**:
  - Contains legacy/obsolete endpoints and assumptions (`/images/viz`, `/images/.../insert`, `/auth` GET behavior).
  - Some examples/text look incomplete or dated.
- **Study notes**:
  - Useful for understanding origin of later deprecations and naming changes.

---

## FILE: `sources/virtualization-containers/moby/api/docs/v1.1.md`

- **Purpose**: Incremental update over v1.0 with JSON streaming emphasis.
- **Important symbols/configuration**:
  - Streamed JSON status/error format for image create/insert/push.
  - Similar endpoint surface to v1.0 with mostly format-level evolution.
- **Dependencies**:
  - Same core daemon API and hijacked stream transport.
- **Integration role**:
  - Transitional spec showing shift from raw/plain responses to structured JSON stream events.
- **Risks**:
  - High overlap with v1.0 may hide subtle behavior differences.
  - Legacy endpoints still present; modern clients should not emulate blindly.
- **Study notes**:
  - Compare directly with v1.0 for protocol-shape changes rather than endpoint inventory changes.

---

## FILE: `sources/virtualization-containers/moby/api/docs/v1.10.md`

- **Purpose**: More mature API snapshot with stronger stream semantics and expanded endpoint set.
- **Important symbols/configuration**:
  - Attach multiplexing frame format (`STREAM_TYPE` header + payload).
  - `X-Registry-Auth`, `X-Registry-Config` headers for registry/build auth.
  - `GET /events`, `GET/POST /images/{name}/get|load`, richer build params (`remote`, `nocache`, `rm`).
- **Dependencies**:
  - Tar archive formats, compression handling, registry auth encoding, websocket/hijack behaviors.
- **Integration role**:
  - Key reference for building compliant stream parsers and image import/export tooling.
- **Risks**:
  - Complex stream framing is error-prone for client implementations.
  - Some documented options/endpoints later deprecated or removed.
- **Study notes**:
  - Treat attach/logs stream decoding and build/upload contract as critical implementation areas.

---

## FILE: `sources/virtualization-containers/moby/api/docs/v1.11.md`

- **Purpose**: v1.10-era API plus readiness and logging improvements.
- **Important symbols/configuration**:
  - New `GET /_ping` health endpoint.
  - `GET /events` includes `until` filter.
  - `GET /containers/{id}/logs` documented as preferred for logs.
- **Dependencies**:
  - Same container/image/build/auth/event machinery as v1.10.
- **Integration role**:
  - Operational enhancement point: liveness checks and better event windowing.
- **Risks**:
  - Maintains many legacy constructs while adding operational features; easy to mix old/new conventions.
- **Study notes**:
  - Important milestone for platform health checks and polling/stream control.

---

## FILE: `sources/virtualization-containers/moby/api/docs/v1.12.md`

- **Purpose**: Adds filtering/control features and schema normalization steps.
- **Important symbols/configuration**:
  - New/expanded filters (`containers/json filters`, `images/json filters`, legacy singular `filter`).
  - Build adds `forcerm`; image search uses `is_automated`.
  - `POST /containers/{id}/pause|unpause`.
  - `GET /version` includes explicit `ApiVersion`.
  - CamelCase response-key normalization reflected in examples.
- **Dependencies**:
  - JSON-encoded filter maps, daemon filtering implementation, existing stream/auth patterns.
- **Integration role**:
  - Compatibility checkpoint where clients start handling richer filter grammar and more explicit version metadata.
- **Risks**:
  - Mixed support of `filter` vs `filters` can cause portability bugs.
  - Legacy field names and examples remain inconsistent in places.
- **Study notes**:
  - Good version to study API ergonomics transition toward modern filter and naming conventions.

