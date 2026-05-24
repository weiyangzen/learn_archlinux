# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/alts/utils.go

Source group: `group-034413-5f52c435d0d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/alts/alts.go`

- **Purpose**
  - Implements gRPC `TransportCredentials` for ALTS (Application Layer Transport Security) on GCP.
  - Handles client/server ALTS handshakes and protocol-version compatibility checks.
  - Exposes ALTS-specific auth metadata via the `AuthInfo` interface.

- **Important symbols / configuration**
  - `hypervisorHandshakerServiceAddress = "dns:///metadata.google.internal.:8080"`: default in-VM handshaker endpoint.
  - `defaultTimeout = 30s`: server-side handshake timeout.
  - Version gates are hardcoded to RPC protocol `2.1` min/max (`protocolVersion*` constants, `minRPCVersion`, `maxRPCVersion`).
  - `ErrUntrustedPlatform`: ALTS disabled unless runtime is detected as GCP (`googlecloud.OnGCE()` via `once.Do` + `vmOnGCP`).
  - `ClientOptions` / `ServerOptions`: allow custom handshaker address; client can set expected target service accounts.
  - `altsTC`: concrete `credentials.TransportCredentials` implementation (`ClientHandshake`, `ServerHandshake`, `Clone`, `Info`, `OverrideServerName`).
  - `checkRPCVersions` + `compareRPCVersions`: intersection logic for local/peer supported RPC protocol ranges.

- **Dependencies**
  - gRPC credentials stack: `google.golang.org/grpc/credentials`.
  - ALTS internals: `alts/internal`, `handshaker`, `handshaker/service`, ALTS proto types (`altspb`).
  - Platform detection: `google.golang.org/grpc/internal/googlecloud`.
  - Standard libs: `context`, `net`, `sync`, `time`, `errors`, `fmt`.

- **Integration role**
  - Entry points are `NewClientCreds` and `NewServerCreds`, consumed by gRPC dial/server setup as transport creds.
  - Delegates cryptographic/session establishment to ALTS handshaker service; this file is orchestration and policy glue.
  - Performs post-handshake type assertion to `alts.AuthInfo` and peer/local RPC version compatibility enforcement.

- **Risks / caveats**
  - Non-GCP environments fail fast with `ErrUntrustedPlatform`; portability is intentionally constrained.
  - Commented “possible context leak” in `ClientHandshake`: cancel is only called on error in this layer.
  - `service.Dial` connection is intentionally shared and not closed here; lifecycle assumptions live in lower layers.
  - Version policy is strict and static (`2.1` only in this snapshot), which can become an interop bottleneck if peers diverge.

- **Study notes**
  - Follow-up reading targets: ALTS handshaker internals (`internal/handshaker/*`) and concrete `AuthInfo` implementation type.
  - `Clone()` deep-copies `accounts` slice but does not copy `boundAccessToken` (it remains zero-value unless set elsewhere), worth tracing if token binding is expected.
  - `OverrideServerName` mutates `ProtocolInfo.ServerName`; verify whether ALTS path actually uses this override downstream.

---

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/alts/utils.go`

- **Purpose**
  - Provides convenience helpers for extracting ALTS auth metadata from gRPC request/call context.
  - Adds server-side client authorization helper based on peer service account allowlist.

- **Important symbols / configuration**
  - `AuthInfoFromContext(ctx)`: pulls `peer.Peer` from context then delegates to `AuthInfoFromPeer`.
  - `AuthInfoFromPeer(p)`: type-asserts `p.AuthInfo` to `alts.AuthInfo`.
  - `ClientAuthorizationCheck(ctx, expectedServiceAccounts)`: case-insensitive match (`strings.EqualFold`) against `PeerServiceAccount`; returns `codes.PermissionDenied` on failure.

- **Dependencies**
  - gRPC metadata/status primitives: `peer`, `codes`, `status`.
  - Standard libs: `context`, `errors`, `strings`.

- **Integration role**
  - Intended for RPC handlers/interceptors to enforce caller identity after ALTS transport auth succeeds.
  - Bridges transport-layer ALTS identity into application-layer authorization logic.

- **Risks / caveats**
  - Authorization helper is simple allowlist matching only; no wildcarding, pattern matching, or richer policy model.
  - `EqualFold` may hide case-format inconsistencies; service-account identity semantics should be confirmed upstream.
  - Fails closed when context lacks ALTS peer info, which is safe but may surface as broad `PermissionDenied` in mixed-credential deployments.

- **Study notes**
  - Good candidate to wrap in project-specific auth middleware that adds audit logging and explicit principal-to-role mapping.
  - If callers need richer error typing/observability, extend around this helper rather than modifying vendored source directly.

