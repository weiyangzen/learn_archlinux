# Research: sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/handshaker/handshaker.go

Source group: `group-033438-a90894be5d5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/handshaker/handshaker.go`

### Purpose
Implements the S2A-backed TLS handshake driver used by `s2a-go`: it mediates between a raw `net.Conn` peer and the S2A gRPC `SetUpSession` stream, then constructs a record-layer secure connection (`record.NewConn`) from S2A-provided session state.

### Important symbols and configuration
- `Handshaker` interface: `ClientHandshake`, `ServerHandshake`, `Close`.
- `ClientHandshakerOptions` / `ServerHandshakerOptions`: TLS min/max versions, cipher suites, identities, target name, and optional session-ticket waitgroup (client only).
- `s2aHandshaker` struct: owns S2A stream, peer conn, mode (`isClient`), token manager, and evolving `localIdentities`.
- Constants/vars:
  - `appProtocol = "grpc"` sent in start requests.
  - `frameLimit = 64KiB` per peer read.
  - `errPeerNotResponding` sentinel for deadlock/no-progress condition.
- Constructors:
  - `NewClientHandshaker` / `NewServerHandshaker` open `SetUpSession` with `grpc.WaitForReady(true)` and try to initialize single-token access manager (non-fatal if creation fails).
- Core flow:
  - `ClientHandshake`: builds `ClientSessionStartReq`, normalizes `TargetName` host via `net.SplitHostPort`.
  - `ServerHandshake`: reads initial bytes from peer first, then builds `ServerSessionStartReq`.
  - `setUpSession`: validates status/`bytes_consumed`, runs `processUntilDone`, verifies `LocalIdentity`, builds record-layer conn.
  - `processUntilDone`: loop of `OutFrames -> conn.Write`, `conn.Read -> SessionNextReq`, tracks `unusedBytes`, updates chosen local identity from response.
- Auth:
  - `getAuthMechanisms`: derives token auth per identity (or default token when identity set is empty).

### Dependencies
- Internal packages:
  - `authinfo` to convert `SessionResult` into gRPC `credentials.AuthInfo`.
  - `record` to instantiate secure transport from key material and sequence numbers.
  - `tokenmanager` for per-identity/default access token acquisition.
  - `commonpb`, `s2apb` proto APIs for handshake messages and results.
- External:
  - `google.golang.org/grpc` streaming client APIs.
  - `net`, `io`, `sync`, and gRPC `codes`/`credentials`/`grpclog`.

### Integration role
Acts as the boundary adapter between:
- Upstream caller that has a plain transport (`net.Conn`) and wants TLS-like secure conn + auth info.
- S2A control-plane handshaker service over gRPC.
- Local record protocol implementation consuming S2A-derived traffic secrets and sequence state.

### Risks and edge cases
- Potential nil dereference if `clientOpts`/`serverOpts` are missing when handshake methods assume fields.
- `frameLimit` fixed at 64KiB may constrain unusual handshake frame patterns.
- Token manager initialization failures are logged and silently degrade to unauthenticated mechanism (`nil` auth list).
- Progress deadlock detection relies on `len(resp.OutFrames)==0 && n==0`; behavior depends on peer/socket semantics.
- Strict `bytes_consumed` bounds checks prevent slice misuse; errors here abort handshake.
- Identity mutation during handshake (`resp.LocalIdentity`) intentionally narrows future auth assertions; incorrect service behavior could affect token selection.

### Study notes
- The state machine is incremental and byte-accurate: `unusedBytes` carry-over is central for correctness.
- Server path differs from client path by consuming peer bytes before first S2A call.
- Final security context is not Go `crypto/tls`; it is custom record handling keyed by S2A session result.
- `Close()` only closes the gRPC send side (`CloseSend`), so lifecycle expectations for peer conn are external.

