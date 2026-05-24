# Research: sources/virtualization-containers/containerd/vendor/github.com/gorilla/websocket/compression.go

Source group: `group-028886-d0689d35634a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/gorilla/websocket/.gitignore`
- Purpose: Excludes Go build artifacts, test artifacts, cgo-generated files, executables, and IDE metadata from version control.
- Important symbols/configuration: Patterns for `*.o`, `*.a`, `*.so`, `_obj`, `_test`, cgo temp files, `_testmain.go`, `*.exe`, `.idea/`, `*.iml`.
- Dependencies: Go toolchain output conventions, cgo naming conventions, JetBrains IDE files.
- Integration role: Repository hygiene for vendored Gorilla source; prevents local/generated noise in upstream maintenance contexts.
- Risks: If generated artifacts use unlisted names, they can still leak into commits.
- Study notes: Confirms this vendor copy mirrors upstream development-era ignore rules, not runtime behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/gorilla/websocket/AUTHORS`
- Purpose: Canonical copyright attribution list.
- Important symbols/configuration: Sorted contributor/legal entity entries.
- Dependencies: None at runtime.
- Integration role: Legal provenance for vendored package.
- Risks: Attribution drift if upstream adds contributors and vendor copy lags.
- Study notes: Useful for compliance audits; no functional impact.

### `sources/virtualization-containers/containerd/vendor/github.com/gorilla/websocket/LICENSE`
- Purpose: BSD-2-Clause-style license terms for Gorilla WebSocket.
- Important symbols/configuration: Redistribution conditions, warranty/liability disclaimer.
- Dependencies: None at runtime.
- Integration role: Governs legal use of vendored code in containerd tree.
- Risks: Compliance risk if binary/source redistributions omit required notice text.
- Study notes: Confirms permissive license compatibility for most OSS/commercial distributions.

### `sources/virtualization-containers/containerd/vendor/github.com/gorilla/websocket/README.md`
- Purpose: High-level package overview, status, install hint, and links to docs/examples/compliance tests.
- Important symbols/configuration: RFC6455 reference, API stability claim, Autobahn server-test compliance note.
- Dependencies: External docs/examples and Autobahn testsuite references.
- Integration role: Orientation entry point for maintainers reading vendored source.
- Risks: `go get` guidance and badges may be stale in vendored snapshots.
- Study notes: Good map for where to dive next (`client.go`, `server.go`, examples, pkg docs).

### `sources/virtualization-containers/containerd/vendor/github.com/gorilla/websocket/client.go`
- Purpose: WebSocket client dialing and HTTP upgrade handshake implementation.
- Important symbols/configuration:
  - `Dialer`: core client config (proxy, custom dial funcs, TLS, timeouts, buffers, subprotocols, compression, cookies).
  - `DialContext`: builds upgrade request, negotiates headers/extensions, validates `101` response.
  - `ErrBadHandshake`, `errMalformedURL`, `errInvalidCompression`.
  - `DefaultDialer`, `netDialFn`, `netDialFromURL`, `netDialWithTLSHandshake`, `doHandshake`.
- Dependencies: `net/http`, `httptrace`, `net/url`, `crypto/tls`, helper functions from `util.go`, proxy logic from `proxy.go`, connection constructor in `conn.go`, compression hooks in `compression.go`.
- Integration role: Client-side entrypoint used by consumers to establish RFC6455 connections over direct/proxy/TLS paths.
- Risks:
  - Header duplication checks are strict; caller-supplied conflicting headers fail hard.
  - ALPN mismatch risk when sharing `tls.Config` intended for `net/http` (explicitly surfaced in error text).
  - Compression negotiation only supports no-context-takeover; partial extension responses fail.
- Study notes: Trace hooks (`httptrace`) are deeply integrated, useful for debugging latency and TLS phases.

### `sources/virtualization-containers/containerd/vendor/github.com/gorilla/websocket/compression.go`
- Purpose: Per-message deflate implementation for no-context-takeover mode.
- Important symbols/configuration:
  - Compression level bounds/constants.
  - `compressNoContextTakeover`, `decompressNoContextTakeover`.
  - Shared pools: `flateWriterPools`, `flateReaderPool`.
  - `truncWriter` and wrappers validating/stripping deflate trailer semantics.
- Dependencies: `compress/flate`, `sync.Pool`, `io`, `strings`.
- Integration role: Plugged into `Conn` via function pointers after extension negotiation in client/server handshake paths.
- Risks:
  - Complexity around trailer truncation and pooled reader/writer lifecycle; misuse can surface internal errors.
  - Compression remains mode-limited (no context takeover), impacting interoperability/perf expectations.
- Study notes: The tail-byte handling is key RFC detail; read this with RFC7692 framing rules in mind.

### `sources/virtualization-containers/containerd/vendor/github.com/gorilla/websocket/conn.go`
- Purpose: Core WebSocket frame/message read-write engine and connection state machine.
- Important symbols/configuration:
  - `Conn` struct with concurrency controls (`mu` channel, write error lock, read state).
  - Frame constants, close/message type constants, `CloseError`, `ErrCloseSent`, `ErrReadLimit`.
  - Writers/readers: `NextWriter`, `WriteMessage`, `WriteControl`, `NextReader`, `ReadMessage`.
  - Control handlers: `SetCloseHandler`, `SetPingHandler`, `SetPongHandler`.
  - Limits/deadlines/compression toggles.
- Dependencies: `net.Conn`, `bufio`, masking helper (`mask.go`), compression hooks (`compression.go`), close-frame formatting.
- Integration role: Shared runtime for both upgraded server connections and dialed client connections.
- Risks:
  - One-reader/one-writer concurrency contract is strict; concurrent writes can panic.
  - Deadline/timeouts can permanently corrupt connection state for future ops.
  - Repeated reads after terminal error eventually panic (intentional misuse detection).
- Study notes: This is the critical file for correctness; map RFC6455 section 5 parsing flow directly to `advanceFrame()`.

### `sources/virtualization-containers/containerd/vendor/github.com/gorilla/websocket/doc.go`
- Purpose: Package-level behavioral contract and usage guidance.
- Important symbols/configuration: Concurrency rules, control-message processing requirements, origin policy defaults, buffer tuning guidance, compression caveats.
- Dependencies: Documentation-only, references `Conn`, `Dialer`, `Upgrader`.
- Integration role: Defines expected application usage patterns that prevent deadlocks/protocol errors.
- Risks: Ignoring read loop requirement leads to missed ping/close handling and stuck connections.
- Study notes: Treat as authoritative operational spec for app integration, not just examples.

### `sources/virtualization-containers/containerd/vendor/github.com/gorilla/websocket/join.go`
- Purpose: Utility to stream multiple WS messages as one continuous `io.Reader` with optional terminator between messages.
- Important symbols/configuration: `JoinMessages`, `joinReader`, `term` insertion via `io.MultiReader`.
- Dependencies: `Conn.NextReader`, `io`, `strings`.
- Integration role: Simplifies line/message-chunk consumption workflows without manual message loop glue.
- Risks: Not safe for concurrent `Read`; inherits connection read-path terminal errors.
- Study notes: Useful adapter when application protocol is delimiter-based across WS message boundaries.

### `sources/virtualization-containers/containerd/vendor/github.com/gorilla/websocket/json.go`
- Purpose: JSON convenience wrappers on top of text-message read/write APIs.
- Important symbols/configuration: `Conn.WriteJSON`, `Conn.ReadJSON`, deprecated package-level wrappers.
- Dependencies: `encoding/json`, `Conn.NextWriter`/`NextReader`.
- Integration role: Reduces boilerplate for structured message protocols.
- Risks: `ReadJSON` expects one JSON value per WS message; empty message maps to `io.ErrUnexpectedEOF`.
- Study notes: Deprecated free functions indicate migration to method-based usage.

### `sources/virtualization-containers/containerd/vendor/github.com/gorilla/websocket/mask.go`
- Purpose: Optimized frame masking/unmasking for non-App Engine builds.
- Important symbols/configuration: `maskBytes` with word-aligned XOR path using `unsafe`.
- Dependencies: `unsafe`, architecture word size.
- Integration role: Hot-path performance function used during client writes and server reads.
- Risks: `unsafe` pointer arithmetic has portability/maintenance sensitivity, though guarded by build tags.
- Study notes: Compare with `mask_safe.go` for correctness baseline.

### `sources/virtualization-containers/containerd/vendor/github.com/gorilla/websocket/mask_safe.go`
- Purpose: Safe fallback masking implementation for App Engine builds.
- Important symbols/configuration: Byte-by-byte `maskBytes`.
- Dependencies: Build tag `appengine`.
- Integration role: Ensures compatibility where `unsafe` optimizations are disallowed.
- Risks: Slower than optimized path; functional correctness prioritized.
- Study notes: Serves as readable reference implementation of masking semantics.

### `sources/virtualization-containers/containerd/vendor/github.com/gorilla/websocket/prepared.go`
- Purpose: Prepared/cached wire-frame representation for efficient repeated sends.
- Important symbols/configuration:
  - `PreparedMessage`, `prepareKey` (`isServer`, compression mode/level), `preparedFrame`.
  - `NewPreparedMessage`, lazy frame generation in `frame()`.
- Dependencies: `Conn.WriteMessage` internals, compression path, `sync.Once`, fake `prepareConn`.
- Integration role: Broadcast/perf optimization, especially for compressed fan-out scenarios.
- Risks:
  - Cache key multiplicity can grow with many compression settings/modes.
  - Uses internal framing behavior; changes in `Conn` framing logic affect prepared output semantics.
- Study notes: Clever reuse of normal write path via fake connection avoids duplicate framing logic.

### `sources/virtualization-containers/containerd/vendor/github.com/gorilla/websocket/proxy.go`
- Purpose: Proxy-aware dialing support, including HTTP CONNECT and non-HTTP proxy schemes.
- Important symbols/configuration:
  - `netDialerFunc` adapter.
  - `proxyFromURL` dispatch.
  - `httpProxyDialer.DialContext` with optional Basic `Proxy-Authorization`.
- Dependencies: `golang.org/x/net/proxy`, `net/http`, URL parsing, base64 encoding.
- Integration role: Used by `Dialer.netDialFn` to reach backend through enterprise/network proxy configurations.
- Risks:
  - CONNECT error propagation is reduced to status text.
  - Proxy credentials in URL require careful operational handling to avoid leakage.
- Study notes: Important for containerd environments with constrained egress and proxy mandates.

### `sources/virtualization-containers/containerd/vendor/github.com/gorilla/websocket/server.go`
- Purpose: HTTP-to-WebSocket upgrade server implementation and handshake validation.
- Important symbols/configuration:
  - `Upgrader` config (timeouts, buffers/pool, subprotocols, origin check, compression, custom error writer).
  - `Upgrade` handshake checks for method/headers/version/key/origin.
  - Subprotocol negotiation and PMCE negotiation.
  - Deprecated package-level `Upgrade`, helper `Subprotocols`, `IsWebSocketUpgrade`.
- Dependencies: `net/http` hijacking (`ResponseController.Hijack`), `conn.go`, `util.go`, compression hooks.
- Integration role: Primary server-side integration API used in HTTP handlers.
- Risks:
  - Misconfigured `CheckOrigin` can open CSRF-style cross-origin socket abuse.
  - Deprecated `Upgrade` defaults to permissive origin acceptance; legacy code may be unsafe.
  - Buffered pre-handshake data path (`brNetConn`) is rare and subtle.
- Study notes: Security posture hinges on origin policy and subprotocol validation strategy.

### `sources/virtualization-containers/containerd/vendor/github.com/gorilla/websocket/util.go`
- Purpose: Handshake cryptography and RFC-compliant token/header parsing helpers.
- Important symbols/configuration:
  - `computeAcceptKey`, `generateChallengeKey`, `isValidChallengeKey`.
  - Header/token parsers: `skipSpace`, `nextToken`, `nextTokenOrQuoted`, `tokenListContainsValue`, `parseExtensions`.
  - Case-folding comparator `equalASCIIFold`.
- Dependencies: `crypto/sha1`, `crypto/rand`, `encoding/base64`, `net/http`, string/UTF-8 utilities.
- Integration role: Shared foundational logic for both client and server handshake correctness.
- Risks:
  - Parser correctness is security-critical; malformed-header handling dictates handshake robustness.
  - Uses SHA-1 because RFC6455 mandates it for accept-key derivation (not a general crypto choice).
- Study notes: This file underpins protocol compliance; test coverage around header edge cases is especially important.

