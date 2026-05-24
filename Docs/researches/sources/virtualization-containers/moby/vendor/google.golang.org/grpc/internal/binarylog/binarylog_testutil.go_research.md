# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/binarylog/binarylog_testutil.go

Source group: `group-034437-e5a1109a0000`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/binarylog/binarylog.go`

- **Purpose:** Core binarylog entrypoint and logger selection logic for gRPC internal binary logging; holds global logger state and method-level routing.
- **Important symbols/config:**
  - `Logger` interface (`GetMethodLogger(methodName string) MethodLogger`) is a compatibility surface (explicitly marked as stable for gcp/observability 1.0).
  - Global `binLogger` with `SetLogger`, `GetLogger`, and package-level `GetMethodLogger`.
  - `init()` reads `GRPC_BINARY_LOG_FILTER` and initializes `binLogger` via `NewLoggerFromConfigString`.
  - `LoggerConfig` precedence data: `Methods`, `Blacklist`, `Services`, `All`.
  - Internal rule loaders: `setDefaultMethodLogger`, `setServiceMethodLogger`, `setMethodMethodLogger`, `setBlacklist`.
- **Dependencies:** `os.Getenv`, `grpclog`, `grpcutil.ParseMethod`, and `NewTruncatingMethodLogger` from this package.
- **Integration role:** Decides whether an RPC method gets logging and with what truncation limits, based on env-derived or programmatic config.
- **Risks:** Global mutable state is only intended for init-time use; late mutation can create racey/undefined behavior. Conflicting rules fail parsing/building paths.
- **Study notes:** Method match order is strict: exact method -> blacklist -> service wildcard -> global wildcard -> nil.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/binarylog/binarylog_testutil.go`

- **Purpose:** Exposes internal helpers/fixtures for tests without relying on `_test.go` package internals.
- **Important symbols/config:**
  - `AllLogger = NewLoggerFromConfigString("*")`.
  - `MdToMetadataProto` and `AddrToProto` exported aliases to internal converters.
- **Dependencies:** Directly depends on constructors/helpers in the same package.
- **Integration role:** Test-support shim, especially for external tests/staticcheck constraints.
- **Risks:** Exported test helpers can become accidental quasi-API if reused outside tests.
- **Study notes:** Comment explains staticcheck/module limitation as reason for placement.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/binarylog/env_config.go`

- **Purpose:** Parses `GRPC_BINARY_LOG_FILTER`-style DSL into runtime logger config.
- **Important symbols/config:**
  - `NewLoggerFromConfigString(s string) Logger` returns `nil` for empty/invalid configs.
  - Grammar supports:
    - Global: `"*"`, `"*{h}"`, `"*{m:256}"`, `"*{h:128;m:256}"`.
    - Service: `"Foo/*"`.
    - Method: `"Foo/Bar{...}"`.
    - Blacklist: `"-Foo/Bar"` (no `*`, no suffix).
  - Regex constants for method/suffix parsing.
  - `maxUInt` sentinel means “unbounded”; missing `h` or `m` maps to `0` for that channel in single-field forms.
- **Dependencies:** `regexp`, `strconv`, `strings`, error formatting/logging via package logger.
- **Integration role:** Converts env string to `logger` rule maps consumed by `GetMethodLogger`.
- **Risks:** Any parse error aborts whole config and disables binary logging (`nil` logger). Regex/format strictness can surprise operators.
- **Study notes:** Implementation currently rejects duplicate/conflicting rules rather than “last one wins” in several paths, despite top-level comment implying later override.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/binarylog/method_logger.go`

- **Purpose:** Builds concrete `GrpcLogEntry` protobuf events and applies header/message truncation plus per-call sequencing.
- **Important symbols/config:**
  - Stable interfaces/types: `MethodLogger`, `LogEntryConfig`.
  - `TruncatingMethodLogger` fields: `headerMaxLen`, `messageMaxLen`, global `callID`, per-call sequence generator, `sink`.
  - `Build()` sets timestamp, call/sequence IDs, and `PayloadTruncated`.
  - Event config structs: `ClientHeader`, `ServerHeader`, `ClientMessage`, `ServerMessage`, `ClientHalfClose`, `ServerTrailer`, `Cancel`.
  - Metadata sanitization: `metadataKeyOmit` filters most `grpc-*` internals but keeps `grpc-trace-bin`.
- **Dependencies:** gRPC protobufs (`grpc_binarylog_v1`), `metadata`, `status`, protobuf marshal/time wrappers, `net`.
- **Integration role:** Main serializer from live RPC lifecycle events to binary log proto records written by sinks.
- **Risks:** Unsupported message types silently log empty payload with info log. Marshal failures degrade logs but do not fail RPC flow. Truncation mutates proto payload in place.
- **Study notes:** `grpc-trace-bin` does not count against header byte limit; peer address encoding distinguishes IPv4/IPv6/Unix/Unknown.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/binarylog/sink.go`

- **Purpose:** Defines log output abstraction and concrete sinks (`noop`, writer-framed, buffered).
- **Important symbols/config:**
  - `Sink` interface: `Write(*GrpcLogEntry) error`, `Close() error`.
  - `DefaultSink` defaults to `noopSink` (drops all logs unless replaced).
  - `writerSink` protocol: protobuf bytes with 4-byte big-endian length prefix.
  - `bufferedSink`: wraps writer sink with `bufio.Writer`, periodic flush ticker (`60s`), and close-time flush/close.
  - `NewBufferedSink(io.WriteCloser)` constructor.
- **Dependencies:** `bufio`, `encoding/binary`, `io`, `sync`, `time`, protobuf marshal.
- **Integration role:** Terminal stage for binarylog pipeline; `TruncatingMethodLogger.Log()` writes here.
- **Risks:** Buffered flushing is timer-based, so crash before flush can lose recent logs. `Close()` always closes `done`; repeated close would panic if called twice. Locking serializes writes and flushes.
- **Study notes:** Flush goroutine starts lazily on first write, avoiding idle background goroutine when logging is unused.

