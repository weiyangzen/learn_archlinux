# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/distribution_error.go

Source group: `group-027943-e12d995f4c1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/body_reader.go`
- **Purpose:** Wraps blob response bodies with limited auto-resume logic for transient read failures (`io.ErrUnexpectedEOF`, `ECONNRESET`) during pulls.
- **Key symbols/config:** `bodyReader` state machine (`offset`, `lastRetryOffset`, `lastRetryTime`, `lastSuccessTime`), retry thresholds `bodyReaderMinimumProgress` (1 MiB) and `bodyReaderMSSinceLastRetry` (60s), `parseContentRange` validator for safe recombination.
- **Dependencies:** `dockerClient.makeRequest`, HTTP range semantics (`206` + `Content-Range`), `logrus`, jitter via `rand/v2`.
- **Integration role:** Used by blob download path to make long layer downloads more resilient without changing callers’ `io.ReadCloser` contract.
- **Risks:** Heuristic may under/over-retry on unstable links; strict `Content-Range` checks can fail against non-compliant registries; only reconnects on two specific error classes.
- **Study notes:** `errorIfNotReconnecting` is the tuning center; reconnection is intentionally conservative and preserves partial bytes already returned to caller.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/cache.go`
- **Purpose:** Defines Docker-specific mapping to blob info cache scopes/locations.
- **Key symbols/config:** `bicTransportScope` (registry domain scope), `newBICLocationReference` (repository scope), `parseBICLocationReference`.
- **Dependencies:** `types.BIC*` cache types, `reference` parsing helpers.
- **Integration role:** Enables cross-operation blob reuse/mount decisions in push/pull flows with correct registry/repo granularity.
- **Risks:** Incorrect scoping would cause false reuse misses or unsafe reuse; this file keeps scope rules simple and explicit.
- **Study notes:** Transport scope is broader (registry), location scope is narrower (repo), matching distribution blob reuse realities.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/distribution_error.go`
- **Purpose:** Parses registry error responses (mostly docker/distribution format) into structured Go errors.
- **Key symbols/config:** `UnexpectedHTTPStatusError`, `unexpectedHTTPResponseError`, `parseHTTPErrorResponse`, `handleErrorResponse`, `mergeErrors`.
- **Dependencies:** `errcode` package, `WWW-Authenticate` parsing output (`iterateAuthHeader`), JSON decoding.
- **Integration role:** Central low-level translator used by higher-level `registryHTTPResponseToError`, preserving status/error-code semantics.
- **Risks:** Registries returning non-spec bodies trigger parse fallbacks; merged OAuth/header+body errors can hide secondary detail unless logged elsewhere.
- **Study notes:** Includes backward-compatible `"details"` handling and explicit 401 bearer challenge interpretation (`invalid_token`, `insufficient_scope`).

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/docker_client.go`
- **Purpose:** Core registry client: TLS/proxy setup, auth challenge handling, token caching, request execution, retries/backoff, and shared registry operations.
- **Key symbols/config:** `dockerClient`, `bearerToken` (lock-protected token cache entries), auth scopes, `makeRequest*` pipeline, 429 retry config (`backoff*` constants), registry ping/detect (`detectProperties`), blob/manifest helpers.
- **Dependencies:** system context (`types.SystemContext`), registries config, auth/config packages, `tlsclientconfig`, `errcode/v2`, OCI manifest/digest libs, internal `iolimits`, `multierr`, `set`, `semaphore`.
- **Integration role:** Foundation for both source and destination implementations; all network I/O funnels through this object.
- **Risks:** Complex concurrency around token cache; one-time `detectProperties` caches first failure; retry-with-updated-scope ignores `extraScope` on that path (commented limitation); fallback to HTTP only when insecure.
- **Study notes:** Security-sensitive behavior is explicit (no auth for external blob URLs in `getExternalBlob`), and token lifetime is normalized with minimum expiry floor.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/docker_image.go`
- **Purpose:** High-level Docker image wrapper and convenience calls for repository tags and digest queries.
- **Key symbols/config:** `Image` wrapper, `GetRepositoryTags`, `GetDigest`.
- **Dependencies:** `dockerClient`, registry config loader, manifest MIME accept lists, reference validation, digest parsing.
- **Integration role:** User-facing helper layer over lower-level source/client APIs.
- **Risks:** Tag listing must tolerate registry quirks (empty/null tags, digest-like tags in tag list); `GetDigest` relies on `HEAD` + `Docker-Content-Digest` availability.
- **Study notes:** Includes pragmatic compatibility handling for known non-compliant registries and paginated tag traversal via `Link`.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/docker_image_dest.go`
- **Purpose:** Implements registry push destination: blob upload/reuse/mount, manifest upload, and signature publication paths.
- **Key symbols/config:** `dockerImageDestination`, `PutBlobWithOptions`, `TryReusingBlobWithOptions`, `mountBlob`, `PutManifest`, `PutSignaturesWithFormat`, sigstore attachment writers, lookaside/API-extension signature handling.
- **Dependencies:** `dockerClient`, blob info cache internals, compression metadata types, signature abstractions, OCI descriptor/manifest types.
- **Integration role:** Main write path for docker transport, including optimization (reuse/mount) and trust metadata persistence.
- **Risks:** Mount fallback can leave server-side upload sessions if cancel fails; lookaside signature updates are non-atomic; multiple signature backends increase behavior branching.
- **Study notes:** Reuse logic is intentionally best-effort (continues on candidate failures), with scope expansion for cross-repo blob checks/mounts.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/docker_image_src.go`
- **Purpose:** Implements registry pull source: mirror selection, manifest/blob retrieval (including ranged reads), and signature retrieval from multiple backends.
- **Key symbols/config:** `dockerImageSource`, `newImageSource` mirror attempts, `ensureManifestIsLoaded` consistency cache, `GetBlobAt` (range/multipart handling), buffered network reader machinery, signature appenders.
- **Dependencies:** `dockerClient`, `sysregistriesv2` mirror config, multipart/mime parsing, signature package, `iolimits`, internal private chunk API.
- **Integration role:** Main read path for docker transport with failover and verification-oriented consistency behavior.
- **Risks:** Partial-content parsing must handle server quirks (CloudFront boundary workaround); custom buffered reader adds concurrency complexity; signature enumeration bounded by `maxLookasideSignatures`.
- **Study notes:** Caches manifest specifically to keep digest/signature pairing stable during mutable-tag races.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/docker_transport.go`
- **Purpose:** Declares docker transport and reference model, including parse/format/policy identity behavior.
- **Key symbols/config:** `Transport`, `dockerReference`, `UnknownDigestSuffix`, `ParseReference`, `PolicyConfigurationIdentity/Namespaces`, `tagOrDigest`.
- **Dependencies:** `transports` registry, docker `reference` parser, policyconfiguration helper.
- **Integration role:** Entry point glue: converts user strings to typed references and dispatches to source/destination/image operations.
- **Risks:** Unknown-digest mode is special-case and restricted; refs with both tag and digest are rejected (explicit capability gap).
- **Study notes:** Policy identity is intentionally canonicalized and panic-guards internal inconsistency assumptions.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/errors.go`
- **Purpose:** Package-level error normalization around HTTP/registry responses.
- **Key symbols/config:** `ErrTooManyRequests`, `ErrUnauthorizedForCredentials`, `httpResponseToError`, `registryHTTPResponseToError`.
- **Dependencies:** `distribution errcode`, `handleErrorResponse` from `distribution_error.go`, `logrus`.
- **Integration role:** Produces cleaner caller-facing errors while preserving unwrap/type information for programmatic handling.
- **Risks:** Collapsing multi-error lists to first error can lose detail (secondary details only logged); body snippets are truncated, which is good for safety but may reduce diagnostics.
- **Study notes:** Uses formatting tricks (`%.0w`) to keep wrapped typed errors accessible without verbose duplication.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/paths_common.go`
- **Purpose:** Non-FreeBSD build constant for system config root.
- **Key symbols/config:** `etcDir = "/etc"` with `!freebsd` build tag.
- **Dependencies:** Consumed by cert/registries path builders.
- **Integration role:** OS-specific path baseline for registry/certs configuration lookup.
- **Risks:** Minimal; correctness depends on build tags.
- **Study notes:** Pairs with FreeBSD override file.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/paths_freebsd.go`
- **Purpose:** FreeBSD-specific config root override.
- **Key symbols/config:** `etcDir = "/usr/local/etc"` with `freebsd` build tag.
- **Dependencies:** Same consumers as common paths file.
- **Integration role:** Ensures expected FreeBSD filesystem layout for certs/registries config.
- **Risks:** Minimal; wrong constant would silently break config discovery.
- **Study notes:** Tiny but important portability shim.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/registries_d.go`
- **Purpose:** Loads/merges `registries.d` YAML and resolves lookaside signature storage + sigstore-attachment policy.
- **Key symbols/config:** `registryConfiguration`, `registryNamespace`, `systemRegistriesDirPath`, `loadAndMergeConfig`, `lookasideStorageBaseURL`, `signatureTopLevel`, `useSigstoreAttachments`, `lookasideStorageURL`.
- **Dependencies:** YAML v3, filesystem/homedir/rootless helpers, docker reference policy namespace methods.
- **Integration role:** Configuration backbone for signature read/write endpoints and sigstore attachment enablement.
- **Risks:** Duplicate namespace/default definitions are hard errors; missing config falls back to built-in file paths (operationally significant default).
- **Study notes:** Namespace resolution order is full identity -> parent namespaces -> default; write path prefers staging keys when present.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/wwwauthenticate.go`
- **Purpose:** Lightweight parser for `WWW-Authenticate` challenges and auth scope strings.
- **Key symbols/config:** `challenge`, octet classification table (`octetTypes`), `iterateAuthHeader`, `parseAuthScope`, `parseValueAndParams`.
- **Dependencies:** `iter.Seq` iterator style, HTTP headers, string parsing utilities.
- **Integration role:** Feeds auth negotiation/retry logic in client request and error handling flows.
- **Risks:** Parser is intentionally not fully RFC 7235 compliant (single challenge limitation per header line, whitespace caveats); could miss edge-case server formats.
- **Study notes:** Despite limits, it is stricter and more structured than ad-hoc parsing; lowercases scheme/parameter keys for stable matching.

