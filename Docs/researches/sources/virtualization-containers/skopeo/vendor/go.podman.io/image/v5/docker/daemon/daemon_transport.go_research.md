# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/daemon/daemon_transport.go

Source group: `group-037476-acaa8357a01d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/daemon/client.go`

**Purpose**
Builds a Docker daemon API client from `types.SystemContext`, with careful scheme-specific HTTP/TLS behavior to avoid accidental TLS on non-TLS transports.

**Important symbols / configuration**
- `newDockerClient(sys)`: chooses daemon host (`DefaultDockerHost` vs `sys.DockerDaemonHost`), parses URL scheme, and selects HTTP client options.
- `tlsConfig(sys)`: constructs `*http.Client` with `*tls.Config`, optionally from `sys.BaseTLSConfig`, `DockerDaemonInsecureSkipTLSVerify`, and certs in `DockerDaemonCertPath` (`ca.pem`, `cert.pem`, `key.pem`).
- `httpConfig()`: plain HTTP client with explicit `TLSClientConfig: nil`.
- Scheme logic:
  - `unix`, `npipe`: do not inject HTTP client TLS settings.
  - `http`: non-TLS HTTP client.
  - default (typically `https`): TLS-configured client.

**Dependencies**
- Docker API client: `github.com/moby/moby/client`
- TLS defaults helper: `github.com/docker/go-connections/tlsconfig`
- Podman image context: `go.podman.io/image/v5/types`
- Go stdlib networking/TLS packages.

**Integration role**
Entry point used by daemon source/destination code to connect to Docker Engine consistently across socket types and custom cert settings.

**Risks**
- TLS behavior is subtle; misconfigured `WithHTTPClient` can force wrong scheme behavior.
- Cert-path handling is strict; missing/invalid PEM files fail client creation.
- `InsecureSkipVerify` can weaken transport security if enabled.

**Study notes**
- Commented rationale is key: Docker client distinguishes connection protocol vs HTTP scheme inference from TLS config.
- Worth comparing with upstream moby `defaultHTTPClient`/TLS env logic during upgrades.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/daemon/daemon_dest.go`

**Purpose**
Implements Docker-daemon image destination (push/load into local daemon) by streaming a generated tar archive into `ImageLoad`.

**Important symbols / configuration**
- `daemonImageDestination`: wraps `tarfile.Destination` plus pipe/goroutine state (`archive`, `writer`, `statusChannel`, `goroutineCancel`, `committed`).
- `newImageDestination(...)`:
  - Requires destination ref be `name:tag` (`reference.NamedTagged`).
  - Sets `mustMatchRuntimeOS` when using default local daemon host.
  - Starts `imageLoadGoroutine` with `io.Pipe`.
- `imageLoadGoroutine` / `imageLoad`:
  - Calls `c.ImageLoad(..., ImageLoadWithQuiet(true))`.
  - Decodes JSON stream and surfaces daemon-reported errors.
- `CommitWithOptions(...)`:
  - Closes archive/writer, marks committed, waits for goroutine status (or context cancel).
- `Close()`:
  - If not committed, aborts upload with `CloseWithError` and cancels context.

**Dependencies**
- Docker client and JSON progress types (`moby/moby`).
- Tar translation layer: `go.podman.io/image/v5/docker/internal/tarfile`.
- Internal image-copy interfaces: `go.podman.io/image/v5/internal/private`, `types`.
- Logging: `sirupsen/logrus`.

**Integration role**
Bridges generic image-copy pipeline (`tarfile.Destination`) with daemon-specific load semantics and lifecycle handling.

**Risks**
- Non-transactional semantics: partial visibility/cleanup uncertainty if close without commit.
- Concurrency/lifecycle correctness depends on proper close/commit ordering.
- HTTP cancellation behavior is historically inconsistent; code mitigates via pipe error close.

**Study notes**
- Buffered `statusChannel` prevents goroutine leak when `Commit` is never called.
- `MustMatchRuntimeOS` behavior depends on daemon host choice, not manifest metadata.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/daemon/daemon_src.go`

**Purpose**
Implements Docker-daemon image source (pull/export from local daemon) by using `ImageSave` tar stream and adapting it to `tarfile.Source`.

**Important symbols / configuration**
- `daemonImageSource`: wraps `*tarfile.Source` plus original `daemonReference`.
- `newImageSource(...)`:
  - Creates daemon client, calls `ImageSave` with single ref string.
  - Reads entire archive via `tarfile.NewReaderFromStream` (non-streaming random-access needs).
  - Builds `tarfile.NewSource(..., true, transportName, nil, -1)`.
- `Reference()`: returns user-specified reference.

**Dependencies**
- Same daemon client factory (`newDockerClient`).
- Tar adapter: `docker/internal/tarfile`.
- Internal/private image source interfaces.

**Integration role**
Provides read side of `docker-daemon:` transport so higher-level copy/inspect paths can treat daemon-exported tar like other image sources.

**Risks**
- No true streaming decode; archive needs seek/re-read behavior, so memory/disk overhead may matter for large images.
- Assumes single-image tar from `ImageSave` for provided ref.

**Study notes**
- The inline comment explains why naive streaming parse is brittle (manifest emitted late).
- Client is closed before returning, but `inputStream`/archive carry data path forward via tar reader construction.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/daemon/daemon_transport.go`

**Purpose**
Defines and registers `docker-daemon` transport, including reference parsing/validation, policy namespace behavior, and source/destination constructors.

**Important symbols / configuration**
- Global `Transport` (`daemonTransport`) registered in `init()`.
- `ParseReference` / `NewReference`:
  - Accepts either image ID digest or non-`NameOnly` named reference.
  - Rejects ambiguous cases: non-canonical digest algos, reserved `sha256` repo name ambiguity, tag+digest dual refs.
- `daemonReference`:
  - Holds exactly one of `id` or `ref`.
  - Implements transport methods (`StringWithinTransport`, `DockerReference`, `NewImageSource`, `NewImageDestination`, etc.).
- Policy mapping:
  - `PolicyConfigurationIdentity`/`Namespaces` delegate named refs to docker policy helpers.
  - ID-based refs collapse to root/default policy scope.
- `DeleteImage`: intentionally unimplemented.

**Dependencies**
- Digest parsing: `github.com/opencontainers/go-digest`
- Docker-style reference/policy helpers in `go.podman.io/image/v5/docker/...`
- Generic image/transports/types packages.

**Integration role**
Core transport glue so `docker-daemon:` references participate in the shared image library APIs (copy, open image, policy checks) with daemon-specific parsing semantics.

**Risks**
- Ambiguity around ID-vs-name namespace weakens intuitive policy scoping.
- Panics on “should-never-happen” invariants if upstream assumptions break.
- Delete semantics deferred; callers must not assume removal support.

**Study notes**
- Parsing strictness is defensive against Docker reference ambiguities.
- Policy behavior for ID-based images is intentionally conservative (global scope fallback).

