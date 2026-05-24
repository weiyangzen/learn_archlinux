# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/binarylog/binarylog_testutil.go

Source group: `group-037709-7361500d1102`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/binarylog/binarylog.go`
- **Purpose**: Defines core binary-log selection model for gRPC internals: global logger lifecycle, per-method logger lookup, and rule containers (`LoggerConfig`, `MethodLoggerConfig`).
- **Important symbols/config**:
  - `Logger` interface (`GetMethodLogger`) is API-stability constrained (noted as used by gcp/observability 1.0).
  - Global `binLogger` with `SetLogger`, `GetLogger`, `GetMethodLogger`.
  - `init()` reads `GRPC_BINARY_LOG_FILTER` and builds logger via `NewLoggerFromConfigString`.
  - Rule precedence in `logger.GetMethodLogger`: exact method -> blacklist -> service -> global `*`.
- **Dependencies**:
  - `grpclog` for parse/config diagnostics.
  - `grpcutil.ParseMethod` for `/service/method` parsing.
  - `NewTruncatingMethodLogger` from `method_logger.go`.
- **Integration role**: Central dispatch point used by RPC paths to decide if/how each call gets a `MethodLogger`.
- **Risks**:
  - Global mutable singleton has init-time assumptions; runtime replacement could race with ongoing calls.
  - Parse failures silently disable logging for that method (only Info log).
  - Comments say “later config overrides previous,” but setters currently reject duplicates; behavior depends on parser strategy.
- **Study notes**: Track config conflict semantics across `env_config.go` + tests to confirm intended override behavior.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/binarylog/binarylog_testutil.go`
- **Purpose**: Exposes test-only helpers/variables from non-test file due to staticcheck/module limitation.
- **Important symbols/config**:
  - `AllLogger = NewLoggerFromConfigString("*")`.
  - `MdToMetadataProto`, `AddrToProto` exported aliases for internal conversion funcs.
- **Dependencies**: Directly binds to parser and conversion functions in package.
- **Integration role**: Testing support surface for external/internal tests without changing production interfaces.
- **Risks**:
  - Test hooks are compiled into package; misuse outside tests is possible.
  - Tooling workaround may become stale if staticcheck behavior changes.
- **Study notes**: Check consumers to ensure these symbols are only used in tests/benchmarks.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/binarylog/env_config.go`
- **Purpose**: Parses env/config filter grammar into `logger` rules.
- **Important symbols/config**:
  - Entry: `NewLoggerFromConfigString`.
  - Grammar handles: global `*`, service `Svc/*`, method `Svc/Method`, blacklist `-Svc/Method`, optional truncation suffix (`{h}`, `{m:256}`, `{h:123;m:456}`).
  - `maxUInt` means “unbounded” for header/message truncation.
  - Regex set: `longMethodConfigRegexp`, `headerConfigRegexp`, `messageConfigRegexp`, `headerMessageConfigRegexp`.
- **Dependencies**: `regexp`, `strconv`, `strings`, and logger setters from `binarylog.go`.
- **Integration role**: Converts `GRPC_BINARY_LOG_FILTER` text to runtime selection/truncation policy.
- **Risks**:
  - Any parse error aborts entire logger creation (`nil` logger), disabling binary logging.
  - Regex-driven parser is strict; minor format deviations fail hard.
  - Comment claims later rules override earlier; setter conflict errors suggest mismatch unless duplicates are preprocessed elsewhere.
- **Study notes**: Validate accepted delimiter forms (`;` vs `,` in suffix) and conflict behavior with test corpus.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/binarylog/method_logger.go`
- **Purpose**: Implements per-call binary log entry construction, truncation, sequencing, and sink writes.
- **Important symbols/config**:
  - `MethodLogger` interface (`Log(context.Context, LogEntryConfig)`), stability-constrained.
  - `TruncatingMethodLogger` with `headerMaxLen`, `messageMaxLen`, global `callID`, per-call sequence generator.
  - `Build()` sets timestamp/call IDs and truncation flags.
  - `LogEntryConfig` + event structs: `ClientHeader`, `ServerHeader`, `ClientMessage`, `ServerMessage`, `ClientHalfClose`, `ServerTrailer`, `Cancel`.
  - Metadata filtering via `metadataKeyOmit`; `grpc-trace-bin` explicitly retained.
- **Dependencies**:
  - Protobuf log schema `grpc_binarylog_v1`.
  - gRPC `metadata`, `status`; protobuf marshal + timestamp/duration types.
  - `DefaultSink` from `sink.go`.
- **Integration role**: Data-plane encoder from runtime RPC events to binarylog protobuf records.
- **Risks**:
  - Sensitive metadata policy depends on key filtering; missed keys could leak data.
  - Unknown message types log empty payload with only Info log (silent observability gaps).
  - Uses global ID generator; monotonic but process-local only.
- **Study notes**: Confirm which interceptors/call sites emit each `LogEntryConfig` and whether context is intentionally unused.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/binarylog/sink.go`
- **Purpose**: Defines sink abstraction and concrete writers for binary log output (noop, raw writer, buffered writer).
- **Important symbols/config**:
  - Global `DefaultSink` defaults to `noopSink`.
  - `Sink` interface: thread-safe `Write(*GrpcLogEntry) error`, `Close() error`.
  - `writerSink`: protobuf marshal + 4-byte big-endian length prefix framing.
  - `bufferedSink`: `bufio.Writer` with periodic flush (`bufFlushDuration = 60s`), mutex-protected writes/close, background ticker goroutine.
  - `NewBufferedSink(io.WriteCloser)` factory.
- **Dependencies**: `bufio`, `encoding/binary`, `sync`, `time`, protobuf marshal.
- **Integration role**: Output backend used by `TruncatingMethodLogger.Log`; swappable via `DefaultSink`.
- **Risks**:
  - Default noop drops all logs unless sink is explicitly configured.
  - `Close()` always `close(fs.done)`; multiple closes would panic.
  - Flush interval (60s) can delay persistence and risk data loss on abrupt exit.
  - `Write`/`Close` locking is coarse; sustained high-rate logging may contend.
- **Study notes**: Check where/when `DefaultSink` is replaced and whether lifecycle guarantees single `Close()` call.

