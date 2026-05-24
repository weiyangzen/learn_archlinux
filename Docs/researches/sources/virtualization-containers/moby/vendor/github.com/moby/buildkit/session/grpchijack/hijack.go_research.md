# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/grpchijack/hijack.go

Source group: `group-033604-5326cbfed5ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/grpchijack/dial.go`

**Purpose**
- Adapts BuildKit’s gRPC `Control.Session` bidi stream into a `net.Conn`-like transport.
- Exposes a `session.Dialer` (`Dialer`) and a stream-backed connection implementation (`conn`).

**Important symbols / behavior**
- `Dialer(api controlapi.ControlClient) session.Dialer`
  - Lowercases outgoing metadata keys via `lowerHeaders`.
  - Injects metadata into outgoing context.
  - Calls `api.Session(ctx)` and wraps the returned stream with `streamToConn`.
  - Ignores `proto` argument.
- `stream` interface
  - Minimal abstraction over gRPC stream methods (`Context`, `SendMsg`, `RecvMsg`).
- `conn`
  - `Read`: receives `controlapi.BytesMessage`, supports partial-read carryover via `lastBuf`.
  - `Write`: sends bytes as `BytesMessage`.
  - `Close`: one-time shutdown; attempts `CloseSend` for client streams, then drains receive side to EOF.
  - Deadline methods are no-ops; addresses are dummy (`localhost`/`tcp`).
- `lowerHeaders`
  - Canonicalizes metadata keys to lowercase.

**Dependencies**
- BuildKit control API: `controlapi.ControlClient`, `controlapi.BytesMessage`.
- BuildKit session abstraction: `session.Dialer`.
- gRPC metadata/context and optional `grpc.ClientStream`.

**Integration role**
- Core bridge layer that lets session code treat gRPC stream transport as `net.Conn`, enabling existing conn-based session plumbing to run over gRPC.

**Risks / edge cases**
- `Close()` explicitly `return nil` at end, discarding named `err` from close/drain path.
- Drain path appends `c.buf` (`append(c.lastBuf, c.buf...)`) after `RecvMsg`; this may append buffer capacity contents rather than exact message length (`m.Data`), risking stale/extra bytes.
- Deadline methods are inert; callers expecting timeouts may block.
- `Dialer` ignores `proto`, which may surprise callers if protocol selection is expected.
- `streamToConn` close channel only closes on explicit `conn.Close`, not necessarily on remote termination unless caller reads/errors and closes.

**Study notes**
- Verify call sites rely only on read/write semantics and not real deadlines/addresses.
- Confirm whether the `Close()` error swallowing and drain-buffer append behavior are known upstream quirks vs latent bugs.
- Check how `closeCh` is consumed to ensure lifecycle is correctly observed.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/grpchijack/hijack.go`

**Purpose**
- Server-side helper to “hijack” a `Control.Session` stream into `net.Conn` plus metadata and close notification channel.

**Important symbols / behavior**
- `Hijack(stream controlapi.Control_SessionServer) (net.Conn, <-chan struct{}, map[string][]string)`
  - Reads incoming gRPC metadata from stream context.
  - Wraps stream with `streamToConn`.
  - Returns `(conn, closeCh, md)`.

**Dependencies**
- BuildKit control service server stream type.
- gRPC metadata extraction (`metadata.FromIncomingContext`).

**Integration role**
- Entry point for server/session handlers to switch from RPC framing to conn-style I/O while preserving request metadata.

**Risks / edge cases**
- Metadata extraction ignores boolean `ok`; missing metadata yields empty/nil map silently.
- Same connection caveats as `dial.go` apply (`Close` behavior, no-op deadlines, dummy addresses).

**Study notes**
- Check downstream consumers of returned metadata for required keys/casing assumptions.
- Confirm who owns calling `Close()` and observing `closeCh` in server lifecycle.

