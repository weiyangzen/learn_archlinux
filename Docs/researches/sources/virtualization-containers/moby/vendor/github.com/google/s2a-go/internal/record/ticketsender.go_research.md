# Research: sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/record/ticketsender.go

Source group: `group-033446-45946cb5f6bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/record/record.go`

**Purpose**
- Implements a TLS 1.3 record-layer `net.Conn` wrapper (`conn`) used by S2A transport credentials.
- Handles record framing/parsing, encrypt/decrypt via half-connections, alert handling, key updates, and buffering of fragmented/coalesced handshake data.

**Important symbols / configuration**
- TLS constants: `tlsRecordMaxPlaintextSize`, `tlsRecordHeaderSize`, `tlsTagSize`, `tlsRecordMaxSize`, `tlsMaxSessionTicketSize`, etc. enforce RFC 8446 sizing.
- Types/enums: `recordType` (`alert`, `handshake`, `applicationData`), `keyUpdateRequest`, `sessionTicketState`.
- Core struct: `conn` with `inConn`/`outConn` (`halfconn.S2AHalfConnection`), buffers (`unusedBuf`, `pendingApplicationData`, `handshakeBuf`, `outRecordsBuf`), and concurrency guards (`readMutex`, `writeMutex`).
- Constructor: `NewConn(*ConnParameters)` validates TLS1.3, creates half-connections, preallocates buffers, sets up `ticketSender` and `callComplete`.
- I/O path:
  - Read side: `Read` -> `readFullRecord` -> `splitAndValidateHeader` -> `Decrypt` -> `stripPaddingAndType` -> message handlers.
  - Write side: `Write` -> `writeTLSRecord` -> `buildRecord` -> `Conn.Write`.
- Handshake/key update: `handleHandshakeMessage`, `parseHandshakeMsg`, `handleKeyUpdateMsg`, `preConstructedKeyUpdateMsg`.

**Dependencies**
- Internal packages: `internal/record/internal/halfconn`, `internal/tokenmanager`.
- Protos: `commonpb` for ciphersuite/version/identity.
- Standard: `net`, `sync`, `encoding/binary`, `math`.
- Logging: `grpc/grpclog`.
- Uses `ticketSender` interface from sibling file for session ticket forwarding.

**Integration role**
- Sits between raw TCP and higher-level S2A-enabled client/server logic.
- Consumes handshake outputs (traffic secrets, sequences, ciphersuite, TLS version) from S2A handshaker and exposes secure `net.Conn` semantics.
- Coordinates post-handshake control messages (key update + session tickets).

**Risks / caveats**
- `Close()` only closes underlying connection; this file does not emit TLS `close_notify`.
- `Read` returns `(0, nil)` for handshake records after internal processing; callers must tolerate zero-byte successful reads.
- Partial-write accounting in `writeTLSRecord` estimates completed plaintext via `tlsRecordMaxSize` division; correctness depends on record-size assumptions.
- Strict behavior on unexpected interleaving (`application data` while fragmented handshake pending) can error hard.
- Alert handling supports `close_notify` plus generic error path; limited alert taxonomy.
- Session ticket processing relies on async sender/channel discipline (`callComplete`) and code outside shown snippet.

**Study notes**
- The implementation assumes TLS 1.3 outer record type always `application_data` and encodes true content type at plaintext tail, then strips zero padding backward.
- Buffering strategy is performance-oriented (preallocation + reuse) and avoids copies in parsing helpers.
- Handshake parsing uses TLS 24-bit length (`bigEndianInt24`), so fragmented post-handshake messages are first-class.
- Good follow-up files: code that appends/manages `sessionTickets`, transitions `ticketState`, and triggers `sendTicketsToS2A`.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/record/ticketsender.go`

**Purpose**
- Implements async delivery of TLS resumption tickets from record layer to S2A handshaker service over gRPC streaming.

**Important symbols / configuration**
- `sessionTimeout = 5s` for S2A session setup context.
- Interfaces:
  - `s2aTicketSender` (`sendTicketsToS2A`) for pluggable behavior/testing.
  - `ticketStream` (`Send`, `Recv`) abstraction over gRPC stream.
- `ticketSender` fields: `hsAddr`, `connectionID`, `localIdentity`, `tokenManager`, optional `ensureProcessSessionTickets` waitgroup.
- Main methods:
  - `sendTicketsToS2A`: async goroutine, dials S2A (`service.Dial`), opens `SetUpSession`, writes tickets, logs errors, signals/ closes `callComplete`.
  - `writeTicketsToStream`: sends `ResumptionTicketReq`, validates response status `codes.OK`.
  - `getAuthMechanisms`: token auth selection (`DefaultToken()` when no identity, otherwise `Token(localIdentity)`).

**Dependencies**
- S2A internals: `internal/handshaker/service`, `tokenmanager`.
- Protos: `commonpb`, `s2apb`.
- gRPC: `codes`, `grpclog`.
- Standard: `context`, `sync`, `time`, `fmt`.

**Integration role**
- Used by `record.conn` to offload collected session tickets to S2A for caching/processing, enabling TLS resumption workflows.
- Provides optional completion tracking via waitgroup for process shutdown coordination.

**Risks / caveats**
- Fire-and-forget goroutine only logs failures; caller does not receive typed error (only completion signal).
- `callComplete <- true` + `close(callComplete)` assumes single sender/single lifecycle; misuse could panic if reused.
- On auth token fetch failure, it silently proceeds with `nil` auth mechanisms (logged), potentially causing downstream auth rejection.
- Hardcoded 5s timeout may be tight in congested environments.
- `hsConn` close behavior is not explicit in this snippet (depends on stream/session and gRPC internals).

**Study notes**
- Design intentionally keeps production async while allowing synchronous fake sender in tests through interface substitution.
- Response validation checks only status code/details; no extra payload handling required for this RPC path.
- Useful to inspect call sites in `record` package for when ticket batches are flushed and how `callComplete` is awaited.

