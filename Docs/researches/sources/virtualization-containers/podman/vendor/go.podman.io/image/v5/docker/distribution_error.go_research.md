# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/distribution_error.go

Source group: `group-035664-bed0219c80f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/body_reader.go`
- **Purpose:** Wraps blob response bodies with retryable reads; can reconnect after limited transport failures (`io.ErrUnexpectedEOF`, `ECONNRESET`) and continue via HTTP range requests.
- **Important symbols/config:** `bodyReader`, `newBodyReader`, `Read`, `errorIfNotReconnecting`, `parseContentRange`; heuristics use `bodyReaderMinimumProgress` (1 MiB) and `bodyReaderMSSinceLastRetry` (60s).
- **Dependencies:** `dockerClient.makeRequest`, HTTP `Range`/`Content-Range`, `logrus`, syscall error matching.
- **Integration role:** Used by blob download path (`getBlob`) so callers get a normal `io.ReadCloser` with transparent reconnect behavior.
- **Risks:** Retry logic is heuristic and intentionally narrow; rejects servers returning malformed or non-tail `Content-Range`; sleeps + jitter adds latency; only two error classes trigger reconnect.
- **Study notes:** Track fields (`offset`, `lastRetryOffset`, `lastSuccessTime`) to understand retry decisions and debug logs.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/cache.go`
- **Purpose:** Defines Docker-specific BlobInfoCache scoping and location encoding/decoding.
- **Important symbols/config:** `bicTransportScope` (registry/domain scope), `newBICLocationReference` (repo scope), `parseBICLocationReference`.
- **Dependencies:** `reference.Domain`, `reference.Named.Name`, `types.BIC*` cache types.
- **Integration role:** Shared by source/destination blob reuse and mount logic.
- **Risks:** Cache location is opaque string-based; parsing failures can silently skip candidates upstream.
- **Study notes:** Reuse model is registry-wide transport scope + repository location granularity.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/distribution_error.go`
- **Purpose:** Parses registry HTTP error bodies and normalizes them to distribution `errcode` errors.
- **Important symbols/config:** `UnexpectedHTTPStatusError`, `unexpectedHTTPResponseError`, `parseHTTPErrorResponse`, `handleErrorResponse`, `mergeErrors`.
- **Dependencies:** `github.com/docker/distribution/registry/api/errcode`, `WWW-Authenticate` parsing via `iterateAuthHeader`.
- **Integration role:** Core error-decoding path used by higher-level HTTP->error conversion.
- **Risks:** Non-standard response bodies become parse errors; multi-error merging may obscure which error is most actionable.
- **Study notes:** Special handling for OAuth header errors on `401` and legacy `"details"` JSON field.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/docker_client.go`
- **Purpose:** Central registry client: TLS/proxy setup, auth challenge handling, bearer token caching, request execution with retries/backoff, manifest/blob/signature helpers.
- **Important symbols/config:** `dockerClient`, `newDockerClient*`, `detectProperties`, `makeRequest*`, `setupRequestAuth`, `obtainBearerToken`, `getBlob`, `fetchManifest`; constants for paths and backoff (`backoffNumIterations`, delays).
- **Dependencies:** registry APIs (`errcode`, `v2`), auth/config (`config`, `sysregistriesv2`), TLS helpers, iolimits, semaphore for token synchronization.
- **Integration role:** Shared transport backbone for both source and destination implementations.
- **Risks:** Complex auth/scope flows (including `insufficient_scope` retry), token cache concurrency, retry behavior on `429`, and non-uniform registry behavior can produce edge-case failures.
- **Study notes:** Read in layers: client construction -> `detectProperties` ping -> request/auth path -> blob/manifest/signature convenience functions.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/docker_image.go`
- **Purpose:** Docker image wrapper plus repository-level operations (`GetRepositoryTags`, `GetDigest`).
- **Important symbols/config:** `Image` struct, `newImage`, module-level `GetRepositoryTags`, `GetDigest`.
- **Dependencies:** `newImageSource`, generic `image.FromSource`, docker client request paths (`tagsPath`, `manifestPath`), `manifest.DefaultRequestedManifestMIMETypes`.
- **Integration role:** User-facing image operations on top of lower-level source/client.
- **Risks:** Registry quirks handled with exceptions (empty/null tags, digest-like tags in tag list, docker.io v1 search behavior elsewhere); HEAD digest path may ignore mirror behavior by design note.
- **Study notes:** Tag pagination via `Link` header mirrors similar catalog pagination patterns in client code.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/docker_image_dest.go`
- **Purpose:** Implements Docker registry push-side `ImageDestination`: blob upload/reuse/mount, manifest upload, signature writes (lookaside, extension API, sigstore attachments).
- **Important symbols/config:** `dockerImageDestination`, `PutBlobWithOptions`, `TryReusingBlobWithOptions`, `PutManifest`, `PutSignaturesWithFormat`, `putSignaturesToSigstoreAttachments`, `putSignaturesToAPIExtension`.
- **Dependencies:** `dockerClient`, BlobInfoCache, compression metadata types, signature subsystem, manifest helpers.
- **Integration role:** Main write path for copy/push workflows with optimization via existence checks and cross-repo mounts.
- **Risks:** Non-transactional behavior; mount cancellation is best-effort and registry-dependent; signature update operations can be racy/non-atomic; compatibility heuristics for manifest rejection codes.
- **Study notes:** Understand upload state machine: `POST` initiate -> `PATCH` stream -> `PUT ?digest=` finalize.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/docker_image_src.go`
- **Purpose:** Implements Docker registry pull-side `ImageSource`: mirror probing, manifest caching, full/partial blob fetch, signature retrieval across mechanisms.
- **Important symbols/config:** `dockerImageSource`, `newImageSource`/`newImageSourceAttempt`, `ensureManifestIsLoaded`, `GetBlobAt`, `GetSignaturesWithFormat`, `deleteImage`.
- **Dependencies:** `sysregistriesv2` mirror config, `dockerClient`, multipart parsing, signature modules, `none.NoCache` for attachment fetches.
- **Integration role:** Main read path for pull/copy; selects working mirror and keeps manifest/signature digest consistency.
- **Risks:** Mirror error aggregation can be complex; partial-blob logic must serialize stream consumption correctly; custom buffered reader concurrency may be subtle.
- **Study notes:** `ensureManifestIsLoaded` is critical for avoiding digest/signature mismatch during tag races.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/docker_transport.go`
- **Purpose:** Registers Docker transport and defines Docker reference semantics for parsing, policy scope identity, source/destination/image creation, delete.
- **Important symbols/config:** `Transport`, `dockerReference`, `UnknownDigestSuffix`, `ParseReference`, `PolicyConfigurationIdentity`, `tagOrDigest`.
- **Dependencies:** `transports` registry, docker `reference` package, `policyconfiguration`.
- **Integration role:** Entry point translating user transport strings into concrete source/destination/client workflows.
- **Risks:** Disallows tag+digest refs (intentional limitation); unknown-digest mode changes policy namespace behavior and push semantics.
- **Study notes:** `StringWithinTransport` and policy identity are intentionally not just display strings; they drive trust policy lookup.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/errors.go`
- **Purpose:** Canonicalizes HTTP/registry failures into usable Go errors and credential-specific wrappers.
- **Important symbols/config:** `ErrTooManyRequests`, `ErrUnauthorizedForCredentials`, `httpResponseToError`, `registryHTTPResponseToError`.
- **Dependencies:** `handleErrorResponse` from distribution error parser, distribution `errcode`.
- **Integration role:** Common error boundary for most request paths.
- **Risks:** Multi-error bodies are collapsed to first error; some detail is only kept in debug logs or wrapped text.
- **Study notes:** `registryHTTPResponseToError` preserves unwrap chain while rewriting message text for readability.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/paths_common.go`
- **Purpose:** Non-FreeBSD build constant for system config root.
- **Important symbols/config:** `etcDir = "/etc"`.
- **Dependencies:** Build tags (`!freebsd`).
- **Integration role:** Used when resolving cert/config directories.
- **Risks:** Platform-dependent path assumptions if build tags misapplied.
- **Study notes:** Paired with FreeBSD variant for path portability.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/paths_freebsd.go`
- **Purpose:** FreeBSD-specific system config root override.
- **Important symbols/config:** `etcDir = "/usr/local/etc"`.
- **Dependencies:** Build tag (`freebsd`).
- **Integration role:** Ensures correct cert/config lookup paths on FreeBSD.
- **Risks:** Wrong runtime path if environment diverges from expected FreeBSD layout.
- **Study notes:** Tiny but important for cert discovery behavior parity.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/registries_d.go`
- **Purpose:** Loads/merges `registries.d` signature storage config and resolves lookaside/sigstore attachment behavior.
- **Important symbols/config:** `registryConfiguration`, `registryNamespace`, `loadRegistryConfiguration`, `lookasideStorageBaseURL`, `signatureTopLevel`, `useSigstoreAttachments`, `lookasideStorageURL`.
- **Dependencies:** YAML parsing, configfile search paths, rootless/homedir helpers, docker reference policy namespace logic.
- **Integration role:** Supplies per-registry signature read/write locations and attachment policy to source/destination/client constructors.
- **Risks:** Duplicate namespace/default definitions fail fast; malformed URLs/config break signature workflows; defaults differ for rootless vs root.
- **Study notes:** Resolution precedence is exact identity -> parent namespaces -> `default-docker` -> built-in filesystem default.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/wwwauthenticate.go`
- **Purpose:** Lightweight parser for `WWW-Authenticate` challenges and auth scope strings.
- **Important symbols/config:** `challenge`, `iterateAuthHeader`, `parseAuthScope`, token/quoted parsing helpers (`expectToken`, `expectTokenOrQuoted`).
- **Dependencies:** HTTP headers, Go `iter` package, RFC-inspired token classification.
- **Integration role:** Feeds auth challenge handling, bearer token acquisition, and insufficient-scope retry logic in `dockerClient`.
- **Risks:** Parser is intentionally not fully RFC 7235-compliant (notably multiple challenges in one header); malformed headers may be ignored.
- **Study notes:** Good file to inspect when debugging auth negotiation edge cases across registries.

