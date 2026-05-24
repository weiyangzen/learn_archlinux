# Research: sources/virtualization-containers/buildah/vendor/github.com/docker/distribution/registry/api/v2/headerparser.go

Source group: `group-027680-173f7a6493b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/github.com/docker/distribution/registry/api/v2/descriptors.go`
- **Purpose:** Defines the registry V2 API contract as data: route metadata, request/response schemas, parameter/header descriptors, and common failure descriptors.
- **Important symbols/configuration:** `APIDescriptor`, `routeDescriptors`, `routeDescriptorsMap`; core structs (`RouteDescriptor`, `MethodDescriptor`, `RequestDescriptor`, `ResponseDescriptor`, `BodyDescriptor`, `ParameterDescriptor`); reusable descriptors like `nameParameterDescriptor`, `digestHeader`, `unauthorizedResponseDescriptor`, `paginationParameters`.
- **Dependencies:** `net/http` for status codes, `regexp` pointer fields, `github.com/distribution/reference` and `github.com/opencontainers/go-digest` regexes, `errcode` + local v2 error codes.
- **Integration role:** Single source for route semantics used by router/url-builder and potentially doc generation; ensures route names/paths and expected API behavior are centrally declared.
- **Risks:** Large static spec is drift-prone vs real handler behavior; some text/format examples appear inconsistent (for example JSON snippets and minor typos), which can mislead generated docs/tests if consumed literally.
- **Study notes:** Treat this file as the protocol map first; then trace each `RouteName*` to `routes.go` and URL generation in `urls.go`.

## `sources/virtualization-containers/buildah/vendor/github.com/docker/distribution/registry/api/v2/doc.go`
- **Purpose:** Package-level documentation declaring v2 API definitions as stable/locked-down.
- **Important symbols/configuration:** Only package doc comment + `package v2`.
- **Dependencies:** None beyond Go doc tooling.
- **Integration role:** Communicates maintenance policy: changes should be controlled and proposal-driven.
- **Risks:** If vendored fork behavior diverges, this “locked down” statement may no longer match operational reality.
- **Study notes:** Use as intent/governance context, not executable logic.

## `sources/virtualization-containers/buildah/vendor/github.com/docker/distribution/registry/api/v2/errors.go`
- **Purpose:** Registers v2-specific API error codes and metadata (message, description, HTTP status).
- **Important symbols/configuration:** `errGroup = "registry.api.v2"` and exported vars like `ErrorCodeDigestInvalid`, `ErrorCodeManifestInvalid`, `ErrorCodeBlobUploadUnknown`, `ErrorCodePaginationNumberInvalid`.
- **Dependencies:** `net/http` for status constants, `github.com/docker/distribution/registry/api/errcode` registration system.
- **Integration role:** Canonical error taxonomy referenced by descriptors and runtime error responses; enables stable machine-readable client handling.
- **Risks:** Status mapping choices are compatibility-sensitive; changing code values/messages breaks clients depending on exact strings/codes.
- **Study notes:** Cross-check each error usage in `descriptors.go` failures for endpoint-specific semantics.

## `sources/virtualization-containers/buildah/vendor/github.com/docker/distribution/registry/api/v2/headerparser.go`
- **Purpose:** Implements tolerant parser for RFC7239 `Forwarded` header, extracting the first proxy element into key/value map.
- **Important symbols/configuration:** Regexes `reToken`, `reQuotedValue`, `reEscapedCharacter`; `parseForwardedHeader` state machine (`stateElement` … `statePairEnd`) with duplicate-key and malformed-input errors.
- **Dependencies:** `fmt`, `regexp`, `strings`, `unicode`.
- **Integration role:** Used by request-based URL builder to prefer forwarded `proto`/`host` when constructing external URLs behind proxies.
- **Risks:** Parser intentionally only consumes first list element; deployments expecting later elements may be surprised. Invalid header silently falls back in caller logic (error ignored in `urls.go`), potentially masking proxy misconfiguration.
- **Study notes:** Pay attention to returned “unparsed remainder” and duplicate-parameter rejection behavior.

## `sources/virtualization-containers/buildah/vendor/github.com/docker/distribution/registry/api/v2/routes.go`
- **Purpose:** Declares stable route name constants and builds Gorilla mux router from route descriptors.
- **Important symbols/configuration:** `RouteNameBase`, `RouteNameManifest`, etc.; `Router()` and `RouterWithPrefix(prefix)`; `StrictSlash(true)`.
- **Dependencies:** `github.com/gorilla/mux`.
- **Integration role:** Binds descriptor paths into named routes used by URL construction and potentially handler registration/matching.
- **Risks:** Name/path mismatch with descriptor expectations breaks URL generation at runtime. `StrictSlash(true)` can alter redirect/match behavior if consumers assume loose slash handling.
- **Study notes:** This file is thin glue; real route definitions live in `descriptors.go`.

## `sources/virtualization-containers/buildah/vendor/github.com/docker/distribution/registry/api/v2/urls.go`
- **Purpose:** Provides `URLBuilder` helpers for generating canonical or relative registry API URLs from root URL or incoming request context.
- **Important symbols/configuration:** `URLBuilder` (`root`, `router`, `relative`), constructors (`NewURLBuilder*`), builders (`BuildBaseURL`, `BuildCatalogURL`, `BuildTagsURL`, `BuildManifestURL`, `BuildBlobURL`, `BuildBlobUploadURL`, `BuildBlobUploadChunkURL`), `cloneRoute`, `clonedRoute.URL`, `appendValuesURL`.
- **Dependencies:** `net/url`, `net/http`, `strings`, `fmt`, `github.com/distribution/reference`, `github.com/gorilla/mux`, plus local `parseForwardedHeader` and `routeDescriptorsMap`.
- **Integration role:** Centralizes link generation for clients/server responses (especially upload `Location` flows), ensuring route names and path regexes are used consistently.
- **Risks:** Forwarded header trust can be security-sensitive if headers are not sanitized by trusted proxies. `BuildManifestURL` requires tagged or digested refs and errors otherwise. Query merge appends duplicate keys, which may be surprising for callers expecting overwrite semantics.
- **Study notes:** Follow request-derived root logic (`Forwarded` preferred, then `X-Forwarded-*`) to understand externally visible URL behavior behind load balancers/proxies.

