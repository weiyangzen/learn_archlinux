# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/alts/internal/handshaker/handshaker.go

Source group: `group-034417-a622991ac94d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/alts/internal/handshaker/handshaker.go`

### Purpose
Implements gRPC ALTS handshake orchestration for client/server sides by proxying handshake messages between a peer `net.Conn` and the ALTS handshaker service (`HandshakerService.DoHandshake`). On success, it wraps the raw connection in an ALTS record-protected connection and returns ALTS auth info.

### Important symbols / configuration
- `frameLimit = 64 * 1024`: max read buffer/frame chunk for peer I/O during handshake.
- `rekeyRecordProtocolName = "ALTSRP_GCM_AES128_REKEY"`: only configured record protocol in this file.
- `keyLength` map: truncates returned key data to protocol-specific size (`44` bytes for rekey protocol).
- `altsRecordFuncs` + `init()`: registers record protocol constructor via `conn.RegisterProtocol`; panics on registration error.
- `clientHandshakes`, `serverHandshakes`: weighted semaphores capped by `envconfig.ALTSMaxConcurrentHandshakes`.
- `ClientHandshakerOptions`:
  - identity/target binding (`ClientIdentity`, `TargetName`, `TargetServiceAccounts`)
  - version negotiation (`RPCVersions`)
  - optional token forwarding (`BoundAccessToken`)
- `ServerHandshakerOptions`:
  - `RPCVersions` only.
- Core methods:
  - `NewClientHandshaker`, `NewServerHandshaker`
  - `ClientHandshake`, `ServerHandshake`
  - `doHandshake`, `processUntilDone`, `accessHandshakerService`
  - `Close`
  - `ResetConcurrentHandshakeSemaphoreForTesting`

### Dependencies
- External:
  - `google.golang.org/grpc` client stream to handshaker service.
  - `golang.org/x/sync/semaphore` for concurrency gating.
- Internal ALTS/gRPC packages:
  - `core` (`Side`, `PeerNotRespondingError`, handshaker interface)
  - `authinfo` (builds returned `credentials.AuthInfo`)
  - `conn` (ALTS record crypto + secure conn wrapper)
  - `altspb/altsgrpc` protobuf and service definitions
  - `envconfig` for handshake concurrency limit.

### Integration role
- Sits between transport credentials and ALTS metadata service.
- Consumes peer bytes, sends/receives handshake RPC messages, writes outbound frames to peer.
- Produces:
  - secured `net.Conn` (`conn.NewConn(...)`)
  - ALTS auth metadata (`authinfo.New(result)`).
- Used by ALTS credential flows in vendored gRPC stack; enforces bounded in-flight handshakes per side.

### Risks / edge cases
- `clientOpts` / `serverOpts` are dereferenced without nil checks in handshake paths; caller must provide non-nil option structs.
- Server path does an initial blocking `conn.Read` before first request; can stall if peer never sends.
- `processUntilDone` treats `io.EOF` as non-fatal read outcome and may continue based on state; behavior depends on peer/stream timing.
- `lastWriteTime` zero value means first `NetworkLatencyMs` can be large/epoch-based if no prior write occurred.
- Protocol/key assumptions are strict:
  - unknown `result.RecordProtocol` fails handshake
  - key slicing assumes sufficient key length from service.
- `init()` panic on protocol registration failure is process-fatal.
- Handshake stream closure only on `Close()`; lifecycle relies on caller discipline.

### Study notes
- Handshake is state-machine driven by `HandshakerResp`:
  - send start (`ClientStart`/`ServerStart`)
  - loop with `NextHandshakeMessageReq` until `resp.Result != nil`.
- Byte accounting defense:
  - validates `BytesConsumed <= len(input)` (`errOutOfBound`) on both server-start carryover and iterative next-step parsing.
- Extra-byte carry mechanism (`extra`) preserves unread bytes across handshaker parsing boundaries and seeds secure conn with leftovers.

