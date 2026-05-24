# Research: sources/virtualization-containers/moby/vendor/golang.org/x/net/websocket/websocket.go

Source group: `group-034279-b57eabd3eb83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/websocket/client.go`

- **Purpose**: Client-side connection bootstrap for RFC6455 HyBi-13: config creation, TCP/TLS dial initiation, handshake orchestration, and context-aware cancellation.
- **Important symbols/config**:
  - `DialError`: wraps connection context (`*Config`) + underlying error.
  - `NewConfig(server, origin)`: validates/parses URLs, sets `Version=13`, initializes headers.
  - `Dial`, `DialConfig`, `(*Config).DialContext`: layered API from simple to context-aware.
  - `parseAuthority` + `portMap`: fills default ports for `ws`/`wss`.
- **Dependencies**:
  - Internal: `dialWithDialer` (from `dial.go`), `hybiClientHandshake`, `newHybiClientConn`.
  - Stdlib: `context`, `net`, `net/url`, `http`, buffered I/O.
- **Integration role**:
  - Entry point used by callers creating outbound websocket links.
  - Bridges transport dialing and protocol handshake.
  - Ensures failed handshakes close underlying sockets.
- **Risks / edge cases**:
  - `NewClient` can block; `DialContext` mitigates via goroutine + deadline-forced unblock.
  - Context cancellation sets a hard deadline on the underlying conn, which can affect in-flight operations.
  - Requires valid `Location` and `Origin`; otherwise returns wrapped protocol errors.
- **Study notes**:
  - `DialContext`’s deferred cleanup and `success` flag are key to avoiding leaks.
  - Cancellation handling is intentionally defensive around legacy blocking behavior.

---

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/websocket/dial.go`

- **Purpose**: Transport dial helper selecting plain TCP (`ws`) vs TLS (`wss`) based on URL scheme.
- **Important symbols/config**:
  - `dialWithDialer(ctx, dialer, config)`:
    - `ws` -> `dialer.DialContext("tcp", authority)`
    - `wss` -> `tls.Dialer` using `config.TlsConfig`
    - default -> `ErrBadScheme`
- **Dependencies**:
  - Stdlib: `net`, `context`, `crypto/tls`.
  - Internal: `parseAuthority`, `ErrBadScheme`.
- **Integration role**:
  - Shared low-level dial primitive called by client connect path before HTTP upgrade handshake.
- **Risks / edge cases**:
  - TLS behavior depends entirely on caller-provided `TlsConfig`.
  - Unknown schemes fail early (good guardrail).
- **Study notes**:
  - Keeps scheme branching isolated from handshake logic, simplifying testing and maintenance.

---

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/websocket/hybi.go`

- **Purpose**: Core HyBi-13 protocol implementation: frame parsing/writing, masking, ping/pong/close handling, and client/server HTTP upgrade handshake.
- **Important symbols/config**:
  - Framing:
    - `hybiFrameHeader`, `hybiFrameReader`, `hybiFrameWriter`.
    - `hybiFrameReaderFactory.NewFrameReader()` decodes FIN/RSV/opcode/length/mask.
    - `hybiFrameWriterFactory` applies masking for client-side writes.
  - Control handling:
    - `hybiFrameHandler.HandleFrame`: validates masking direction, handles continuation, ping->pong, close.
    - `WriteClose`, `WritePong`.
  - Handshake:
    - `hybiClientHandshake`: writes upgrade request, validates `101`, `Upgrade/Connection`, `Sec-WebSocket-Accept`, protocol negotiation.
    - `hybiServerHandshaker.ReadHandshake` / `AcceptHandshake`: server-side validation + response.
  - Crypto helpers: `generateMaskingKey`, `generateNonce`, `getNonceAccept`.
  - IPv6 zone handling: `removeZone`.
- **Dependencies**:
  - Stdlib: `bufio`, `io`, `net/http`, `net/url`, `crypto/rand`, `sha1`, `base64`, `binary`, `strings`.
  - Internal: shared constants/errors/types (`Config`, frame opcodes, protocol errors).
- **Integration role**:
  - Implements protocol engine used by both client and server `Conn`.
  - Supplies `newHybiConn` which wires factories/handlers into `Conn`.
- **Risks / edge cases**:
  - Uses SHA-1 for handshake per RFC6455 requirement (not a bug, but security-context-sensitive).
  - `generateNonce` panics on RNG failure.
  - Frame parsing must tolerate fragmented/control frames; mistakes here can desync stream.
  - Extension negotiation is explicitly unsupported (`ErrUnsupportedExtensions`).
- **Study notes**:
  - Masking-direction enforcement is central RFC compliance (client must mask, server must not).
  - Continuation frame handling relies on `payloadType` state in handler.

---

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/websocket/server.go`

- **Purpose**: HTTP server adapter for websocket upgrades and connection handoff to user handler.
- **Important symbols/config**:
  - `newServerConn`: orchestrates handshake read/validate/accept and error HTTP responses.
  - `Server` struct: embeds `Config`, optional `Handshake` hook, and `Handler`.
  - `Handler` type with default `ServeHTTP` using `checkOrigin`.
  - `checkOrigin`: rejects missing origin (`null origin`) by default behavior.
- **Dependencies**:
  - Internal: `hybiServerHandshaker`, `Origin`, `Config`, `Conn`.
  - Stdlib: `net/http`, `bufio`, `io`, `fmt`.
- **Integration role**:
  - Entry point for inbound websocket requests in HTTP servers.
  - Uses `http.Hijacker` to take over TCP stream and then runs websocket protocol logic.
- **Risks / edge cases**:
  - `serveWebSocket` panics if `Hijack` fails.
  - Default `Handler` path is strict about Origin; non-browser clients need custom handshake.
  - On handshake errors, connection is closed after writing status/error body.
- **Study notes**:
  - `Server.Handshake` is the extensibility point for auth/origin/subprotocol selection.
  - Version mismatch path advertises `Sec-WebSocket-Version: 13`.

---

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/websocket/websocket.go`

- **Purpose**: Public API and shared core types for websocket connections, framing interfaces, errors, and codecs (`Message`, `JSON`).
- **Important symbols/config**:
  - Constants: protocol versions/opcodes; `DefaultMaxPayloadBytes=32MB`.
  - `Config`: endpoint/origin/subprotocols/version/TLS/headers/custom dialer.
  - `Conn`:
    - concurrency-safe read/write via `rio`/`wio` mutexes,
    - frame factories + handler composition,
    - deadline pass-through when underlying `rwc` is `net.Conn`.
  - `Conn.Read`/`Write`/`Close`: frame-oriented I/O + close frame emission.
  - `Codec` with `Send`/`Receive`; built-ins:
    - `Message` (string/[]byte),
    - `JSON` (text-frame JSON marshal/unmarshal).
  - `ErrFrameTooLarge`: enforced in `Codec.Receive` via `MaxPayloadBytes`.
- **Dependencies**:
  - Stdlib: buffering, networking, HTTP, TLS, JSON, sync, time, errors.
  - Internal: HyBi reader type assertion in `Codec.Receive` for length check.
- **Integration role**:
  - Central abstraction consumed by both client and server modules.
  - Provides high-level message APIs over lower-level frame engine.
- **Risks / edge cases**:
  - `Codec.Receive` stores oversized frame reader to drain on next call; caller must continue reading to recover stream state.
  - Payload limit check relies on HyBi frame type assertion.
  - `Close` returns first close-frame error over transport-close error.
- **Study notes**:
  - This package is functional but explicitly less feature-rich/maintained than popular alternatives (as noted in file header).
  - Good file to start for API surface, then trace into `hybi.go` for protocol details.

