# Research: sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/api/v2/headerparser.go

Source group: `group-033295-a55592b91506`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/api/v2/descriptors.go`

- **Purpose**: Canonical in-code specification of Docker Registry HTTP API V2 routes, request/response shapes, headers, path/query params, and error mappings; also exposes a machine-readable `APIDescriptor` for docs/tooling.
- **Important symbols/config**: `APIDescriptor`, `RouteDescriptor`, `MethodDescriptor`, `RequestDescriptor`, `ResponseDescriptor`, `BodyDescriptor`, `ParameterDescriptor`, `routeDescriptors`, `routeDescriptorsMap`, shared parameter/response descriptor vars (auth, pagination, digest, upload UUID, common failures).
- **Dependencies**: `net/http` status constants; regexes from `github.com/distribution/reference` and `github.com/opencontainers/go-digest`; error code types from `github.com/docker/distribution/registry/api/errcode`.
- **Integration role**: Central source used by router/url builder (`routes.go`, `urls.go`) and by any auto-generated docs/clients that consume route metadata; keeps route naming/paths/error contracts synchronized.
- **Risks**: Descriptor drift vs real handlers; a few doc/example inconsistencies (e.g., typo `"application/octect-stream"`, odd JSON examples like `"errors:"` key) can mislead generated docs/SDKs; `referenceParameterDescriptor` format shows tag regex while route allows tag or digest.
- **Study notes**: Treat as API contract ledger, not runtime validator; pay attention to reused common failure descriptors and how pagination/link semantics are encoded.

## `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/api/v2/doc.go`

- **Purpose**: Package-level contract statement: v2 API declarations/descriptors are intentionally stable and change-controlled.
- **Important symbols/config**: Package doc only; no executable symbols.
- **Dependencies**: None beyond package declaration.
- **Integration role**: Sets governance expectations for contributors and downstream vendors relying on stable API metadata.
- **Risks**: No enforcement in code; stability depends on review discipline.
- **Study notes**: Read as policy context for why descriptors/errors are verbose and conservative.

## `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/api/v2/errors.go`

- **Purpose**: Registers v2-specific structured error codes and their HTTP mappings in shared `errcode` registry.
- **Important symbols/config**: `errGroup = "registry.api.v2"`; exported `ErrorCode*` vars like `ErrorCodeDigestInvalid`, `ErrorCodeManifestInvalid`, `ErrorCodeBlobUploadUnknown`, `ErrorCodePaginationNumberInvalid`.
- **Dependencies**: `net/http` for status codes; `github.com/docker/distribution/registry/api/errcode` for registration and descriptor types.
- **Integration role**: Provides stable error vocabulary consumed by handlers and referenced in API descriptors (`descriptors.go`) for consistent wire-format failures.
- **Risks**: Some semantic/status choices may surprise clients (e.g., `BLOB_UPLOAD_INVALID` mapped to 404); changing values/messages/status can break client logic that keys on these codes.
- **Study notes**: Focus on code `Value` strings as external contract; comments explain when each code should be emitted.

## `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/api/v2/headerparser.go`

- **Purpose**: Parses RFC7239 `Forwarded` header (first list element only) into normalized key/value map for proxy-aware URL construction.
- **Important symbols/config**: `parseForwardedHeader`; parser state machine constants (`stateElement`…`statePairEnd`); regex helpers `reToken`, `reQuotedValue`, `reEscapedCharacter`.
- **Dependencies**: `fmt`, `regexp`, `strings`, `unicode`.
- **Integration role**: Used by `NewURLBuilderFromRequest` in `urls.go` to derive external-facing scheme/host behind proxies.
- **Risks**: Deliberately partial parser (first element only); duplicate-key handling differs by value type path (unquoted duplicate explicitly errors, quoted path overwrites); malformed headers silently ignored by caller (caller falls back without surfacing parse errors).
- **Study notes**: Good place to inspect if absolute URLs are wrong behind layered proxies/load balancers.

## `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/api/v2/routes.go`

- **Purpose**: Defines stable route name constants and builds a `gorilla/mux` router from descriptor paths.
- **Important symbols/config**: `RouteNameBase`, `RouteNameManifest`, `RouteNameTags`, `RouteNameBlob`, `RouteNameBlobUpload`, `RouteNameBlobUploadChunk`, `RouteNameCatalog`; `Router()`, `RouterWithPrefix(prefix)`.
- **Dependencies**: `github.com/gorilla/mux`; `routeDescriptors` from `descriptors.go`.
- **Integration role**: Shared route registry for both server path matching and URL generation (by route name) in `urls.go`.
- **Risks**: If descriptor names/paths change, URL builder and handlers can desync; `StrictSlash(true)` can affect redirect/trailing-slash behavior.
- **Study notes**: Route names are the key join point across package files.

## `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/api/v2/urls.go`

- **Purpose**: Constructs registry API URLs from route names and references; supports absolute or relative output.
- **Important symbols/config**: `URLBuilder` (`root`, `router`, `relative`), constructors (`NewURLBuilder*`), builders (`BuildBaseURL`, `BuildCatalogURL`, `BuildTagsURL`, `BuildManifestURL`, `BuildBlobURL`, `BuildBlobUploadURL`, `BuildBlobUploadChunkURL`), `cloneRoute`, `clonedRoute.URL`, `appendValuesURL`.
- **Dependencies**: `net/url`, `net/http`, `strings`, `fmt`; `github.com/distribution/reference`; `github.com/gorilla/mux`; `parseForwardedHeader` and route constants/map from same package.
- **Integration role**: Client/server helper for canonical endpoint generation; request-based constructor adapts URLs for proxy headers (`Forwarded`, fallback `X-Forwarded-*`).
- **Risks**: Trusting forwarded headers without trust-boundary checks can produce spoofed external URLs; `BuildManifestURL` accepts tagged or digested refs only; base-path detection via `strings.Index` is heuristic; mutating passed URL in `appendValuesURL` may surprise callers if reused.
- **Study notes**: Understand `relative` mode and `clonedRoute` behavior; route cloning avoids gorilla route mutation during repeated URL generation.

