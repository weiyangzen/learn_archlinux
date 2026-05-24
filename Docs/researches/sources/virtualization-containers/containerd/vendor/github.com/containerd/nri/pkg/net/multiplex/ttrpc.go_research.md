# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/net/multiplex/ttrpc.go

Source group: `group-028781-9928af26f0ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/net/multiplex/mux.go`

**Purpose**
- Implements a lightweight frame-based multiplexer (`Mux`) that carries multiple logical `net.Conn` channels (`ConnID`) over one trunk `net.Conn`.
- Provides compatibility helpers (`Dialer`, `Listen`) so code expecting dial/listen semantics can use multiplexed channels.

**Important symbols / configuration**
- `type Mux interface`: `Open`, `Close`, `Dialer`, `Listen`, `Trunk`, `Unblock`.
- `type ConnID uint32`; `reservedConnID=0`, `LowestConnID=1`.
- Options:
- `WithBlockedRead()`: reader goroutine waits on `blockC` until `Unblock`.
- `WithReadQueueLength(length int)`: per-connection inbound queue size (`readC`), default `readQueueLen=256`.
- Framing:
- Header is 8 bytes (`headerLen`): `[4-byte ConnID][4-byte payload length]` big-endian.
- Payload split by `maxPayloadSize = ttrpcMessageHeaderLength + ttrpcMessageLengthMax`.
- Concurrency/lifecycle:
- `writeLock` serializes trunk writes.
- `connLock` protects `conns` map.
- `doneC` closes mux-wide shutdown path.
- `errOnce` captures first terminal error; fallback `io.EOF`.

**Dependencies**
- Standard libs: `net`, `io`, `sync`, `encoding/binary`, `errors`, `syscall`, `time`.
- `github.com/containerd/ttrpc`: close-related error normalization and size constants (via sibling file constants).
- `github.com/containerd/nri/pkg/net` (`nrinet.NewConnListener`) for listener adaptation.

**Integration role**
- Core transport shim for NRI traffic multiplexing.
- Lets higher layers assign fixed logical channels by `ConnID` (e.g., plugin/runtime services) while using one underlying connection.

**Risks / edge cases**
- No open/close handshake per logical connection: both peers must pre-agree on `ConnID` usage.
- Incoming frame for unopened `ConnID` is silently dropped (not queued, no error).
- Queue overflow on any one logical connection triggers global mux shutdown (`failed to queue payload for reading`).
- `conn.Read` requires caller buffer capacity to hold full message; otherwise returns `syscall.ENOMEM` (non-`io.Reader`-typical behavior).
- `LocalAddr/RemoteAddr/SetDeadline*` are stubs (no deadlines/address metadata).
- Write error path only force-closes mux when `Write` returned `n != 0`; zero-byte write errors do not immediately close, potentially leaving inconsistent liveness expectations.

**Study notes**
- `conn.Read` is message-oriented, not stream-oriented: one frame per read.
- `conn.Close` only removes one logical channel; `mux.Close` terminates all channels + trunk.
- Reader starts immediately at mux creation but can be gated via `WithBlockedRead`/`Unblock` for startup ordering.

---

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/net/multiplex/ttrpc.go`

**Purpose**
- Defines shared multiplex constants for NRI+ttrpc channel IDs and ttrpc message size assumptions.

**Important symbols / configuration**
- `PluginServiceConn ConnID = 1`
- `RuntimeServiceConn ConnID = 2`
- `ttrpcMessageHeaderLength = 10`
- `ttrpcMessageLengthMax = 4 << 20` (4 MiB)

**Dependencies**
- No imports; consumed by `mux.go` for payload chunking limit.

**Integration role**
- Establishes stable logical channel mapping for two service classes and bounds payload chunking to ttrpc framing expectations.

**Risks / edge cases**
- Hardcoded channel IDs require both mux endpoints to use identical mapping.
- Size constants are compile-time fixed; mismatches with upstream ttrpc framing assumptions could cause fragmentation/compatibility issues if protocol limits change.

**Study notes**
- `maxPayloadSize` in `mux.go` includes both ttrpc header and max body, so mux frame chunk size aligns with expected ttrpc message envelope.

