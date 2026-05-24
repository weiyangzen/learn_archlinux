# Research: sources/virtualization-containers/moby/daemon/server/router/build/build_routes.go

Source group: `group-032647-a429373723c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/server/router/build/backend.go`

- **Purpose:** Defines the minimal backend contract the build router needs from the daemon-side builder implementation.
- **Important symbols/configuration:**  
  - `Backend` interface: `Build`, `PruneCache`, `Cancel`.  
  - `experimentalProvider` interface: `HasExperimental()` gate used by route logic.
- **Dependencies:**  
  - API type `build.CachePruneReport`.  
  - Internal daemon types `buildbackend.BuildConfig` and `buildbackend.CachePruneOptions`.
- **Integration role:**  
  - Decouples HTTP routing layer from concrete builder engine (classic vs BuildKit-capable backend implementation).
- **Risks:**  
  - `Build` returning `string` image ID is weakly typed (TODO in code notes this).  
  - Any backend implementation mismatch can break route expectations (cancel semantics, prune reporting).
- **Study notes:**  
  - This file is a seam: most behavior lives in backend implementations and route handlers.

## FILE: `sources/virtualization-containers/moby/daemon/server/router/build/build.go`

- **Purpose:** Constructs and exposes the build router and route table; computes daemon-advertised default builder version.
- **Important symbols/configuration:**  
  - `buildRouter` stores `backend`, `daemon`, and `routes`.  
  - `initRoutes()` registers:  
    - `POST /build`  
    - `POST /build/prune` (API min `1.31`)  
    - `POST /build/cancel`  
  - `BuilderVersion(features)` default logic: Linux defaults to BuildKit (`"2"`), Windows defaults to classic (`"1"`), overridden by `features["buildkit"]`.
- **Dependencies:**  
  - `router` package for route registration and API version gating.  
  - `api/types/build` for builder version enums.  
  - `runtime.GOOS` for platform-specific default.
- **Integration role:**  
  - Entry point wiring for all build endpoints under daemon server router stack.
- **Risks:**  
  - Behavior depends on `runtime.GOOS` at daemon runtime, not per-request platform intent.  
  - Feature-flag override can conflict with operator/user expectations if daemon config differs from client defaults.
- **Study notes:**  
  - `BuilderVersion` is advisory only; client may still choose builder explicitly.

## FILE: `sources/virtualization-containers/moby/daemon/server/router/build/build_routes.go`

- **Purpose:** Implements build HTTP handlers: parse build options, execute build, prune cache, cancel build, and stream progress/errors.
- **Important symbols/configuration:**  
  - `newImageBuildOptions(...)` parses many query/form params into `buildbackend.BuildOptions`.  
  - API-version gates:  
    - `>=1.32`: `platform`  
    - `>=1.40`: `outputs` JSON  
    - `>=1.48`: `reserved-space`, `max-used-space`, `min-free-space` (`keep-storage` fallback/deprecation handling)  
  - Validation wrappers via `invalidParam` marker type.  
  - `parseVersion`: accepts only `build.BuilderV1` or `build.BuilderBuildKit`.  
  - `postBuild`: enables HTTP full-duplex, streams JSON progress, handles quiet mode buffering, and sends formatted errors after stream flush.  
  - `getAuthConfigs`: decodes `X-Registry-Config` (base64url JSON), decode errors intentionally ignored for API compatibility.  
  - `syncWriter` + `buildProgressWriter`: serialized writes and formatter wiring (`stdout`, `stderr`, optional aux).
- **Dependencies:**  
  - Internal: `httputils`, `versions`, `filters`, `progress`, `streamformatter`, `ioutils`, `buildbackend`.  
  - API types: `build`, `container`, `registry`.  
  - Stdlib I/O, HTTP, JSON, concurrency, syscall handling.
- **Integration role:**  
  - Core translation layer from HTTP API inputs to backend build/prune/cancel calls, including protocol-level streaming behavior expected by Docker clients.
- **Risks:**  
  - Parameter surface is large; compatibility bugs can hide in version-gated parsing.  
  - Quiet mode + buffered output may mask timing/order issues in client UX.  
  - Ignored auth decode errors preserve compatibility but can obscure misconfigured registry auth.  
  - Full-duplex failure falls back with warning; behavior may vary by reverse proxy/server path.
- **Study notes:**  
  - This is the highest-value file for API behavior audits: option parsing, version compatibility, streaming semantics, and error-path correctness are concentrated here.

