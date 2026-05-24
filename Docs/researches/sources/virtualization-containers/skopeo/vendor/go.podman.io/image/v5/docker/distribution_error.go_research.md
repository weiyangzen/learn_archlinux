# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/distribution_error.go

Source group: `group-037474-afc5829e6585`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/body_reader.go`
- **Purpose:** Wraps blob `io.ReadCloser` with transparent reconnect-on-read-failure logic for limited network errors.
- **Important symbols/config:** `bodyReader`, `newBodyReader`, `Read`, `errorIfNotReconnecting`, `parseContentRange`; heuristics use `bodyReaderMinimumProgress` (1 MiB) and `bodyReaderMSSinceLastRetry` (60s).
- **Dependencies:** `dockerClient.makeRequest`, HTTP `Range`/`Content-Range`, `logrus`, `syscall.ECONNRESET`, `io.ErrUnexpectedEOF`.
- **Integration role:** Used by blob download path so callers get a mostly continuous stream even if one connection drops.
- **Risks:** Only retries specific errors; strict `Content-Range` validation rejects partial/misaligned resumes; heuristic may still cause repeated retries under unstable links.
- **Study notes:** Trace `offset`, `lastRetryOffset`, and `lastSuccessTime` transitions to understand reconnect gating.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/cache.go`
- **Purpose:** Defines blob-info-cache scoping/encoding helpers for Docker transport.
- **Important symbols/config:** `bicTransportScope` (registry-domain scope), `newBICLocationReference` (repo scope), `parseBICLocationReference`.
- **Dependencies:** `reference.Domain`, `reference.ParseNormalizedNamed`, `types.BIC*` structs.
- **Integration role:** Shared by source/destination reuse logic to locate reusable blobs.
- **Risks:** Wrong opaque values would mis-scope cache hits across repos/registries.
- **Study notes:** Transport scope is broad (registry), location scope is narrower (repository).

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/distribution_error.go`
- **Purpose:** Parses registry error bodies and auth-header signals into typed Go errors.
- **Important symbols/config:** `UnexpectedHTTPStatusError`, `unexpectedHTTPResponseError`, `parseHTTPErrorResponse`, `handleErrorResponse`, `mergeErrors`.
- **Dependencies:** Docker distribution `errcode`, `WWW-Authenticate` parsing via `iterateAuthHeader`, JSON decoding.
- **Integration role:** Core error normalization for all HTTP failure handling in this package.
- **Risks:** Nonstandard/invalid JSON bodies degrade to parse errors; multi-error merges may require caller unwrapping.
- **Study notes:** 401 handling prioritizes OAuth header semantics, then merges with body-derived errors.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/docker_client.go`
- **Purpose:** Central registry client: TLS/proxy setup, auth/token caching, request execution/retry, manifest/blob/signature helpers.
- **Important symbols/config:** `dockerClient`, `newDockerClient*`, `detectProperties`, `makeRequest*`, `obtainBearerToken`, `getBlob`, `fetchManifest`, `getSigstoreAttachmentManifest`; backoff constants and token lifetime floor.
- **Dependencies:** `sysregistriesv2`, auth config, TLS/cert helpers, distribution `errcode/v2`, iolimits, manifest/digest libs, semaphore for token lock.
- **Integration role:** Backbone used by both image source and destination paths for all registry I/O.
- **Risks:** Retry paths intentionally skip body-stream retries; insufficient-scope retry currently ignores previous `extraScope`; insecure/http fallback depends on config; external blob fetch intentionally unauthenticated (security-sensitive by design).
- **Study notes:** Start with request flow (`makeRequest` → `detectProperties` → auth setup → `client.Do`) and token-cache locking semantics.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/docker_image.go`
- **Purpose:** High-level image wrapper plus repository tag listing and digest lookup helpers.
- **Important symbols/config:** `Image`, `newImage`, `GetRepositoryTags`, `GetDigest`.
- **Dependencies:** `newImageSource`, `image.FromSource`, Docker tag/list endpoints, manifest accept headers, registry config/client.
- **Integration role:** User-facing convenience over lower-level source/client behavior.
- **Risks:** Registry quirks handled heuristically (null tags, digest-like “tags”); digest lookup via HEAD may vary by registry behavior.
- **Study notes:** `GetRepositoryTags` and `SearchRegistry` (in client file) are distinct paths with separate fallback logic.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/docker_image_dest.go`
- **Purpose:** Implements pushing: blob upload/reuse/mount, manifest upload, signature writes (lookaside/API extension/sigstore attachments).
- **Important symbols/config:** `dockerImageDestination`, `PutBlobWithOptions`, `TryReusingBlobWithOptions`, `PutManifest`, `PutSignaturesWithFormat`, `putSignaturesToSigstoreAttachments`.
- **Dependencies:** `dockerClient`, BlobInfoCache v2 candidates, compression metadata, uploadreader/streamdigest, signature package, OCI descriptor/manifest types.
- **Integration role:** Primary write-side transport implementation for Docker registries.
- **Risks:** Lookaside signature updates are non-atomic; mount-cancel behavior depends on registry quirks; random signature name generation is racy by nature; manifest success accepts broad 2xx-3xx.
- **Study notes:** Reuse flow is key for performance/cost: exact repo check, then cross-repo candidate existence + mount.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/docker_image_src.go`
- **Purpose:** Implements pulling: mirror selection, manifest caching, blob reads (including ranged), signature retrieval, image delete helper.
- **Important symbols/config:** `dockerImageSource`, `newImageSource`, `GetManifest`, `GetBlob`, `GetBlobAt`, `GetSignaturesWithFormat`, `deleteImage`; `maxLookasideSignatures`.
- **Dependencies:** registry mirror config (`sysregistriesv2`), multipart parsing, custom buffered network reader, lookaside/API/sigstore signature paths.
- **Integration role:** Primary read-side transport implementation and consistency anchor (cached manifest for signature digest stability).
- **Risks:** Partial-content handling must match server behavior; custom buffering/concurrency code is subtle; mirror auth stripping avoids credential leakage but can change access behavior.
- **Study notes:** `ensureManifestIsLoaded` is critical for stable signature verification during mutable-tag pulls.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/docker_transport.go`
- **Purpose:** Registers Docker transport and defines Docker reference parsing/serialization/policy namespace behavior.
- **Important symbols/config:** `Transport`, `UnknownDigestSuffix`, `dockerReference`, `ParseReference`, `PolicyConfigurationIdentity`, `tagOrDigest`.
- **Dependencies:** `reference` parser, policy configuration helpers, transport registry.
- **Integration role:** Entry point that maps user reference strings to source/destination/image operations.
- **Risks:** Tag+digest combined references are rejected; unknown-digest mode is write-special and invalid for reads/deletes.
- **Study notes:** `StringWithinTransport` guarantees round-trippable parse format with `//` prefix.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/errors.go`
- **Purpose:** Package-level HTTP→error translation and normalization of registry errors.
- **Important symbols/config:** `ErrTooManyRequests`, `ErrUnauthorizedForCredentials`, `httpResponseToError`, `registryHTTPResponseToError`.
- **Dependencies:** `handleErrorResponse` from distribution_error, distribution `errcode`, `logrus`.
- **Integration role:** Shared error surface used across auth, pull, push, and search flows.
- **Risks:** Collapses multi-error payloads to first error (others only debug-logged), which can hide secondary diagnostics.
- **Study notes:** Returned wrapped types still preserve unwrap visibility for typed checks.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/paths_common.go`
- **Purpose:** Build-tagged OS path constant for system config root.
- **Important symbols/config:** `etcDir = "/etc"` for non-FreeBSD.
- **Dependencies:** Build tags only.
- **Integration role:** Used by cert/config path resolution in client/config loaders.
- **Risks:** None beyond platform selection correctness.
- **Study notes:** Paired with FreeBSD variant below.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/paths_freebsd.go`
- **Purpose:** FreeBSD-specific override for system config root.
- **Important symbols/config:** `etcDir = "/usr/local/etc"` under `freebsd` build tag.
- **Dependencies:** Build tags only.
- **Integration role:** Keeps config/certs discovery aligned with FreeBSD filesystem conventions.
- **Risks:** Misbuild tags would mis-locate config.
- **Study notes:** Minimal but critical for portability.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/registries_d.go`
- **Purpose:** Loads/merges `registries.d` signature-storage config and resolves lookaside/sigstore-attachment behavior.
- **Important symbols/config:** `registryConfiguration`, `registryNamespace`, `loadRegistryConfiguration`, `lookasideStorageBaseURL`, `useSigstoreAttachments`, `lookasideStorageURL`.
- **Dependencies:** `configfile` multi-file read, YAML v3, rootless/homedir helpers, policy identity/namespaces.
- **Integration role:** Supplies per-namespace signature endpoints and sigstore-attachment enablement used by source/destination/client setup.
- **Risks:** Duplicate namespace/default definitions are hard errors; malformed URLs break signature flows; default fallback to local file storage may surprise users.
- **Study notes:** Resolution order is exact identity → parent namespaces → default-docker → built-in default path.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/wwwauthenticate.go`
- **Purpose:** Lightweight parser for `WWW-Authenticate` headers and auth scope strings.
- **Important symbols/config:** `challenge`, `iterateAuthHeader`, `parseAuthScope`, token/quoted-string parsers, `octetTypes`.
- **Dependencies:** HTTP headers, Go `iter` package, RFC-inspired parsing rules.
- **Integration role:** Feeds auth challenge discovery, insufficient-scope retry, and error handling paths.
- **Risks:** Parser is explicitly not fully RFC 7235-compliant (notably multi-challenge-in-one-header handling limitations).
- **Study notes:** Practical behavior favors common registry header formats over full grammar completeness.

