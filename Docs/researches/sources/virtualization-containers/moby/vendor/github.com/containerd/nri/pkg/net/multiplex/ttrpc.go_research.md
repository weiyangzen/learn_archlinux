# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/net/multiplex/ttrpc.go

Source group: `group-033229-7990d9cce118`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/net/multiplex/mux.go`

**Purpose**
Implements an in-process stream multiplexer (`Mux`) that carries multiple logical `net.Conn` channels over one trunk `net.Conn`, using framed messages `(ConnID, payloadLen, payload)`.

**Important symbols / configuration**
- `type Mux interface`: `Open`, `Close`, `Dialer`, `Listen`, `Trunk`, `Unblock`.
- `type ConnID uint32` with `reservedConnID=0`, usable IDs start at `LowestConnID=1`.
- Options:
  - `WithBlockedRead()`: delays reader start until `Unblock()`.
  - `WithReadQueueLength(length int)`: per-connection inbound queue capacity.
- Framing constants:
  - `headerLen=8` (4 bytes ID + 4 bytes length).
  - `maxPayloadSize = ttrpcMessageHeaderLength + ttrpcMessageLengthMax` (chunking upper bound per frame).
- `mux.write(...)`: serializes writes with `writeLock`, splits large payloads into multiple frames.
- `mux.reader()`: background demux loop, dispatches payloads to `conn.readC`.
- `conn.Read`: message-oriented read (one full frame at a time), returns `syscall.ENOMEM` if caller buffer is too small.
- `conn.Write`: forwards to `mux.write`.
- `conn.Close`: removes from mux map and closes `doneC`.

**Dependencies**
- Stdlib: `net`, `io`, `encoding/binary`, `sync`, `errors`, `syscall`, `time`, `fmt`.
- External:
  - `github.com/containerd/ttrpc` (error normalization + size constants linkage).
  - `github.com/containerd/nri/pkg/net` (`nrinet.NewConnListener` for listener adaptation).

**Integration role**
- Adapter layer for NRI/containerd communication patterns where components expect dial/listen semantics but transport is a single underlying connection.
- `Dialer(ConnID)` and `Listen(ConnID)` allow plugging logical channels into libraries expecting `net.Dial`/`net.Listener`.

**Risks / caveats**
- No open/close handshake across peers: both ends must coordinate `ConnID` usage out-of-band.
- Backpressure model is strict: if any `readC` queue fills, mux records error and closes entire trunk/all channels.
- `Read` is datagram/message-like, not byte-stream-like; callers must provide sufficiently large buffers or get `ENOMEM`.
- Deadline/address methods are stubs (`nil`/no-op), so code relying on real `net.Conn` deadline behavior may misbehave.
- Payload size from header is trusted for allocation; malformed or hostile peer can force large allocations repeatedly.
- `write` treats partial header/payload writes as fatal only when `n != 0`; unusual partial-write edge cases depend on `net.Conn` behavior.

**Study notes**
- This is a framed-message mux, not a transparent stream mux.
- Error propagation is centralized (`setError` + `error()` defaulting to EOF), then surfaced via per-conn reads/writes.
- `WithBlockedRead` is useful for startup ordering to avoid consuming frames before all logical channels are ready.

---

### `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/net/multiplex/ttrpc.go`

**Purpose**
Defines mux channel IDs for NRI service separation and ttrpc-related size constants used by `mux.go`.

**Important symbols / configuration**
- `PluginServiceConn ConnID = 1`
- `RuntimeServiceConn ConnID = 2`
- `ttrpcMessageHeaderLength = 10`
- `ttrpcMessageLengthMax = 4 << 20` (4 MiB)

**Dependencies**
- No imports; consumed by other files in `multiplex` package.

**Integration role**
- Provides shared, stable `ConnID` assignments so both ends map service traffic consistently.
- Size constants feed `maxPayloadSize` in mux framing logic to align chunking with ttrpc message constraints.

**Risks / caveats**
- `ConnID` values are protocol-level contract; mismatches across components break routing silently.
- If upstream ttrpc limits change but constants drift, frame chunking behavior may become suboptimal or incompatible.

**Study notes**
- These constants are a thin compatibility bridge: service routing IDs + transport sizing assumptions used by the mux writer.

