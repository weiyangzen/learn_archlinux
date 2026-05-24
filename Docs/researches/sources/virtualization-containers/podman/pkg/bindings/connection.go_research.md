# Research: sources/virtualization-containers/podman/pkg/bindings/connection.go

Source group: `group-034677-c0d36976746a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/pkg/bindings/README.md`

**Purpose**
- User-facing guide for Podman Go bindings: how to connect to Podman service and run core operations (images/containers/pods/networks/manifests).

**Important symbols/configuration**
- Service startup modes:
  - Rootful: `systemctl start podman.socket`
  - Rootless: `systemctl start --user podman.socket`
  - Manual debug: `podman --log-level=debug system service -t0`
- Socket defaults:
  - Rootful: `/run/podman/podman.sock`
  - Rootless: `/run/user/<uid>/podman/podman.sock`
- Core API entrypoint in examples: `bindings.NewConnection(...)`.
- Optional args pattern: `new(*Options).WithX(...)` with pointer-backed composite values (mutation warning).
- Build-size optimization: Go build tag `"remote"` to exclude local-only Podman code.

**Dependencies**
- Requires running Podman system service and Podman runtime dependencies.
- Example imports rely on `go.podman.io/podman/v6/pkg/bindings` plus subpackages (`containers`, `images`, `specgen`).

**Integration role**
- Onboarding contract for any code using bindings; explains operational preconditions and common workflows before touching package internals.

**Risks**
- Doc typo risk: image example text contains `quay.ioo/...` while code uses `quay.io/...`.
- Rootful/rootless socket confusion can cause connection failures.
- Option-struct mutation after `With*` setup can create subtle behavioral bugs.

**Study notes**
- Keep this README aligned with `connection.go` behavior (URI schemes, service/ping expectations).
- Useful troubleshooting path: service logs (`journalctl`) + socket-level inspection (`socat`).

---

### FILE: `sources/virtualization-containers/podman/pkg/bindings/connection.go`

**Purpose**
- Implements transport/session bootstrap for bindings and request execution primitives across `ssh`, `unix`, and `tcp`.

**Important symbols/configuration**
- Types:
  - `Connection { URI, Client, tls }`
  - `APIResponse { *http.Response, Request }`
  - `Options { URI, Identity, TLSCertFile, TLSKeyFile, TLSCAFile, Machine }`
  - `ConnectError` wrapper with `Unwrap()`.
- Context keys/helpers:
  - `GetClient`, `ServiceVersion`, `GetMachineMode`.
- Constructors:
  - `NewConnection`, `NewConnectionWithIdentity`, `NewConnectionWithOptions`.
- Env fallbacks:
  - `CONTAINER_HOST`, `CONTAINER_SSHKEY`, optional proxy `CONTAINER_PROXY`.
- Transport builders:
  - `sshClient`: ssh_config resolution (unless machine mode), identity expansion, optional remote socket discovery via `podman info`.
  - `unixClient`: unix socket dial.
  - `tcpClient`: optional TLS setup and proxy dial path (3s timeout when context dialer available).
- Compatibility check:
  - `pingNewConnection` -> `/_ping`, validates `Libpod-API-Version` against client minimal supported version.
- Request path:
  - `DoRequest` builds `/v{api}/libpod{endpoint}`, escapes path params, supports API version override via `API-Version` header, retries `Do` up to 3 times.
- Raw dial access:
  - `GetDialer` only for non-TLS transport with `DialContext`.

**Dependencies**
- External: `semver`, `ssh_config`, `logrus`, `golang.org/x/net/proxy`.
- Podman/common: `common/pkg/ssh`, `pkg/util/tlsutil`, `version`, `storage/pkg/fileutils`.
- Standard networking/crypto/http/context packages.

**Integration role**
- Central connection substrate used by all higher-level binding subpackages; it injects connection/version state into context and normalizes API URL construction and retries.

**Risks**
- Context-value coupling: callers must pass returned context; missing context causes runtime errors.
- Retry logic reuses one `http.Request`; generally fine, but bodies from non-rewindable readers may fail on retry.
- `API-Version` header trust can force unsupported version routing if misused.
- `GetDialer` type assertion to `*http.Transport` assumes transport type remains standard.
- SSH alias resolution changes host/user/identity implicitly; can surprise users if ssh_config is unexpected.

**Study notes**
- Version gating is strict at connection time (`/_ping`), reducing late endpoint failures.
- Machine mode intentionally bypasses ssh_config parsing; behavior differs from regular ssh URLs.
- TCP path-prefix support mirrors Docker-compatible routing expectations.

---

### FILE: `sources/virtualization-containers/podman/pkg/bindings/doc.go`

**Purpose**
- Package-level doc stub directing readers to the bindings README for full documentation.

**Important symbols/configuration**
- No runtime symbols; only package comment with upstream README URL.

**Dependencies**
- None beyond package declaration.

**Integration role**
- Keeps GoDoc minimal while centralizing detailed usage docs in README.

**Risks**
- Link drift risk if upstream path changes.

**Study notes**
- Treat as documentation pointer, not authoritative behavior source.

---

### FILE: `sources/virtualization-containers/podman/pkg/bindings/errors.go`

**Purpose**
- Defines response/body error processing for binding calls and API-version-specific error type.

**Important symbols/configuration**
- `ErrNotImplemented` sentinel.
- `APIResponse.Process` / `ProcessWithError`:
  - Reads full response body.
  - Success/3xx -> optional JSON unmarshal into caller object.
  - `409 Conflict` -> unmarshal into provided conflict model.
  - JSON error payload -> `errorhandling.ErrorModel`.
  - Non-JSON -> wraps raw body + status in `ErrorModel`.
- `handleError`: generic JSON unmarshal helper, expects target implementing `error`.
- `CheckResponseCode`: extracts code from `ErrorModel` or `PodConflictErrorModel`.
- `APIVersionError` + constructor: structured error for endpoint requiring newer server API.

**Dependencies**
- Standard `encoding/json`, `io`, `errors`, `fmt`.
- Podman `pkg/errorhandling`.
- `semver` for versioned compatibility messaging.

**Integration role**
- Uniform error normalization layer used after `DoRequest`; enables higher-level bindings to branch on status/model type.

**Risks**
- `handleError` uses type assertion `unmarshalErrorInto.(error)`; panic possible if wrong type passed.
- `Content-Type` equality check is strict (`application/json`), so `application/json; charset=utf-8` may bypass JSON parsing path.
- Full `io.ReadAll` may be expensive for unexpectedly large bodies.

**Study notes**
- Error-model polymorphism (`ErrorModel` vs `PodConflictErrorModel`) is key for callers needing status-aware handling.
- `APIVersionError` complements connection-time minimum-version check for endpoint-specific requirements.

