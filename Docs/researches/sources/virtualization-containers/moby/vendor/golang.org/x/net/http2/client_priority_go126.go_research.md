# Research: sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/client_priority_go126.go

Source group: `group-034267-23ba21a4c305`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/.gitignore`
- **Purpose:** Ignore editor backup files (`*~`) and built helper binary (`h2i/h2i`) in vendored `http2`.
- **Important symbols/config:** Two ignore patterns only.
- **Dependencies:** Git behavior only.
- **Integration role:** Prevents accidental dirty vendor tree from local artifacts.
- **Risks:** Minimal; could hide unintended `*~` diagnostics.
- **Study notes:** Confirms this subtree is maintained upstream-style, including dev tooling artifacts.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/README.md`
- **Purpose:** Defines source-of-truth and dual-implementation strategy for `x/net/http2`.
- **Important symbols/config:** Go-version split at **Go 1.27**; build tag `http2legacy` forces legacy implementation.
- **Dependencies:** Relies on stdlib `net/http/internal/http2` for wrapping path.
- **Integration role:** Critical for understanding why files are build-tagged and duplicated.
- **Risks:** Behavior drift across Go versions; debugging differences if `http2legacy` is toggled.
- **Study notes:** Treat vendored package as compatibility layer, not always primary implementation.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/ascii.go`
- **Purpose:** Safe ASCII-only helpers for protocol-critical comparisons/normalization.
- **Important symbols/config:** `asciiEqualFold`, `lower`, `isASCIIPrint`, `asciiToLower`.
- **Dependencies:** `strings.ToLower` used only after ASCII-printable gate.
- **Integration role:** Prevents Unicode edge-case bugs in header/protocol parsing.
- **Risks:** `asciiToLower` accepts printable ASCII only; non-printable or non-ASCII silently rejected via `ok=false`.
- **Study notes:** Security hardening pattern: validate byte domain before string ops.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/ciphers.go`
- **Purpose:** Enumerates TLS cipher IDs and marks HTTP/2-prohibited ciphers.
- **Important symbols/config:** Large cipher constants table; `isBadCipher(cipher uint16) bool` implements RFC7540 Appendix A blacklist.
- **Dependencies:** Used with TLS negotiated suite (`tls.ConnectionState.CipherSuite`).
- **Integration role:** Enforces HTTP/2 security posture unless overridden by config.
- **Risks:** Static list maintenance burden; stale mapping could misclassify future suites.
- **Study notes:** Security decisions are policy-driven here; check `PermitProhibitedCipherSuites` path in server config.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/client_conn_pool.go`
- **Purpose:** Client-side HTTP/2 connection pooling, dial de-duplication, and connection lifecycle management.
- **Important symbols/config:** `clientConnPool`, `dialCall`, `addConnCall`, `GetClientConn`, `addConnIfNeeded`, `MarkDead`, `closeIdleConnections`, `shouldRetryDial`.
- **Dependencies:** `Transport`, `ClientConn`, `net/http` request context, `net.Conn`.
- **Integration role:** Core transport scalability: reuse, coalescing dials, and coordinating with HTTP/1 transport-created conns.
- **Risks:** Concurrency complexity and race windows (`closeIdleConnections` TODO notes), possible subtle retry semantics around canceled contexts.
- **Study notes:** Key design pattern: lock-guarded maps + in-flight call structs with `done` channels.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/client_priority_go126.go`
- **Purpose:** Pre-Go1.27 compatibility shim for client-priority behavior.
- **Important symbols/config:** Build tag `!go1.27`; `clientPriorityDisabled` always returns `true`.
- **Dependencies:** `http.Server` type only for signature.
- **Integration role:** Preserves historical round-robin scheduler behavior on older Go versions.
- **Risks:** Feature mismatch versus newer RFC9218 priority semantics.
- **Study notes:** Transitional file, explicitly marked removable once minimum Go is 1.27.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/client_priority_go127.go`
- **Purpose:** Go1.27+ binding to stdlib server flag.
- **Important symbols/config:** Build tag `go1.27`; returns `s.DisableClientPriority`.
- **Dependencies:** `http.Server.DisableClientPriority` field availability.
- **Integration role:** Enables runtime switch between priority models on new Go.
- **Risks:** Behavior depends on server config defaults in calling code.
- **Study notes:** Paired with go126 file; together form version-gated feature toggle.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/clientconn.go`
- **Purpose:** Exported `ClientConn` method wrappers delegating to internal implementations.
- **Important symbols/config:** `RoundTrip`, `SetDoNotReuse`, `CanTakeNewRequest`, `ReserveNewRequest`, `State`, `Shutdown`, `Close`, `Ping`.
- **Dependencies:** Internal methods (`cc.roundTrip`, etc.), `context`, `net/http`.
- **Integration role:** API surface continuity while internals may differ by build target.
- **Risks:** Thin wrapper layer; risk is mostly semantic drift if delegated methods change.
- **Study notes:** This is façade code, useful as public contract map.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/config.go`
- **Purpose:** Merges and normalizes HTTP/2 config from `http.Server`/`http.Transport` and package-specific structs.
- **Important symbols/config:** `http2Config`, `configFromServer`, `configFromTransport`, `fillNetHTTPConfig`, `setConfigDefaults`, `adjustHTTP1MaxHeaderSize`.
- **Dependencies:** `http.HTTP2Config` (Go 1.24+), package constants (`minMaxFrameSize`, flow defaults).
- **Integration role:** Central policy for precedence and fallback defaults.
- **Risks:** Duplicate assignment (`MaxConcurrentStreams` appears twice in merge), version-specific fields, clipping vs defaulting differences.
- **Study notes:** Precedence order is explicitly documented and should guide debugging unexpected runtime values.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/config_go125.go`
- **Purpose:** Backward-compat adapter for Go versions without `StrictMaxConcurrentRequests`.
- **Important symbols/config:** Build tag `!go1.26`; always returns `false`.
- **Dependencies:** `http.HTTP2Config` type.
- **Integration role:** Keeps unified merge logic compiling across Go versions.
- **Risks:** Silent feature disable on older compilers.
- **Study notes:** Version shims like this are common across this package.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/config_go126.go`
- **Purpose:** Go1.26+ accessor for strict concurrent request behavior.
- **Important symbols/config:** Build tag `go1.26`; returns `h2.StrictMaxConcurrentRequests`.
- **Dependencies:** Field existence in `http.HTTP2Config`.
- **Integration role:** Completes version split started in `config_go125.go`.
- **Risks:** None beyond config misuse.
- **Study notes:** Confirms strict mode is a transport-side option merged into package config.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/databuffer.go`
- **Purpose:** Chunked, pooled in-memory buffer for stream DATA frame bodies.
- **Important symbols/config:** `dataChunkPools`, `dataBuffer`, `Read`, `Write`, `lastChunkOrAlloc`, `expected`.
- **Dependencies:** `sync.Pool`, fixed chunk classes 1–16 KiB.
- **Integration role:** Reduces allocations/GC pressure for request-body buffering while honoring flow-control memory constraints.
- **Risks:** Pool misuse panic on unexpected chunk length; read-from-empty returns sentinel error instead of EOF.
- **Study notes:** Memory model favors bounded per-connection overhead over contiguous buffering.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/errors.go`
- **Purpose:** Defines HTTP/2 protocol error taxonomy and rendering.
- **Important symbols/config:** `ErrCode` constants, `ConnectionError`, `StreamError`, `connError`, header/pseudo-header error types, `errFromPeer`.
- **Dependencies:** `fmt`, `errors`.
- **Integration role:** Shared error language between parser, transport, and server state machines.
- **Risks:** Mixed internal/public error types can confuse callers if not normalized.
- **Study notes:** `connError` carries private reason for `Framer.ErrorDetail`; important for diagnostics.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/flow.go`
- **Purpose:** Implements inbound/outbound flow-control accounting.
- **Important symbols/config:** `inflow`, `outflow`, `inflowMinRefresh`, `takeInflows`, overflow checks (2^31-1).
- **Dependencies:** Pure arithmetic/state logic.
- **Integration role:** Fundamental correctness for RFC7540 window updates and data pacing.
- **Risks:** Panics on invalid internal updates (`negative update`, overtake), so caller invariants are critical.
- **Study notes:** Inbound update coalescing threshold balances protocol chatter vs responsiveness.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/frame.go`
- **Purpose:** HTTP/2 frame codec: parse, validate, serialize, and optional meta-header decoding.
- **Important symbols/config:** `FrameType`, `Flags`, `FrameHeader`, `Framer`, per-frame structs/parsers, `ReadFrame*`, `Write*` methods, `MetaHeadersFrame`, RFC9218 priority parsing.
- **Dependencies:** `hpack`, `httpguts`, `httpsfv`, `encoding/binary`, pooled buffers.
- **Integration role:** Core wire protocol boundary used by both client and server engines.
- **Risks:** High complexity around frame order, stream validity, padding, and header truncation; invalid frame memory ownership after next read can cause misuse bugs.
- **Study notes:** `AllowIllegalReads/Writes` is test-conformance tooling; not for production paths.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/gotrack.go`
- **Purpose:** Debug-only goroutine affinity checks for invariants.
- **Important symbols/config:** `DebugGoroutines` env gate, `goroutineLock`, `newGoroutineLock`, `check/checkNotOn`, `curGoroutineID`.
- **Dependencies:** `runtime.Stack` parsing, `atomic.Bool` test control.
- **Integration role:** Detects accidental cross-goroutine access to serve-loop-owned state.
- **Risks:** Debug overhead; depends on goroutine stack header format assumptions.
- **Study notes:** Includes explicit race-detector workaround path for flaky tests (#66519 comment).

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/http2.go`
- **Purpose:** Package-level constants, shared utilities, environment flags, protocol enums/settings, and helper types.
- **Important symbols/config:** `ClientPreface`, `NextProtoTLS`, `SettingID/Setting`, `validWireHeaderFieldName`, `bufferedWriter`/timeouts, `httpError`, stream states.
- **Dependencies:** `net/http`, `crypto/tls`, `httpguts`, bufio/sync pools.
- **Integration role:** Common foundation used across frame, transport, and server implementations.
- **Risks:** Env-driven debug behavior (`GODEBUG`) can alter logging and extended CONNECT policy; timeout write loop relies on deadline semantics.
- **Study notes:** Extended CONNECT default-disabled (`http2xconnect` opt-in) is notable interoperability knob.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/pipe.go`
- **Purpose:** Thread-safe buffered pipe abstraction with close/break semantics for body streaming.
- **Important symbols/config:** `pipe`, `pipeBuffer`, `CloseWithError`, `BreakWithError`, `Done`, `Err`, `setBuffer`.
- **Dependencies:** `sync.Cond`, generic `io.Reader/io.Writer`.
- **Integration role:** Connects frame ingestion to handler `Request.Body` reads with controlled shutdown behavior.
- **Risks:** Write before `setBuffer` returns explicit error; nil-error close panics by design.
- **Study notes:** Distinguishes graceful EOF-after-buffer (`CloseWithError`) vs immediate abort (`BreakWithError`).

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/server.go`
- **Purpose:** Full legacy HTTP/2 server engine: connection lifecycle, frame loops, stream state machine, flow control, scheduling, handlers, push, timeouts.
- **Important symbols/config:** `serverConn`, `configureServer`, `serve`, `processFrame*`, `newStream`, `writeFrame` pipeline, request/response body plumbing, push support, graceful GOAWAY logic, error counting.
- **Dependencies:** `net/http`, `tls`, `hpack`, `httpcommon`, flow/frame subsystems, goroutine tracking.
- **Integration role:** Primary pre-Go1.27 (or `http2legacy`) server implementation backing `ConfigureServer` and `ServeConn`.
- **Risks:** Very high concurrency/state complexity; queue limits (`maxQueuedControlFrames`) and many protocol corner cases; subtle interaction with HTTP/1 integration and deadlines.
- **Study notes:** Read with three ownership domains in mind: serve loop-owned state, read goroutine, handler goroutines.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/server_common.go`
- **Purpose:** Public server API surface and shared option plumbing.
- **Important symbols/config:** `ConfigureServer`, `Server` config struct, `ServeConnOpts`, `ServeConn`, context/base-config/handler resolution helpers.
- **Dependencies:** `net/http`, `context`, `net`, `time`.
- **Integration role:** Stable entrypoint used by callers; delegates internals to build-specific `serveConn/configureServer`.
- **Risks:** `Server` contains mutable internal `state` pointer; lifecycle assumptions (configure before serving).
- **Study notes:** Good map of tunables and their intended semantics before diving into implementation files.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/server_wrap.go`
- **Purpose:** Go1.27+ wrapping implementation that routes through stdlib `net/http` HTTP/2 internals.
- **Important symbols/config:** Build tag `go1.27 && !http2legacy`; alternate `serverInternalState`, `configureServer`, `serverConfig` shim, wrapped `serveConn`, placeholder deprecated `FrameWriteRequest`.
- **Dependencies:** `http.Server.Serve` hook-style integration, `http.HTTP2Config`.
- **Integration role:** Reimplements external API by delegating behavior to stdlib source-of-truth.
- **Risks:** Panic-based compatibility checks (`net/http does not support this version of x/net/http2`); differs from legacy internal-state behavior.
- **Study notes:** Key to understanding post-1.27 architecture shift and why many legacy internal symbols are stubbed/deprecated here.

