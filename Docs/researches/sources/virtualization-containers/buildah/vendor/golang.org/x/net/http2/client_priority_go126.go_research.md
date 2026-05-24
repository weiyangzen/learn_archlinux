# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/client_priority_go126.go

Source group: `group-028092-6608445df7fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/.gitignore`
- **Purpose:** Ignore editor backup files (`*~`) and built helper binary (`h2i/h2i`) in this vendored module subtree.
- **Important symbols/config:** N/A (repo hygiene only).
- **Dependencies:** Git ignore mechanics only.
- **Integration role:** Prevents noisy/unintended vendor diffs during local development.
- **Risks:** If `h2i` build output path changes, new artifacts may leak into commits.
- **Study notes:** Confirms this vendor tree may be used for local tooling/tests, not just static source import.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/ascii.go`
- **Purpose:** Safe ASCII-only string helpers for HTTP/2 protocol fields (which are spec’d in ASCII, not Unicode).
- **Important symbols/config:** `asciiEqualFold`, `lower`, `isASCIIPrint`, `asciiToLower`.
- **Dependencies:** `strings.ToLower` is used only after ASCII-printability check.
- **Integration role:** Shared guardrails for header/name comparisons and normalization, avoiding Unicode edge cases in protocol handling.
- **Risks:** Callers must choose these helpers over generic Unicode-aware APIs for protocol-critical paths.
- **Study notes:** `asciiToLower` returns `(string, ok)` to force explicit validity handling.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/ciphers.go`
- **Purpose:** Defines TLS cipher suite IDs and a blacklist check (`isBadCipher`) per HTTP/2 security requirements.
- **Important symbols/config:** Huge constant table of `cipher_TLS_*`; `isBadCipher(cipher uint16) bool`.
- **Dependencies:** Used with TLS connection state (`CipherSuite`) during server/client policy enforcement.
- **Integration role:** Enforces RFC7540 Appendix A-style rejection of weak/prohibited suites (unless explicitly allowed by config elsewhere).
- **Risks:** Static list can age; if not updated with spec/implementation changes, behavior may drift from current best practice.
- **Study notes:** Centralized blacklist logic makes policy auditable but maintenance-heavy due to long switch list.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/client_conn_pool.go`
- **Purpose:** HTTP/2 client connection pooling, reservation, dial coalescing, and lifecycle cleanup.
- **Important symbols/config:** `ClientConnPool` interface; `clientConnPool` maps (`conns`, `dialing`, `keys`, `addConnCalls`); `GetClientConn`, `MarkDead`, `closeIdleConnections`, `shouldRetryDial`.
- **Dependencies:** `Transport`, `ClientConn`, `net/http` request context, `net.Conn`, sync primitives.
- **Integration role:** Core reuse/de-dup path for outbound HTTP/2 connections, including integration with HTTP/1 transport-created TLS conns via `addConnIfNeeded`.
- **Risks:** Concurrency correctness is critical; TODO notes highlight race windows (e.g., close-idle vs newly added conn).
- **Study notes:** `shouldRetryDial` carefully retries only context-cancel/deadline failures caused by *another* request’s dial context.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/client_priority_go126.go`
- **Purpose:** Pre-Go1.27 compatibility shim for client-priority behavior selection.
- **Important symbols/config:** Build tag `!go1.27`; `clientPriorityDisabled(*http.Server) bool` always returns `true`.
- **Dependencies:** `net/http` type only.
- **Integration role:** Forces legacy round-robin write scheduler behavior on older Go toolchains.
- **Risks:** Behavioral divergence across Go versions; intended temporary file.
- **Study notes:** Explicit migration bridge for RFC 9218 adoption timing.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/client_priority_go127.go`
- **Purpose:** Go1.27+ implementation of client-priority toggle.
- **Important symbols/config:** Build tag `go1.27`; returns `s.DisableClientPriority`.
- **Dependencies:** `net/http.Server` new field availability in Go 1.27.
- **Integration role:** Allows runtime/server config to decide between priority behaviors.
- **Risks:** Depends on stdlib field semantics; cross-version behavior must remain consistent with the compatibility file.
- **Study notes:** Minimal shim pattern for API surface evolution in `net/http`.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/config.go`
- **Purpose:** Merge and normalize HTTP/2 config from `http2.Server/Transport` and `net/http.HTTP2Config`.
- **Important symbols/config:** `http2Config` struct; `configFromServer`, `configFromTransport`, `fillNetHTTPConfig`, `setConfigDefaults`, `adjustHTTP1MaxHeaderSize`.
- **Dependencies:** `net/http.HTTP2Config` (Go 1.24+), package defaults/constants, `time`, `math`.
- **Integration role:** Single source of effective runtime settings for framing, flow control, ping/write timeouts, header table sizes, cipher policy, and error counting hook.
- **Risks:** Subtle precedence/range handling bugs can alter wire behavior; one duplicated `MaxConcurrentStreams` assignment exists (benign but noisy).
- **Study notes:** Transport path clips `MaxReadFrameSize` before defaults, unlike most fields that fallback on out-of-range.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/config_go125.go`
- **Purpose:** Backward-compat gate for strict concurrency config before Go1.26.
- **Important symbols/config:** Build tag `!go1.26`; `http2ConfigStrictMaxConcurrentRequests` always `false`.
- **Dependencies:** `http.HTTP2Config`.
- **Integration role:** Prevents reading a field unavailable in older stdlib.
- **Risks:** Feature silently unavailable pre-Go1.26 by design.
- **Study notes:** Standard version-split accessor pattern.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/config_go126.go`
- **Purpose:** Go1.26+ accessor for strict max concurrent request behavior.
- **Important symbols/config:** Build tag `go1.26`; returns `h2.StrictMaxConcurrentRequests`.
- **Dependencies:** `http.HTTP2Config` new field.
- **Integration role:** Enables stricter request concurrency semantics when supported by runtime.
- **Risks:** None beyond expected version-differentiated behavior.
- **Study notes:** Pairs with `config_go125.go` to keep same call site across versions.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/databuffer.go`
- **Purpose:** Chunked pooled buffer for stream DATA payloads to reduce GC pressure.
- **Important symbols/config:** `dataChunkPools`; `dataBuffer` (`chunks`, `r`, `w`, `size`, `expected`); `Read`, `Write`, `lastChunkOrAlloc`.
- **Dependencies:** `sync.Pool`, fixed chunk sizes (1K..16K), internal flow/body pipe usage.
- **Integration role:** Request-body buffering behind `pipe` for inbound DATA frames in server/client stream handling.
- **Risks:** Panics on unexpected chunk len in `putDataBufferChunk`; assumes disciplined internal use.
- **Study notes:** `expected` guides allocation sizing to reduce repeated realloc/chunk churn for known content lengths.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/errors.go`
- **Purpose:** Canonical HTTP/2 error code types and structured error wrappers.
- **Important symbols/config:** `ErrCode` constants + `errCodeName`; `ConnectionError`; `StreamError` (`Cause`, `errFromPeer` sentinel); `connError`; header/pseudo-header error types.
- **Dependencies:** Formatting/errors packages; used across parser, transport, and server control flow.
- **Integration role:** Encodes protocol error semantics for GOAWAY/RST decisions and diagnostics (`ErrorDetail` paths in framer).
- **Risks:** Misclassification between connection/stream errors affects blast radius (single stream vs full connection).
- **Study notes:** `stringToken` provides metric-friendly stable tokens.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/flow.go`
- **Purpose:** Implements HTTP/2 flow-control accounting for inbound (`inflow`) and outbound (`outflow`) windows.
- **Important symbols/config:** `inflowMinRefresh`; `inflow.add/take`; `takeInflows`; `outflow.available/take/add`.
- **Dependencies:** RFC 7540 window limits (`2^31-1`), stream + connection dual-window model.
- **Integration role:** Central safety and throughput governor for DATA receive/send paths.
- **Risks:** Overflow or incorrect window math can deadlock streams or trigger protocol errors; code uses panics for impossible internal states.
- **Study notes:** `inflow.add` batches WINDOW_UPDATE to reduce frame chatter unless threshold/doubling conditions hit.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/frame.go`
- **Purpose:** Low-level HTTP/2 frame model, parsing, validation, encoding, and framer I/O.
- **Important symbols/config:** `FrameType`, `Flags`, `FrameHeader`, `Framer`; parse/write for DATA/HEADERS/SETTINGS/PING/GOAWAY/WINDOW_UPDATE/etc; `MetaHeadersFrame` HPACK decode path; RFC 9218 priority parsing.
- **Dependencies:** `hpack`, `httpguts`, `httpsfv`, `binary`, `io`, logging; package error types.
- **Integration role:** Protocol wire core used by both client and server loops; enforces frame order/size/stream constraints and converts raw bytes to typed frames.
- **Risks:** Security-critical parsing and header validation path; incorrect continuation handling or header-limit enforcement can enable DoS/protocol desync.
- **Study notes:** `ReadMetaHeaders` mode performs pseudo-header ordering/validity checks and truncation logic while preserving decoder state.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/gotrack.go`
- **Purpose:** Debug-only goroutine affinity checker for internal invariants.
- **Important symbols/config:** `DebugGoroutines` env gate (`DEBUG_HTTP2_GOROUTINES=1`), `goroutineLock`, `curGoroutineID`, `disableDebugGoroutines`.
- **Dependencies:** `runtime.Stack` parsing, atomic flag, sync pools.
- **Integration role:** Used to assert serve-loop ownership and detect unsafe cross-goroutine calls during tests/debug runs.
- **Risks:** Depends on runtime stack string format; intended non-production safeguard, not correctness primitive.
- **Study notes:** Includes custom byte-based uint parser to avoid string allocations in hot debug checks.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/http2.go`
- **Purpose:** Package-level constants, shared utilities, protocol enums/settings, and common infrastructure.
- **Important symbols/config:** `ClientPreface`, `NextProtoTLS`, initial window/table sizes; `Setting`/`SettingID` validation; `validWireHeaderFieldName`; `bufferedWriter` with byte-timeout; `closeWaiter`; debug env parsing.
- **Dependencies:** TLS/net/http/httpguts/os env; shared by client/server/framer subsystems.
- **Integration role:** Foundational glue: protocol constants, write timeout behavior, header-key sorting/cache utilities, helper types (`incomparable`).
- **Risks:** Global env flags (`GODEBUG` parsing) change behavior process-wide; timeout write loop correctness matters for connection stability.
- **Study notes:** `writeWithByteTimeout` extends deadline only on write progress, matching intended “stall timeout” semantics.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/pipe.go`
- **Purpose:** Goroutine-safe buffered pipe abstraction used for request/response body flow between frame loop and handlers.
- **Important symbols/config:** `pipe` with mutex+cond, `pipeBuffer` interface, `CloseWithError`, `BreakWithError`, `Done`, `Err`.
- **Dependencies:** Usually backed by `dataBuffer`; used by request body logic in server path.
- **Integration role:** Bridges asynchronous frame ingestion and synchronous `io.Reader` consumption with error/EOF signaling semantics.
- **Risks:** Writes before `setBuffer` return explicit error; misuse of break vs close changes unread-data behavior.
- **Study notes:** `BreakWithError` records unread byte count and drops buffered data immediately (useful for hard abort semantics).

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/server.go`
- **Purpose:** Full HTTP/2 server connection lifecycle: TLS checks, preface/settings handshake, frame processing, stream state machine, scheduling, handlers, flow control, shutdown.
- **Important symbols/config:** `Server` options (`MaxConcurrentStreams`, flow windows, idle/ping/write timeouts, `PermitProhibitedCipherSuites`, `CountError`); `ConfigureServer`; `serverConn`; serve loop channels/timers; frame processors (`process*`); `responseWriter`/`requestBody`; push support.
- **Dependencies:** `frame.go`, `flow.go`, `pipe.go`, `config.go`, `ciphers.go`, HPACK, `net/http`, TLS, scheduler implementations.
- **Integration role:** Main runtime engine for inbound HTTP/2 traffic, connecting protocol frames to `http.Handler` execution and back to framed responses.
- **Risks:** High concurrency and state complexity; mistakes can cause stream leaks, deadlocks, incorrect GOAWAY/RST behavior, or security regressions (header/cipher/protocol validation).
- **Study notes:**  
  - Prioritization path adapts between RFC7540 and RFC9218 with compatibility shims and intermediary detection.  
  - Control-frame queue cap (`maxQueuedControlFrames`) is a memory-exhaustion safeguard.  
  - Uses strict separation: serve goroutine owns mutable conn state; helper goroutines communicate via channels and goroutine-lock checks.

