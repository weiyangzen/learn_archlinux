# Research: sources/virtualization-containers/skopeo/vendor/github.com/docker/distribution/registry/api/v2/headerparser.go

Source group: `group-037291-7c4abe451857`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/docker/distribution/registry/api/v2/descriptors.go`

- **Purpose:** Central schema for Docker Registry V2 API documentation/metadata: route definitions, request/response contracts, shared parameter/header descriptors, and example payload formats.
- **Important symbols/config:** `APIDescriptor`, `routeDescriptors`, `routeDescriptorsMap`, `RouteDescriptor`/`MethodDescriptor`/`RequestDescriptor`/`ResponseDescriptor`/`BodyDescriptor`/`ParameterDescriptor`; reusable descriptors like `nameParameterDescriptor`, `digestHeader`, `unauthorizedResponseDescriptor`, `paginationParameters`.
- **Dependencies:** `net/http` for status codes; `regexp` for optional compiled validators; `github.com/distribution/reference` and `github.com/opencontainers/go-digest` for route/path format regexes; `errcode` and local `ErrorCode*` constants for failure mapping.
- **Integration role:** Source of truth for both router path templates and generated docs/behavioral expectations. `urls.go` consumes `routeDescriptorsMap` (base path lookup); `routes.go` uses `routeDescriptors` to register named paths.
- **Risks:** Spec/implementation drift if handlers diverge from descriptors; mixed use of `Format` string vs `Regexp` can create uneven validation expectations; some textual inconsistencies/typos in examples can mislead tooling or readers.
- **Study notes:** Read by route name (`RouteName*`) and compare each method’s `Successes`/`Failures` to handler code to detect undocumented status or error-code paths.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/docker/distribution/registry/api/v2/doc.go`

- **Purpose:** Package-level contract statement: V2 route/error definitions are treated as stable and change-controlled.
- **Important symbols/config:** Only package doc comment; no executable symbols.
- **Dependencies:** None at runtime.
- **Integration role:** Communicates governance intent for contributors and downstream vendors.
- **Risks:** If code evolves without matching this stated stability policy, downstream compatibility expectations can break.
- **Study notes:** Use as policy context when evaluating whether edits are bug fixes vs API-contract changes.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/docker/distribution/registry/api/v2/errors.go`

- **Purpose:** Registers Registry V2-specific API error codes and metadata (message, description, HTTP status).
- **Important symbols/config:** `errGroup = "registry.api.v2"`; `ErrorCode*` vars from `errcode.Register`, including digest/name/tag/manifest/blob/upload/pagination errors.
- **Dependencies:** `net/http` for status constants; `github.com/docker/distribution/registry/api/errcode` registration framework.
- **Integration role:** Shared error taxonomy used by descriptors and server responses; enables consistent wire-format `code` values.
- **Risks:** Global registration in `init`-time var initialization can conflict if duplicated across vendored forks; mismatched status/code usage in handlers causes client-facing inconsistency.
- **Study notes:** Cross-check each registered code against descriptor failures and actual handler return paths to verify complete, non-dead error definitions.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/docker/distribution/registry/api/v2/headerparser.go`

- **Purpose:** Parses RFC7239 `Forwarded` header (first element only) into normalized key/value pairs for URL reconstruction.
- **Important symbols/config:** Regexes `reToken`, `reQuotedValue`, `reEscapedCharacter`; `parseForwardedHeader` state machine (`stateElement` … `statePairEnd`) returning `(map, unparsedRemainder, error)`.
- **Dependencies:** `fmt`, `regexp`, `strings`, `unicode`.
- **Integration role:** Used by request-based URL builder (`urls.go`) to honor proxy-forwarded scheme/host.
- **Risks:** Deliberately partial parse (first list element only); duplicate-parameter handling is inconsistent (explicit check in unquoted branch, overwrite behavior in quoted-close branch); trusts header content shape when no parse error.
- **Study notes:** Test with mixed quoted/unquoted and escaped values, duplicate keys, malformed delimiters, and multi-proxy lists to validate behavior boundaries.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/docker/distribution/registry/api/v2/routes.go`

- **Purpose:** Defines canonical V2 route names and builds a Gorilla router populated from descriptors.
- **Important symbols/config:** `RouteNameBase`, `RouteNameManifest`, `RouteNameTags`, `RouteNameBlob`, `RouteNameBlobUpload`, `RouteNameBlobUploadChunk`, `RouteNameCatalog`; `Router()` and `RouterWithPrefix(prefix)`; `StrictSlash(true)`.
- **Dependencies:** `github.com/gorilla/mux`; local `routeDescriptors`.
- **Integration role:** Shared naming/path registry for both server routing and URL generation.
- **Risks:** Only path+name are registered (no method constraints here), so method handling relies elsewhere; prefix handling correctness depends on caller-provided prefix normalization.
- **Study notes:** Verify every `RouteName*` has exactly one matching descriptor and that name/path align with `urls.go` builders.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/docker/distribution/registry/api/v2/urls.go`

- **Purpose:** Builds canonical/relative Registry V2 endpoint URLs from a base URL or inbound HTTP request context.
- **Important symbols/config:** `URLBuilder` (`root`, `router`, `relative`), constructors (`NewURLBuilder*`), per-resource builders (`BuildBaseURL`, `BuildCatalogURL`, `BuildTagsURL`, `BuildManifestURL`, `BuildBlobURL`, `BuildBlobUploadURL`, `BuildBlobUploadChunkURL`), `cloneRoute`, `clonedRoute.URL`, `appendValuesURL`.
- **Dependencies:** `net/url`, `net/http`, `strings`, `fmt`; `reference` interfaces (`Named`, `Tagged`, `Digested`, `Canonical`); `mux`; `parseForwardedHeader`; `routeDescriptorsMap`.
- **Integration role:** Client/server helper to produce route-consistent links (including upload continuation URLs and query params), with proxy-aware scheme/host extraction from request headers.
- **Risks:** Trusting `Forwarded`/`X-Forwarded-*` values without additional trust boundary checks can generate externally-influenced URLs; route cloning assumes named routes always exist; manifest ref selection prefers `Tagged` before `Digested` when a type satisfies both.
- **Study notes:** Validate behavior under reverse proxy chains, relative vs absolute mode, prefixed deployments, and references lacking tag/digest (expected error path).

