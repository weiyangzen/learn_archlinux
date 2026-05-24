# Research: sources/virtualization-containers/podman/vendor/github.com/docker/distribution/registry/api/v2/headerparser.go

Source group: `group-035225-0ab48d77d64b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `descriptors.go` (API descriptor model + full V2 route catalog)

- **Purpose**: Defines the in-code specification of Docker Registry V2 API routes, request/response shapes, parameters, headers, and common failure descriptors.
- **Important symbols/config**:  
  `APIDescriptor`, `RouteDescriptor`, `MethodDescriptor`, `RequestDescriptor`, `ResponseDescriptor`, `BodyDescriptor`, `ParameterDescriptor`, shared descriptors like `unauthorizedResponseDescriptor`, `paginationParameters`, and the large `routeDescriptors` table.
- **Dependencies**:  
  `net/http` for status codes, `regexp`, `github.com/distribution/reference` for repo/tag regex, `github.com/opencontainers/go-digest` for digest regex, `errcode` plus local V2 error code vars.
- **Integration role**:  
  Canonical metadata source used by router/url builder and likely by docs/testing/clients to keep route semantics and error contracts aligned.
- **Risks**:  
  Descriptor drift vs actual handlers is possible (this is declarative, not enforcement). Several doc-like fields contain typos/inconsistencies (for example `errors:` key text, `application/octect-stream`, and `referenceParameterDescriptor` format showing tag regex while some routes accept digest too).
- **Study notes**:  
  Read `routeDescriptors` as the API contract matrix. Reused response descriptors centralize auth/denial/rate-limit behavior and make cross-endpoint semantics explicit.

## `doc.go` (package contract statement)

- **Purpose**: Package-level documentation declaring V2 API definitions/descriptors as stable and change-controlled.
- **Important symbols/config**:  
  No runtime symbols; only package comment.
- **Dependencies**:  
  None.
- **Integration role**:  
  Sets governance expectation for maintainers: changes should be proposal-driven due to API stability guarantees.
- **Risks**:  
  Strict stability posture can make cleanup of legacy wording/typos slower.
- **Study notes**:  
  Treat this as policy context for why descriptor files are verbose and conservative.

## `errors.go` (V2 error code registry)

- **Purpose**: Registers V2-specific error codes and metadata (value/message/description/HTTP status) under `registry.api.v2`.
- **Important symbols/config**:  
  `errGroup`, and exported vars like `ErrorCodeDigestInvalid`, `ErrorCodeNameUnknown`, `ErrorCodeManifestInvalid`, `ErrorCodeBlobUploadUnknown`, `ErrorCodePaginationNumberInvalid`.
- **Dependencies**:  
  `net/http`, `github.com/docker/distribution/registry/api/errcode`.
- **Integration role**:  
  Shared error taxonomy consumed by descriptors and server/client flows; enables structured JSON error responses and consistent status mapping.
- **Risks**:  
  Some semantic/status choices may surprise integrators (for example `ErrorCodeBlobUploadInvalid` mapped to 404); changing them could break clients that key on code/status combos.
- **Study notes**:  
  Separate “unknown” vs “invalid” vs “unsupported” paths; many API behaviors depend on returning the right code even when status overlaps.

## `headerparser.go` (Forwarded header parser)

- **Purpose**: Implements tolerant parser for RFC7239 `Forwarded` header; parses only the first proxy element and returns parsed key/value map plus unparsed remainder.
- **Important symbols/config**:  
  Regexes `reToken`, `reQuotedValue`, `reEscapedCharacter`; FSM states in `parseForwardedHeader`.
- **Dependencies**:  
  `fmt`, `regexp`, `strings`, `unicode`.
- **Integration role**:  
  Used by URL construction (`NewURLBuilderFromRequest`) to derive external scheme/host behind proxies.
- **Risks**:  
  If `Forwarded` exists but is malformed, caller currently ignores parse error and does not consult `X-Forwarded-*` fallback path. Duplicate-parameter handling is strict for unquoted values but quoted assignment path can overwrite without duplicate check.
- **Study notes**:  
  Parser intentionally stops at first comma-separated element (first proxy hop) and lowercases parameter keys.

## `routes.go` (named route registration)

- **Purpose**: Declares stable route-name constants and builds a Gorilla Mux router from `routeDescriptors`.
- **Important symbols/config**:  
  Route names (`RouteNameBase`, `RouteNameManifest`, etc.), `Router()`, `RouterWithPrefix(prefix)`, `StrictSlash(true)`.
- **Dependencies**:  
  `github.com/gorilla/mux`.
- **Integration role**:  
  Single place binding descriptor paths to mux named routes; URL builder depends on these names.
- **Risks**:  
  Routes are registered by path/name only (no per-method registration here), so method enforcement is elsewhere.
- **Study notes**:  
  Prefix support enables mounting API under subpaths while preserving named-route URL generation.

## `urls.go` (URLBuilder for V2 endpoints)

- **Purpose**: Provides programmatic URL generation for all core V2 endpoints, from root URL or incoming request context.
- **Important symbols/config**:  
  `URLBuilder` (`root`, `router`, `relative`), constructors (`NewURLBuilder*`), builders (`BuildBaseURL`, `BuildManifestURL`, `BuildBlobUploadChunkURL`, etc.), `cloneRoute`, `clonedRoute.URL`, `appendValuesURL`.
- **Dependencies**:  
  `net/url`, `net/http`, `fmt`, `strings`, `reference`, `mux`, plus local `parseForwardedHeader` and route tables.
- **Integration role**:  
  Shared utility for clients/servers to produce canonical endpoint URLs consistent with route regex and names.
- **Risks**:  
  `BuildManifestURL` requires tagged or digested reference type and errors otherwise; malformed `Forwarded` can suppress `X-Forwarded-*` fallback due branch structure; base-path inference depends on finding `/v2/` substring in request path.
- **Study notes**:  
  `relative` mode returns path-only URLs; non-relative mode resolves against `root` and forces scheme from root after `ResolveReference`.

