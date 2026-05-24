# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/daemon/daemon_transport.go

Source group: `group-035666-7c9b1e728052`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/daemon/client.go`
- **Purpose:** Builds a Docker Engine API client from `types.SystemContext`, with careful transport/TLS behavior so Unix/npipe sockets are not accidentally treated as TLS HTTP.
- **Important symbols/config:** `newDockerClient`, `tlsConfig`, `httpConfig`; key inputs are `DockerDaemonHost`, `DockerDaemonInsecureSkipTLSVerify`, `DockerDaemonCertPath`, and optional `BaseTLSConfig`.
- **Dependencies:** `github.com/moby/moby/client` for Docker API client/options, `github.com/docker/go-connections/tlsconfig` for cipher defaults, Go `net/http`, `crypto/tls`, `crypto/x509`.
- **Integration role:** Shared client bootstrap used by daemon source/destination flows (`ImageSave`/`ImageLoad` paths), centralizing connection policy.
- **Risks:** `InsecureSkipTLSVerify` weakens trust; cert-path handling hard-fails on missing/invalid `ca.pem`/`cert.pem`/`key.pem`; transport selection depends on URL scheme correctness.
- **Study notes:** Comments document subtle `proto` vs `scheme` behavior in moby client; code intentionally avoids `WithTLSClientConfig` to preserve root CA behavior and crypto choices.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/daemon/daemon_dest.go`
- **Purpose:** Implements Docker-daemon image destination by streaming a tar archive into Docker `ImageLoad` via pipe + background goroutine.
- **Important symbols/config:** `daemonImageDestination`, `newImageDestination`, `imageLoadGoroutine`, `imageLoad`, `CommitWithOptions`, `Close`; `mustMatchRuntimeOS` is true only when using default local daemon host.
- **Dependencies:** Moby client `ImageLoad`, JSON progress decoding via `jsonstream.Message`, tar composition via internal `tarfile.Writer/Destination`, cancellation with `context`.
- **Integration role:** Acts as write path for `docker-daemon:` transport; wraps generic tarfile destination but commits by finalizing stream and waiting for daemon load status.
- **Risks:** Non-transactional semantics (partial visibility/cleanup uncertainty); cancellation is best-effort (explicit `CloseWithError` used to force body termination); goroutine/channel lifecycle correctness is critical.
- **Study notes:** Buffered `statusChannel` avoids goroutine leak when commit never occurs; commit order is archive close -> writer close -> wait for goroutine status.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/daemon/daemon_src.go`
- **Purpose:** Implements Docker-daemon image source by calling `ImageSave` and materializing a tar reader-backed source.
- **Important symbols/config:** `daemonImageSource`, `newImageSource`, `Reference`; `tarfile.NewReaderFromStream` then `tarfile.NewSource(..., true, ...)`.
- **Dependencies:** Moby client `ImageSave`, internal `tarfile` reader/source abstractions, `private.ImageSource`/`types.ImageSource`.
- **Integration role:** Read path for `docker-daemon:` transport; provides source object used by higher-level image copy/inspection flows.
- **Risks:** Not true streaming parse (needs seek/re-read due manifest placement); assumes reference form yields exactly one image tarball; failures bubble from daemon or tar parsing.
- **Study notes:** Code explicitly explains why fully streaming extraction is avoided; client is closed immediately after obtaining stream/reader setup.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/daemon/daemon_transport.go`
- **Purpose:** Defines and registers `docker-daemon` transport, reference parsing/validation, policy identity/namespaces, and source/destination constructors.
- **Important symbols/config:** `Transport`, `daemonTransport`, `daemonReference`, `ParseReference`, `NewReference`, `PolicyConfigurationIdentity`, `PolicyConfigurationNamespaces`, `DeleteImage`.
- **Dependencies:** OCI digest parsing (`go-digest`), Docker reference normalization (`docker/reference`), policy namespace helpers (`docker/policyconfiguration`), transport registry and image constructors.
- **Integration role:** Entry point for `docker-daemon:` URLs in containers/image; enforces accepted reference forms and bridges to source/destination implementations.
- **Risks:** Ambiguous digest-vs-tag syntax handled with strict rules; tag+digest references intentionally rejected; policy behavior differs for ID-based refs (root namespace only), which can surprise users.
- **Study notes:** `ParseReference` is stricter than generic Docker parsing to reduce ambiguity; delete is deliberately unimplemented due unclear daemon-local semantics.

