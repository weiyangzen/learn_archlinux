# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/daemon/daemon_transport.go

Source group: `group-027945-e01b8ccd5187`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/daemon/client.go`

- **Purpose:** Builds a Docker Engine API client for the `docker-daemon` transport, with careful scheme-aware HTTP/TLS behavior.
- **Important symbols/config:**
  - `newDockerClient(sys)`: chooses daemon host (`DefaultDockerHost` vs `sys.DockerDaemonHost`) and selects transport setup by parsed URL scheme.
  - `tlsConfig(sys)`: constructs `http.Client` with `tls.Config`, optionally cloning `sys.BaseTLSConfig`, applying `InsecureSkipVerify`, CA bundle (`ca.pem`), and client cert/key (`cert.pem`/`key.pem`).
  - `httpConfig()`: explicit non-TLS `http.Client` for `http://` sockets.
- **Dependencies:** `github.com/moby/moby/client`, `github.com/docker/go-connections/tlsconfig`, Go `net/http`, `crypto/tls/x509`, and `types.SystemContext`.
- **Integration role:** Shared client factory used by daemon source/destination paths; centralizes daemon connectivity and TLS policy in one place.
- **Risks:**
  - `InsecureSkipVerify` can silently disable server verification.
  - TLS behavior is sensitive to `WithHTTPClient` side effects; incorrect scheme/client pairing could force unwanted TLS.
  - Cert-path file assumptions (`ca.pem`, `cert.pem`, `key.pem`) are strict and fail hard.
- **Study notes:** The comments document a subtle Moby client design split (`proto` vs `scheme`), and this file intentionally avoids `WithTLSClientConfig` to preserve root pool and cipher-policy control.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/daemon/daemon_dest.go`

- **Purpose:** Implements image push/write into Docker daemon by streaming an OCI/docker tar archive into `ImageLoad`.
- **Important symbols/config:**
  - `daemonImageDestination`: wraps `tarfile.Destination` plus pipe/goroutine state.
  - `newImageDestination(...)`: validates destination must be `name:tag`; sets `mustMatchRuntimeOS`; starts `imageLoadGoroutine`.
  - `imageLoadGoroutine` + `imageLoad`: sends tar stream to daemon and decodes JSON progress/errors from response.
  - `CommitWithOptions`: closes tar writer and waits for load status.
  - `Close`: abort path; uses `CloseWithError` + context cancel to stop upload.
- **Dependencies:** Moby client (`ImageLoad`), `jsonstream.Message`, internal `tarfile` writer/destination, `reference.NamedTagged`, `private.CommitOptions`, `logrus`.
- **Integration role:** Sink endpoint for copy operations targeting `docker-daemon:`; bridges high-level image copy to daemon load API.
- **Risks:**
  - Non-transactional semantics: partial visibility/remnants possible if close/abort occurs.
  - Cancellation reliability depends on HTTP stack behavior; code mitigates with pipe error close.
  - Goroutine/channel lifecycle correctness is critical; buffered status channel prevents leak when commit is never called.
- **Study notes:** `mustMatchRuntimeOS` is tied to whether target is default local daemon host, signaling platform constraints to higher layers.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/daemon/daemon_src.go`

- **Purpose:** Implements image read/import from Docker daemon by calling `ImageSave` and adapting tar to generic image source APIs.
- **Important symbols/config:**
  - `daemonImageSource`: thin wrapper over `tarfile.Source`.
  - `newImageSource(...)`: creates daemon client, calls `ImageSave` for one reference, builds `tarfile.ReaderFromStream`, returns `tarfile.NewSource(...)`.
  - `Reference()`: returns original user reference.
- **Dependencies:** Moby client (`ImageSave`), internal `tarfile` reader/source, `private.ImageSource`, `types.SystemContext`.
- **Integration role:** Source endpoint for copy/pull-like flows from local daemon into containers/image processing pipeline.
- **Risks:**
  - Fully streaming parse is not feasible due to Docker tar manifest placement; implementation relies on seekable/readable archive conversion.
  - Assumes reference resolves to one image tarball (as noted in comments), so ambiguous daemon behavior could break expectations.
- **Study notes:** Design intentionally favors correctness over brittle stream heuristics for config/layer ordering.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/daemon/daemon_transport.go`

- **Purpose:** Defines and registers the `docker-daemon` transport, reference parsing/validation, policy identity behavior, and source/destination constructors.
- **Important symbols/config:**
  - `Transport` / `daemonTransport`: transport identity and parser entrypoints.
  - `daemonReference { id, ref }`: mutually exclusive digest-ID vs named reference model.
  - `ParseReference` / `NewReference`: strict handling of digest-vs-name ambiguity; rejects name-only and tag+digest combos.
  - `PolicyConfigurationIdentity` / `PolicyConfigurationNamespaces`: named refs map to docker policy namespaces; ID refs fall back to root scope.
  - `NewImage`, `NewImageSource`, `NewImageDestination`, `DeleteImage`.
- **Dependencies:** `transports.Register`, OCI `digest`, Docker `reference` and `policyconfiguration`, internal `image.FromReference`, daemon src/dest constructors.
- **Integration role:** Core adapter that plugs Docker daemon storage into the containers/image transport framework and signature-policy lookup model.
- **Risks:**
  - Reference ambiguity around digest-like strings is intentionally strict; callers may hit surprising rejections.
  - Panics guard “should never happen” invariants in policy helpers if upstream assumptions are violated.
  - `DeleteImage` is unimplemented, so lifecycle tooling must handle deletion elsewhere.
- **Study notes:** The file encodes nuanced policy semantics: unnamed ID-based images cannot be safely namespaced, so trust policy must rely on global/root scope for those cases.

