# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/client_priority_go126.go

Source group: `group-037612-ba4d0e956ba9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/.gitignore`
- Purpose: excludes editor backup files (`*~`) and the built helper binary path (`h2i/h2i`) from vendored source tracking.
- Integration role: repository hygiene only; no runtime behavior impact.
- Risk/study note: if `h2i` tooling changes output paths, ignore rules can drift and accidentally commit binaries.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/README.md`
- Purpose: documents project status and implementation split after Go 1.27.
- Important configuration: build tags choose implementation; `http2legacy` forces legacy code even on Go >=1.27.
- Integration role: explains why this vendored package can behave differently by Go toolchain version.
- Risk/study note: debugging must account for two code paths (legacy vs wrapping), especially when behavior differs across environments.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/ascii.go`
- Purpose: ASCII-only helpers for protocol-safe string handling.
- Important symbols: `asciiEqualFold`, `lower`, `isASCIIPrint`, `asciiToLower`.
- Dependencies: only `strings`; intentionally avoids Unicode-sensitive logic in protocol checks.
- Integration role: protects header/token handling from Unicode edge cases.
- Risk/study note: `asciiToLower` rejects non-printable/non-ASCII input; callers must handle `(ok=false)` correctly.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/ciphers.go`
- Purpose: enumerates TLS cipher IDs and defines HTTP/2 blacklist logic.
- Important symbols: large `cipher_*` constants set; `isBadCipher(cipher uint16)`.
- Dependencies: spec-derived numeric IDs (not dynamically sourced from `crypto/tls` names).
- Integration role: server-side TLS admission check (`INADEQUATE_SECURITY`) when prohibited suites are negotiated.
- Risk/study note: static list can age; security posture depends on keeping blacklist aligned with RFC and platform TLS behavior.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/client_conn_pool.go`
- Purpose: HTTP/2 client connection pooling, dial de-duplication, and HTTP/1-to-HTTP/2 connection adoption.
- Important symbols: `clientConnPool`, `dialCall`, `addConnCall`, `GetClientConn`, `addConnIfNeeded`, `MarkDead`, `shouldRetryDial`.
- Dependencies: `Transport`, `ClientConn`, `net/http`, `net`, `context`, mutex-guarded maps.
- Integration role: central reuse layer for client transport efficiency and correctness under concurrency.
- Risk/study note: subtle synchronization and context-cancel retry behavior; TODOs note race windows around idle-close and potential lock optimization.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/client_priority_go126.go`
- Purpose: pre-Go-1.27 compatibility behavior for client priority support.
- Important symbol: `clientPriorityDisabled(*http.Server) bool` always returns `true`.
- Integration role: preserves historical round-robin scheduling on older Go versions.
- Risk/study note: intentional behavior freeze; may mask RFC 9218 priority semantics before Go 1.27.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/client_priority_go127.go`
- Purpose: Go 1.27+ priority behavior bridge.
- Important symbol: `clientPriorityDisabled(s *http.Server) bool` maps to `s.DisableClientPriority`.
- Integration role: lets net/http server config drive scheduler choice.
- Risk/study note: behavior now depends on external server field defaults/config, increasing cross-package coupling.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/clientconn.go`
- Purpose: exported `ClientConn` method surface forwarding to internal implementations.
- Important symbols: `RoundTrip`, `SetDoNotReuse`, `CanTakeNewRequest`, `ReserveNewRequest`, `State`, `Shutdown`, `Close`, `Ping`.
- Dependencies: `context`, `net/http`, unexported receiver methods.
- Integration role: stable API façade across legacy/wrapping internals.
- Risk/study note: minimal logic here; semantic changes occur in underlying methods, not this wrapper layer.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/config.go`
- Purpose: normalize and merge HTTP/2 config from `http2.{Server,Transport}` and `net/http` `HTTP2Config`.
- Important symbols: `http2Config` struct, `configFromServer`, `configFromTransport`, `fillNetHTTPConfig`, `setConfigDefaults`, `adjustHTTP1MaxHeaderSize`.
- Dependencies: `net/http`, `time`, `math`, version-gated helper for strict concurrency behavior.
- Integration role: single policy point for precedence, range clipping/defaulting, and legacy compatibility.
- Risk/study note: precedence/order complexity can surprise operators; validation differs by field (some default, some clip).

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/config_go125.go`
- Purpose: compatibility stub for Go versions without strict max-concurrency field support.
- Important symbol: `http2ConfigStrictMaxConcurrentRequests` returns `false`.
- Integration role: compiles same higher-level config code across Go versions.
- Risk/study note: older toolchains silently ignore strict-concurrency option.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/config_go126.go`
- Purpose: Go 1.26+ bridge enabling strict max-concurrency read from `http.HTTP2Config`.
- Important symbol: `http2ConfigStrictMaxConcurrentRequests` returns `h2.StrictMaxConcurrentRequests`.
- Integration role: unlocks newer config behavior without changing call sites.
- Risk/study note: version-dependent semantics can cause environment-specific throughput differences.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/databuffer.go`
- Purpose: pooled chunked read/write buffer for stream DATA frame bodies.
- Important symbols: `dataChunkPools`, `dataBuffer` (`Read`, `Write`, `Len`), chunk alloc/free helpers.
- Dependencies: `sync.Pool`, fixed chunk classes (1K..16K).
- Integration role: reduces GC pressure and bounds memory behavior per connection/stream buffering model.
- Risk/study note: panic on unexpected chunk lengths; read-from-empty returns sentinel error rather than EOF semantics.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/errors.go`
- Purpose: HTTP/2 error taxonomy and typed errors for connection/stream/parser paths.
- Important symbols: `ErrCode` constants/map, `ConnectionError`, `StreamError`, `connError`, header/pseudo-header error types.
- Dependencies: `errors`, `fmt`.
- Integration role: shared contract between framer, transport/server logic, and error metrics/reporting.
- Risk/study note: callers must preserve type distinctions (`ConnectionError` vs `StreamError`) to avoid protocol-misaligned handling.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/flow.go`
- Purpose: inbound/outbound flow-control window accounting primitives.
- Important symbols: `inflow` (`add`, `take`), `outflow` (`available`, `take`, `add`), `takeInflows`, `inflowMinRefresh`.
- Dependencies: none beyond core language.
- Integration role: foundational to DATA send/receive quota enforcement at stream and connection levels.
- Risk/study note: several invariant violations panic (negative updates, overflow, over-take), so correctness relies on higher-level callers.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/frame.go`
- Purpose: frame model plus framer read/write engine, parsing, validation, and optional HPACK meta-header decoding.
- Important symbols: `FrameType`, `Flags`, `FrameHeader`, `Framer`, per-frame structs/parsers, `ReadFrameHeader/ReadFrameForHeader/ReadFrame`, `checkFrameOrder`, `MetaHeadersFrame`, RFC 9218 parsing helpers.
- Dependencies: `hpack`, `httpguts`, `httpsfv`, `encoding/binary`, `io`, logging/sync utilities.
- Integration role: protocol wire-format core used by both client and server loops.
- Risk/study note: memory ownership is transient (frames invalidated on next read); continuation ordering/header validation paths are security-critical and easy to misuse if `AllowIllegalReads/Writes` is enabled.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/gotrack.go`
- Purpose: debug-only goroutine affinity checks for concurrency invariants.
- Important symbols: `DebugGoroutines`, `disableDebugGoroutines`, `goroutineLock`, `curGoroutineID`, custom `parseUintBytes`.
- Dependencies: env var `DEBUG_HTTP2_GOROUTINES`, `runtime.Stack`, `atomic`.
- Integration role: guards serve-loop ownership assumptions during testing/debugging.
- Risk/study note: stack parsing is expensive and non-portable by nature; should remain debug-only.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/http2.go`
- Purpose: package-level constants, shared helpers, common types, and debug/env toggles.
- Important symbols: `ClientPreface`, `NextProtoTLS`, `Setting/SettingID`, `validWireHeaderFieldName`, `bufferedWriter` with byte-timeout writes, `closeWaiter`, `httpError`, `sorter`, `incomparable`.
- Dependencies: `net/http`, `crypto/tls`, `os` (`GODEBUG` parsing), connection/time utilities.
- Integration role: low-level utilities used across transport, server, and framer code.
- Risk/study note: environment flags (`http2debug`, `http2xconnect`) alter runtime behavior globally; timeout write loop correctness is transport-critical.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/pipe.go`
- Purpose: goroutine-safe buffered pipe abstraction with delayed-close and immediate-break modes.
- Important symbols: `pipe`, `pipeBuffer`, `Read`, `Write`, `CloseWithError`, `BreakWithError`, `Done`, `Err`.
- Dependencies: `sync.Cond`, `io`, `errors`.
- Integration role: request body delivery channel between frame-processing goroutine and handler reads.
- Risk/study note: writes fail on uninitialized buffer instead of panicking; close semantics (`err` vs `breakErr`) are subtle and affect unread-data behavior.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/server.go`
- Purpose: legacy/full HTTP/2 server engine (non-wrapping path) with connection lifecycle, stream state machine, scheduling, flow control, and handler orchestration.
- Important symbols: `serverConn`, `stream`, `configureServer`, `serve`, `processFrame*`, `writeFrame*`, push support, timers (`idle`, `ping`, shutdown), error counting hooks.
- Dependencies: `tls`, `hpack`, `httpcommon`, `net/http`, concurrency primitives, frame/flow modules.
- Integration role: primary server implementation when build tags select legacy path; enforces protocol + translates frames to `net/http` handler model.
- Risk/study note: high-complexity concurrent state transitions; correctness depends on strict goroutine ownership, timer ordering, and stream lifecycle invariants.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/server_common.go`
- Purpose: exported server API/common scaffolding shared by implementations.
- Important symbols: `ConfigureServer`, `Server` config struct, `ServeConnOpts`, `ServeConn`, context/baseConfig/handler helpers.
- Dependencies: `context`, `net`, `net/http`, `time`.
- Integration role: stable public surface consumed by callers regardless of legacy vs wrapping backend.
- Risk/study note: many fields are compatibility/deprecated bridges; real behavior can differ by backend selected via build tags.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/server_wrap.go`
- Purpose: Go 1.27+ wrapping implementation that delegates serving to `net/http` internal HTTP/2.
- Important symbols: build tag `go1.27 && !http2legacy`, wrapper `configureServer`, `serverConfig` adapter (`ServeConnFunc`, `HTTP2Config`, `IdleTimeout`), `Server.serveConn` dispatch logic.
- Dependencies: `net/http` internal serve-conn hookup pattern, context/net sync.
- Integration role: adapter layer preserving `x/net/http2` API while routing behavior to stdlib implementation.
- Risk/study note: uses panic-on-incompatibility checks; one-off `http.Server` creation paths may add overhead and make behavior depend on how `ServeConnOpts.BaseConfig` is supplied.

