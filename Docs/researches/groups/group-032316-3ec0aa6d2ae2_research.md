## `sources/virtualization-containers/moby/api/docs/v1.3.md`
- **Purpose**: Early Docker Remote API spec (draft) for container/image lifecycle and daemon introspection; establishes REST + hijacked-stream model.
- **Important symbols/config**: `2375` daemon TCP default, endpoints under `/containers`, `/images`, `/build`, `/auth`, `/info`, `/version`, `/commit`, `/events`; CORS flag `--api-enable-cors`.
- **Dependencies**: HTTP/1.1 semantics, websocket attach via RFC6455, tar stream handling for export/build, Docker Hub search/pull/push behavior.
- **Integration role**: Baseline contract that clients map to `docker run` flow (create → optional pull on 404 → start → attach or print id).
- **Risks**: Draft + legacy wording (`rcli`), multiple doc typos/inconsistent status text, hijacked sockets require custom stream handling, unauthenticated port guidance is security-sensitive.
- **Study notes**: Treat this as pre-stabilization schema; key behavior is attach/pull streaming and split between container config (`create`) vs host config (`start`).

## `sources/virtualization-containers/moby/api/docs/v1.4.md`
- **Purpose**: Incremental revision of v1.3 with expanded container/runtime fields and better process/host interaction docs.
- **Important symbols/config**: `Privileged` and `WorkingDir` in create/inspect examples, `/containers/(id)/copy`, `ps_args` for `/top`, `nocache` for `/build`, `serveraddress` in `/auth`.
- **Dependencies**: Same HTTP/tar/websocket base; stronger coupling to runtime host config via `LxcConf` and copy tar stream endpoint.
- **Integration role**: Bridges old API shape to richer runtime controls; improves machine-parseable `/top` output (`Titles` + `Processes` matrix).
- **Risks**: Inconsistencies remain (some malformed status-code formatting, conflicting codes like `409` in inspect image/container examples), still marked draft.
- **Study notes**: Main client-impacting deltas from v1.3 are `/copy`, `/top` response schema, and added build/runtime flags.

## `sources/virtualization-containers/moby/api/docs/v1.5.md`
- **Purpose**: Consolidates v1.4 structure and clarifies registry-authenticated image operations.
- **Important symbols/config**: `X-Registry-Auth` mention for image pull/push, `/build` adds `rm` alongside `nocache`, events examples include `"from"`.
- **Dependencies**: Base64-encoded auth payloads for registry operations; continued tar/stream protocols.
- **Integration role**: Better fit for automated registries and CI flows where auth headers are required for pull/push.
- **Risks**: Still draft and typo-prone; auth header encoding/transport details are underspecified for robust client validation.
- **Study notes**: Treat v1.5 as a “credential-aware” step; stream-format behavior is still largely inherited from earlier versions.

## `sources/virtualization-containers/moby/api/docs/v1.6.md`
- **Purpose**: Major maturity step: daemon default clarified as Unix socket, richer networking/host-config semantics, explicit attach frame protocol.
- **Important symbols/config**: Default `unix:///var/run/docker.sock`; create supports `name` query + `ExposedPorts`; start host config includes `PortBindings`, `ContainerIDFile`, `Links`, `PublishAllPorts`, `Privileged`; kill supports `signal`; detailed attach 8-byte header framing.
- **Dependencies**: RFC6455 websocket, big-endian frame parsing for attach multiplexing, registry auth header, tar/xz/gzip/bzip2 build context support.
- **Integration role**: Core transition point for robust client SDKs (port mapping model, multiplexed stream decoder, named container creation).
- **Risks**: Backward-compat risk vs v1.3–v1.5 (`PortSpecs` vs `ExposedPorts`), binary protocol complexity in attach, mixed examples can mislead implementers.
- **Study notes**: For protocol implementation, prioritize attach frame parser + host config serialization correctness.

## `sources/virtualization-containers/moby/api/docs/v1.7.md`
- **Purpose**: Refines v1.6 behavior and codifies newer image/list/search representations.
- **Important symbols/config**: `/images/json` shown with `RepoTags`; search response note indicates key changes from v1.6; create/start examples combine `Volumes`, `ExposedPorts`, `PortBindings`; bind-mount note requires predeclared volumes.
- **Dependencies**: Same runtime and registry primitives; higher dependence on consistent JSON key mapping in image/search responses.
- **Integration role**: Compatibility waypoint where clients must handle both legacy and updated response shapes during version negotiation.
- **Risks**: Mixed legacy fields still present (`PortSpecs` in places), doc text has partial formatting defects; potential parser brittleness if clients hardcode one schema.
- **Study notes**: Focus on response-schema drift (especially images/search) and volume/bind semantics.

## `sources/virtualization-containers/moby/api/docs/v1.8.md`
- **Purpose**: Expands resource/runtime controls and formalizes structured progress/error payloads.
- **Important symbols/config**: `CpuShares` in create, explicit create/start JSON parameter docs, `HostConfig` appears in inspect output, progress now includes `progressDetail`, build errors include `errorDetail`, build accepts `X-Registry-Auth`, introduces image tarball format section.
- **Dependencies**: Registry auth for build-time pulls, tarball format semantics (layer dirs + `VERSION`/`json`/`layer.tar`, AUFS whiteouts, root `repositories` mapping).
- **Integration role**: Stronger foundation for tooling that tracks pull/build progress and performs image export/import interoperability.
- **Risks**: Some malformed snippets persist; tarball/AUFS assumptions are storage-driver specific and may age poorly.
- **Study notes**: High-value for research: structured progress schema and image tarball format contract.

## `sources/virtualization-containers/moby/api/docs/v1.9.md`
- **Purpose**: Further cleanup and expansion of v1.8 with updated build semantics and commit payload documentation.
- **Important symbols/config**: Build header changes to `X-Registry-Config` (from prior `X-Registry-Auth` mention in build context), build supports `rm`; commit now documents full config body (`DisableNetwork`, `ExposedPorts`, etc.); kill `signal` allows int or string (`"SIGINT"`).
- **Dependencies**: Encoded registry config object for build, same attach multiplex protocol, same image tarball/load-get model.
- **Integration role**: Another migration checkpoint for client libraries, especially build-auth header handling and commit request-body shaping.
- **Risks**: Document quality issues remain (`/images/(name*)` typo, formatting breaks in run section); easy to mis-implement due to contradictory legacy snippets.
- **Study notes**: When studying version evolution, v1.9 is key for build auth/header transition and stronger commit-config semantics.
