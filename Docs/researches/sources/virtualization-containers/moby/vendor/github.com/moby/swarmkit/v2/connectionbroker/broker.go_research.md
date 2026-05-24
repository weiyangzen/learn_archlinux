# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/connectionbroker/broker.go

Source group: `group-033788-2e0d814d0b33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/connectionbroker/broker.go`

### Purpose
Implements a small broker layer that returns a gRPC manager connection for SwarmKit clients, preferring a configured local manager connection when available, otherwise selecting and dialing a remote manager from a weighted remote set.

### Important symbols and configuration
- `type Broker`
  - Fields:
    - `mu sync.Mutex`: protects access to `localConn`.
    - `remotes remotes.Remotes`: remote manager selection/observation backend.
    - `localConn *grpc.ClientConn`: optional pre-established local manager connection.
- `New(remotes remotes.Remotes) *Broker`: constructor.
- `SetLocalConn(*grpc.ClientConn)`: atomically swaps local connection.
- `Select(dialOpts ...grpc.DialOption) (*Conn, error)`:
  - Returns local connection wrapper if `localConn` is set.
  - Falls back to `SelectRemote`.
- `SelectRemote(dialOpts ...grpc.DialOption) (*Conn, error)`:
  - Calls `b.remotes.Select()` for a peer.
  - Appends dial options:
    - Prometheus interceptors (`UnaryClientInterceptor`, `StreamClientInterceptor`).
    - Custom `grpc.WithDialer` using raw `net.DialTimeout("tcp", ...)` to bypass proxy dial behavior.
  - On dial failure: applies negative observation weight to selected peer.
- `Remotes() remotes.Remotes`: exposes remote tracker for external observation/introspection.
- `type Conn`
  - Wraps `*grpc.ClientConn` plus metadata (`isLocal`, `remotes`, `peer`).
- `Conn.Close(success bool) error`:
  - No-op for local conn.
  - For remote conn: records positive/negative observation then closes socket.
- Weight constants used:
  - `remotes.DefaultObservationWeight` and its negative.

### Dependencies
- Standard: `net`, `sync`, `time`.
- External:
  - `google.golang.org/grpc`
  - `github.com/grpc-ecosystem/go-grpc-prometheus`
  - `github.com/moby/swarmkit/v2/api` (`api.Peer`)
  - `github.com/moby/swarmkit/v2/remotes` (selection and feedback loop)

### Integration role
Sits between higher-level control-plane callers and the `remotes` peer selection system:
- Encapsulates manager endpoint choice.
- Injects telemetry interceptors consistently for remote dials.
- Feeds connection outcome back into remote weighting through `ObserveIfExists`.
- Provides uniform `Conn` API where callers report success/failure on close.

### Risks / edge cases
- `grpc.WithDialer` is legacy API in modern gRPC; potential future compatibility pressure.
- Local connection lifecycle is external; broker does not validate health of `localConn` before returning it.
- Success/failure scoring depends on caller passing correct `success` flag to `Close`.
- Local connections skip `ClientConn.Close` (intentional), so ownership assumptions must be respected to avoid leaks elsewhere.
- Dial options are appended internally; caller-provided interceptors/dialer ordering interactions may be subtle.

### Study notes
- Review `remotes.Remotes` implementation to understand selection algorithm and observation weighting impact.
- Trace call sites of `Conn.Close(success)` to verify consistent success semantics.
- Check whether newer gRPC versions in this vendored tree recommend `WithContextDialer` migration.

