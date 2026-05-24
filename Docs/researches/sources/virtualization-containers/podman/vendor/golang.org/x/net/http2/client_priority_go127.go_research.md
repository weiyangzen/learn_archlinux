# Research: sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/client_priority_go127.go

Source group: `group-035827-e1e537f6ba3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `.gitignore`
- **Purpose:** Ignores editor backup files (`*~`) and built tool binary (`h2i/h2i`) in this vendored `http2` source tree.
- **Important symbols/config:** Ignore patterns only.
- **Dependencies:** None.
- **Integration role:** Keeps vendored subtree clean during local development/builds.
- **Risks:** If `h2i/h2i` path changes, stale binaries may be tracked accidentally.
- **Study notes:** Confirms this vendor copy is still used for local tooling/tests, not only as static source.

### `README.md`
- **Purpose:** Defines lifecycle/status of `golang.org/x/net/http2` relative to stdlib `net/http/internal/http2`.
- **Important symbols/config:** Build behavior split by Go version and `http2legacy` build tag.
- **Dependencies:** Go toolchain version gating (`go1.27` boundary).
- **Integration role:** Explains why code has dual implementations (legacy vs wrapping).
- **Risks:** Behavioral drift between legacy and wrapping modes across Go versions.
- **Study notes:** For debugging, first identify runtime mode: `<1.27` legacy, `>=1.27` wrapping unless `http2legacy`.

### `ascii.go`
- **Purpose:** Safe ASCII-only helpers for protocol comparisons/normalization.
- **Important symbols/config:** `asciiEqualFold`, `lower`, `isASCIIPrint`, `asciiToLower`.
- **Dependencies:** `strings.ToLower` used only after ASCII-printability check.
- **Integration role:** Prevents Unicode-aware behavior from leaking into HTTP/2 field validation.
- **Risks:** Misuse outside ASCII assumptions could bypass validation intent.
- **Study notes:** `asciiToLower` returns `(string, ok)` to force caller to handle non-ASCII rejection.

### `ciphers.go`
- **Purpose:** Enumerates TLS cipher IDs and blacklist logic for HTTP/2 security policy.
- **Important symbols/config:** Massive cipher constants; `isBadCipher(cipher uint16) bool`.
- **Dependencies:** Used by server TLS handshake validation path (`server.go`).
- **Integration role:** Enforces RFC 7540 Appendix A prohibited ciphers unless config override.
- **Risks:** Static list can age; missed updates may over-reject or under-reject modern suites.
- **Study notes:** `PermitProhibitedCipherSuites` is the explicit escape hatch.

### `client_conn_pool.go`
- **Purpose:** Client-side HTTP/2 connection pooling, dial deduplication, and idle cleanup.
- **Important symbols/config:** `clientConnPool`, `GetClientConn`, `getStartDialLocked`, `addConnIfNeeded`, `MarkDead`, `shouldRetryDial`.
- **Dependencies:** `Transport`, `ClientConn`, `net/http` request lifecycle, context cancellation semantics.
- **Integration role:** Central allocator of reusable `ClientConn` instances per `host:port`.
- **Risks:** Concurrency complexity (maps of in-flight calls), subtle races around idle-close and HTTP/1 integration.
- **Study notes:** Distinguishes “no dial on miss” mode (`noDialClientConnPool`) for HTTP/1-owned dialing flows.

### `client_priority_go126.go`
- **Purpose:** Pre-Go-1.27 compatibility behavior for client priority defaulting.
- **Important symbols/config:** `clientPriorityDisabled(*http.Server) bool` always `true`.
- **Dependencies:** Build tag `!go1.27`.
- **Integration role:** Keeps legacy round-robin write scheduling behavior on older toolchains.
- **Risks:** Cross-version behavior difference if mixed environments are assumed identical.
- **Study notes:** Temporary shim; marked for removal when module baseline reaches Go 1.27.

### `client_priority_go127.go`
- **Purpose:** Go 1.27+ path for client priority control.
- **Important symbols/config:** `clientPriorityDisabled(s *http.Server) bool { return s.DisableClientPriority }`.
- **Dependencies:** `http.Server.DisableClientPriority` field availability in Go 1.27+.
- **Integration role:** Enables runtime opt-out from RFC 9218-style behavior.
- **Risks:** Misconfigured server field can unexpectedly alter write scheduling policy.
- **Study notes:** Version split aligns with stdlib API introduction.

### `clientconn.go`
- **Purpose:** Exported `ClientConn` API wrappers.
- **Important symbols/config:** `RoundTrip`, `SetDoNotReuse`, `CanTakeNewRequest`, `ReserveNewRequest`, `State`, `Shutdown`, `Close`, `Ping`.
- **Dependencies:** Underlying internal methods (`cc.roundTrip`, etc.).
- **Integration role:** Public stable surface while internals can vary (legacy vs wrapping impl).
- **Risks:** Thin wrappers hide backend differences; behavior depends on selected implementation.
- **Study notes:** Good entry point for external callers; internals live elsewhere.

### `config.go`
- **Purpose:** Merge and normalize HTTP/2 config from `http.Server`/`http.Transport` plus x/net fields.
- **Important symbols/config:** `http2Config`, `configFromServer`, `configFromTransport`, `setConfigDefaults`, `fillNetHTTPConfig`, `adjustHTTP1MaxHeaderSize`.
- **Dependencies:** `http.HTTP2Config` (Go 1.24+), internal constants (frame/window defaults).
- **Integration role:** Single reconciliation layer before server/client conn setup.
- **Risks:** Precedence/order bugs can silently override operator intent; range clipping differs by field (notably `MaxReadFrameSize` client side).
- **Study notes:** Strict precedence is documented and implemented; defaults enforce spec-safe bounds.

### `config_go125.go`
- **Purpose:** Backward compatibility for toolchains lacking strict-max-concurrent field support.
- **Important symbols/config:** `http2ConfigStrictMaxConcurrentRequests` returns `false`.
- **Dependencies:** Build tag `!go1.26`.
- **Integration role:** Prevents compile/runtime dependency on unavailable struct field.
- **Risks:** Behavior gap vs newer Go where strict mode exists.
- **Study notes:** Pure feature-gate adapter.

### `config_go126.go`
- **Purpose:** Go 1.26+ support for strict max concurrent request config passthrough.
- **Important symbols/config:** `http2ConfigStrictMaxConcurrentRequests` reads `h2.StrictMaxConcurrentRequests`.
- **Dependencies:** Build tag `go1.26`.
- **Integration role:** Enables stricter client request concurrency behavior when supported.
- **Risks:** Different throughput/backpressure characteristics across versions.
- **Study notes:** Companion to `config_go125.go`; resolves API drift cleanly.

### `databuffer.go`
- **Purpose:** Chunked pooled buffer for stream DATA payloads.
- **Important symbols/config:** `dataChunkPools`, `dataBuffer` (`Read`, `Write`, `lastChunkOrAlloc`), `expected` sizing hint.
- **Dependencies:** `sync.Pool`; used by request-body pipe path.
- **Integration role:** Reduces GC pressure and bounds waste during body buffering.
- **Risks:** Pool misuse/panic on unexpected chunk size; manual chunk shifting costs under heavy churn.
- **Study notes:** Design prioritizes many small bodies while still handling large transfers.

### `errors.go`
- **Purpose:** Canonical HTTP/2 error codes and typed error structures.
- **Important symbols/config:** `ErrCode`, `ConnectionError`, `StreamError`, `connError`, pseudo/header validation error types.
- **Dependencies:** Used throughout frame parsing, server/client state machines.
- **Integration role:** Shared error vocabulary linking RFC semantics to Go errors.
- **Risks:** Callers may over-rely on message text instead of typed forms/codes.
- **Study notes:** `connError` carries internal reason and is translated through `Framer.ErrorDetail`.

### `flow.go`
- **Purpose:** Inbound/outbound HTTP/2 flow-control accounting primitives.
- **Important symbols/config:** `inflow` (`add`, `take`), `outflow` (`available`, `take`, `add`), `takeInflows`, `inflowMinRefresh`.
- **Dependencies:** Stream and connection send/receive paths.
- **Integration role:** Enforces RFC window invariants and controls WINDOW_UPDATE emission cadence.
- **Risks:** Panics on invariant violations; overflow and desync bugs are high-impact (connection aborts).
- **Study notes:** Split between `avail` and `unsent` optimizes update batching.

### `frame.go`
- **Purpose:** Core wire framing: read/parse/validate/write all HTTP/2 frame types.
- **Important symbols/config:** `Framer`, `FrameHeader`, frame type/flag enums, parsers, writer methods, `MetaHeadersFrame` + HPACK decoding/validation.
- **Dependencies:** `hpack`, `httpguts`, structured fields parser (`httpsfv`) for RFC 9218 priorities.
- **Integration role:** Foundation beneath both client and server protocol engines.
- **Risks:** Extremely high blast radius: ordering checks, size limits, header validation, memory reuse invalidation rules.
- **Study notes:** `ReadMetaHeaders` mode materially changes behavior (HEADERS+CONTINUATION coalescing + strict header checks).

### `gotrack.go`
- **Purpose:** Debug-only goroutine affinity checker for internal state machine correctness.
- **Important symbols/config:** `DebugGoroutines`, `disableDebugGoroutines`, `goroutineLock`, `curGoroutineID`.
- **Dependencies:** Runtime stack parsing; atomic toggle for tests.
- **Integration role:** Guards serve-loop ownership assumptions in complex concurrent code.
- **Risks:** Debug overhead and fragile dependence on goroutine stack text format (acceptable for debug utility).
- **Study notes:** Useful for reproducing flaky race-like logic errors without heavy tracing.

### `http2.go`
- **Purpose:** Package-level constants/utilities and shared low-level helpers.
- **Important symbols/config:** protocol constants (`ClientPreface`, settings IDs), env-driven debug toggles, header-name validation, `bufferedWriter`, timeout write logic, sorter pool, `incomparable`.
- **Dependencies:** `net/http`, TLS, `httpguts`, env `GODEBUG`.
- **Integration role:** Common infrastructure imported by client/server/framer code.
- **Risks:** Global env toggles alter logging/behavior process-wide; shared helper bugs propagate broadly.
- **Study notes:** `writeWithByteTimeout` and pooled buffered writer are key for robust slow-connection handling.

### `pipe.go`
- **Purpose:** Mutex/cond-based goroutine-safe buffered read/write pipe abstraction.
- **Important symbols/config:** `pipe` (`Read`, `Write`, `CloseWithError`, `BreakWithError`, `Done`, `Err`), `pipeBuffer` interface.
- **Dependencies:** Typically backed by `dataBuffer`.
- **Integration role:** Request body transport between frame reader goroutine and handler goroutine.
- **Risks:** Incorrect close mode (`break` vs normal close) can drop unread data or alter error timing.
- **Study notes:** Explicitly handles “uninitialized buffer” as error instead of panic.

### `server.go`
- **Purpose:** Main legacy HTTP/2 server engine: conn lifecycle, frame loops, stream state, handler integration, flow control, shutdown, push, timers.
- **Important symbols/config:** `serverConn`, `stream`, `serve`, `processFrame*`, `writeFrame*`, `newStream`, `scheduleHandler`, `responseWriter` path, push and GOAWAY logic.
- **Dependencies:** Nearly all package subsystems (framer, flow, config, pipe, hpack, scheduler, TLS checks, net/http hooks).
- **Integration role:** Central runtime implementation when legacy path is selected.
- **Risks:** Most complex component; concurrency/state bugs can cause protocol violations, deadlocks, leaks, or connection drops.
- **Study notes:** Strong invariant style (`serveG.check`), extensive RFC-driven validation, and controlled async frame-writing pipeline.

### `server_common.go`
- **Purpose:** Public server API surface and shared option structures.
- **Important symbols/config:** `ConfigureServer`, `Server` config struct, `ServeConnOpts`, `ServeConn`, context/base-config/handler resolution helpers.
- **Dependencies:** `net/http`, connection base context wiring.
- **Integration role:** Stable entry points consumed by applications.
- **Risks:** Misconfiguration (timeouts/window sizes) can degrade performance or compliance.
- **Study notes:** Many fields mirror/bridge into stdlib HTTP2 config behavior.

### `server_wrap.go`
- **Purpose:** Go 1.27+ wrapping implementation that delegates server behavior to `net/http` internals.
- **Important symbols/config:** build tag `go1.27 && !http2legacy`, wrapped `configureServer`, dynamic `serveConnFunc` acquisition via `http.Server.Serve`.
- **Dependencies:** stdlib support contract for serve-conn injection and `http.HTTP2Config`.
- **Integration role:** Reimplementation layer described in README; preserves x/net API while runtime logic lives in stdlib.
- **Risks:** Tight coupling to stdlib internal compatibility points; panics if unsupported version contract is encountered.
- **Study notes:** Confirms strategic shift: x/net server API retained, core execution delegated to net/http on modern Go.

