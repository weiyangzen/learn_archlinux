# Research: sources/virtualization-containers/containerd/vendor/k8s.io/client-go/util/connrotation/connrotation.go

Source group: `group-029380-1dc6e8268942`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/k8s.io/client-go/util/connrotation/connrotation.go`

### Purpose
Implements a `net` dialer wrapper that tracks all opened connections and can force-close them (`CloseAll`).  
Primary use case: credential rotation for long-lived connections that cannot re-authenticate in-place.

### Important symbols / configuration
- `type DialFunc`: alias of `func(ctx, network, address) (net.Conn, error)`.
- `type Dialer`:
  - Fields: `dial DialFunc`, embedded `*ConnectionTracker`.
  - `Dial` and `DialContext` create tracked connections.
- `NewDialer`, `NewDialerWithTracker`:
  - Build dialer/tracker.
  - Comment says nil `dial` should fall back to `net.DialContext`.
- `type ConnectionTracker`:
  - `mu sync.Mutex`
  - `conns map[*closableConn]struct{}`
  - `Track(conn)` wraps and registers conn.
  - `CloseAll()` swaps map and closes all previously tracked connections.
- `type closableConn`:
  - Wraps `net.Conn`, with `onClose` callback.
  - `Close()` runs `onClose` asynchronously (`go c.onClose()`) then closes underlying conn.

### Dependencies
- Standard library only: `context`, `net`, `sync`.
- No external package dependencies in this file.

### Integration role
Sits between callers and underlying transport dialing to provide global connection lifecycle control.  
Likely consumed by higher-level client transports in `client-go`/containerd vendored Kubernetes code where forced reconnection is needed during auth/cert rotation.

### Risks / edge cases
- **Nil dial function risk**: implementation directly calls `d.dial(...)`; if `dial` is nil this panics. This conflicts with constructor comment claiming fallback to `net.DialContext`.
- `CloseAll()` intentionally does not block new connections from being created concurrently; comment documents this.
- `closableConn.Close()` executes deregistration in a goroutine, so tracker state may lag briefly after `Close()` returns.
- Double-close/remove behavior is effectively safe (map delete no-op).

### Study notes
- Map-swap in `CloseAll()` is a common pattern to minimize lock hold time while closing sockets.
- Wrapper-based tracking (`Track`) ensures cleanup happens on per-connection close without requiring caller discipline.
- Async `onClose` is a design tradeoff: lower close-path latency vs. weaker immediate consistency of tracker bookkeeping.

