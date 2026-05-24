# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/net/websocket/websocket.go

Source group: `group-029132-ceff539ac07b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/net/websocket/client.go`
- **Purpose**: Client-side connection entrypoints (`NewConfig`, `Dial`, `DialConfig`, `(*Config).DialContext`) and handshake bootstrap (`NewClient`).
- **Important symbols/config**:  
  - `DialError` wraps low-level errors with target `Config.Location`.  
  - `portMap` + `parseAuthority` normalize `ws`/`wss` default ports.  
  - `DialContext` validates `Location`/`Origin`, uses `Config.Dialer` (or default `net.Dialer`), and enforces context cancellation even if handshake blocks.
- **Dependencies**: `net/url`, `net`, `context`, `time`, `http`, plus internal `dialWithDialer`, `hybiClientHandshake`, `newHybiClientConn`.
- **Integration role**: Main public client API layer that bridges user config to TCP/TLS dial + HyBi/RFC6455 handshake.
- **Risks**:  
  - Handshake runs in a goroutine and mutates shared `err`/`ws` variables; practical behavior is guarded by channel sync, but structure is easy to misread/modify unsafely.  
  - Context timeout forces `SetDeadline(time.Now())`, which permanently alters conn deadlines until reset.
- **Study notes**: Focus on cancellation flow (`doneConnecting` + forced deadline) and how `DialError` preserves callsite context.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/net/websocket/dial.go`
- **Purpose**: Transport dial helper that selects plain TCP (`ws`) or TLS (`wss`) based on URL scheme.
- **Important symbols/config**: `dialWithDialer(ctx, *net.Dialer, *Config)`, `config.TlsConfig`, `ErrBadScheme`.
- **Dependencies**: `context`, `net`, `crypto/tls`, plus `parseAuthority` from client code.
- **Integration role**: Single choke point for network establishment before protocol handshake.
- **Risks**: Any unsupported scheme fails late here (`ErrBadScheme`); no proxy logic in this helper itself.
- **Study notes**: Verify how callers populate `Config.TlsConfig` and whether higher layers inject custom dialers/proxy behavior.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/net/websocket/hybi.go`
- **Purpose**: Core RFC6455/HyBi protocol mechanics: frame parsing/writing, masking rules, ping/pong/close handling, and client/server handshake validation.
- **Important symbols/config**:  
  - Constants for close codes and control-frame limits.  
  - `hybiFrameReader`/`hybiFrameWriter` + factory types.  
  - `hybiFrameHandler` enforces client-must-mask/server-must-not-mask and handles control frames.  
  - Handshake functions: `hybiClientHandshake`, `hybiServerHandshaker.ReadHandshake/AcceptHandshake`.  
  - Security primitives: `generateNonce`, `getNonceAccept`, GUID constant.
- **Dependencies**: `bufio`, `io`, `net/http`, `net/url`, `crypto/rand`, `crypto/sha1`, `encoding/base64`, `encoding/binary`, `strings`, `bytes`.
- **Integration role**: Protocol engine used by both client and server `Conn` construction (`newHybiConn`), including subprotocol negotiation and HTTP upgrade checks.
- **Risks**:  
  - `generateNonce` panics on RNG failure (rare but hard fail).  
  - Minimal extension support: any `Sec-WebSocket-Extensions` response is rejected (`ErrUnsupportedExtensions`).  
  - Frame writer ignores intermediate `Write` errors until `Flush`, so diagnostics can be coarse.
- **Study notes**: Track handshake header canonicalization differences (`Sec-Websocket-*` forms), control-frame path (`Ping`->`Pong`), and masking enforcement branch in `HandleFrame`.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/net/websocket/server.go`
- **Purpose**: HTTP server adapter for websocket upgrade and connection handoff to user handler.
- **Important symbols/config**:  
  - `newServerConn` orchestrates handshake read/validate/custom callback/accept.  
  - `Server` struct (`Config`, optional `Handshake`, `Handler`).  
  - `Handler` type with default origin-checking `ServeHTTP`.
- **Dependencies**: `net/http`, `bufio`, `io`, `fmt`, and HyBi handshaker implementations.
- **Integration role**: Binds protocol layer to `http.Handler`, using `http.Hijacker` to obtain raw socket and then running websocket lifecycle.
- **Risks**:  
  - `serveWebSocket` panics if `Hijack` fails; no graceful fallback.  
  - Default `Handler.ServeHTTP` rejects missing `Origin` (`null origin`), which can block non-browser clients unless custom handshake is supplied.
- **Study notes**: Understand the two entry styles: `websocket.Handler` (strict default origin policy) vs `websocket.Server` (customizable handshake/protocol selection).

### `sources/virtualization-containers/containerd/vendor/golang.org/x/net/websocket/websocket.go`
- **Purpose**: Public package surface: protocol constants/errors, `Config`, `Conn`, frame I/O semantics, deadlines, and generic codecs (`Message`, `JSON`).
- **Important symbols/config**:  
  - `Conn` embeds read/write mutexes (`rio`, `wio`) for concurrent safety.  
  - `MaxPayloadBytes` + `DefaultMaxPayloadBytes` cap codec receive size.  
  - `Codec.Send/Receive` abstraction, with built-ins `Message` (string/[]byte) and `JSON`.
- **Dependencies**: `bufio`, `net`, `net/http`, `net/url`, `crypto/tls`, `sync`, `time`, `io`, `encoding/json`, `errors`.
- **Integration role**: Central contract consumed by client/server setup files; hides frame internals behind `io.Reader/io.Writer` and codec APIs.
- **Risks**:  
  - `Codec.Receive` oversized-frame path returns `ErrFrameTooLarge` without draining full frame immediately; caller must invoke receive again to drain remainder.  
  - `Close` attempts close frame then raw close; close-frame write failure may obscure transport-close intent.  
  - Package is explicitly less featureful/less actively maintained than common alternatives.
- **Study notes**: Read `Conn.Read`/`Codec.Receive` state machine carefully (frame caching, control-frame skipping, oversize handling) to avoid subtle consumption bugs.

