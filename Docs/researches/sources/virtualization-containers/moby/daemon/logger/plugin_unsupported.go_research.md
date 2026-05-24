# Research: sources/virtualization-containers/moby/daemon/logger/plugin_unsupported.go

Source group: `group-032605-f561a629076d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/logger/adapter.go`
- **Purpose:** Adapts a logging plugin to Docker’s `Logger`/`LogReader` interfaces; handles encode/write path and optional read-back path.
- **Important symbols/configuration:** `pluginAdapter`, `pluginAdapterWithRead`, mutex-protected shared `logdriver.LogEntry` buffer, `Log()`, `Close()`, `ReadLogs()`.
- **Dependencies:** `internal/logdriver` encoder/decoder, plugin interface (`StartLogging/StopLogging/ReadLogs/Capabilities`), global `pluginGetter`.
- **Integration role:** Runtime bridge between container log messages and external log-driver plugins (FIFO stream write + plugin log read streaming).
- **Risks:** Shared mutable buffer correctness depends on lock discipline; `ReadLogs` goroutine can outlive callers unless context/consumer signaling is used; `StopLogging` path string must match plugin expectation.
- **Study notes:** Note ownership contract: successful `Log()` returns message to pool. `ReadLogs` enforces `Since/Until` defensively even if plugin should do filtering.

### `sources/virtualization-containers/moby/daemon/logger/adapter_test.go`
- **Purpose:** Validates adapter write/read behavior with a mock plugin.
- **Important symbols/configuration:** `mockLoggingPlugin`, `newMockPluginAdapter`, `TestAdapterReadLogs`, condition variable synchronization.
- **Dependencies:** `gogo/protobuf/io` for delimited decode, `logdriver` encoder, `LogReader` interface.
- **Integration role:** Confirms end-to-end adapter semantics: write, read non-follow, read follow, close behavior.
- **Risks:** Test uses timing windows (`time.After`) and goroutines; potential flakiness under extreme scheduler pressure.
- **Study notes:** Good reference for expected channel lifecycle (`lw.Msg` closes on completion/close) and follow-mode behavior.

### `sources/virtualization-containers/moby/daemon/logger/copier.go`
- **Purpose:** Copies bytes from container stdio readers into structured log `Message`s with source/timestamp/partial metadata.
- **Important symbols/configuration:** `Copier`, `readSize=2KiB`, `defaultBufSize=16KiB`, `copySrc`, partial-log state (`partialid`, `ordinal`, `Last`).
- **Dependencies:** `SizedLogger` for custom buffer size, `stringid` for partial IDs, metrics counters, `logDriverError`.
- **Integration role:** Core ingestion loop from raw stream to logger drivers; handles newline splitting, oversized lines, shutdown.
- **Risks:** Per-source goroutine concurrency relies on destination logger thread safety; partial-line logic is stateful and easy to regress; close responsiveness depends on select points around reads.
- **Study notes:** Oversized/no-newline chunks become partial records with stable ID/timestamp across fragments until newline or EOF finalizes.

### `sources/virtualization-containers/moby/daemon/logger/copier_test.go`
- **Purpose:** Tests copier correctness, partial behavior, close behavior, sized-buffer behavior, and benchmarks.
- **Important symbols/configuration:** `TestCopier`, `TestCopierLongLines`, `TestCopierSlow`, `TestCopierWithSized`, `TestCopierWithPartial`, many throughput benchmarks.
- **Dependencies:** JSON encoder test logger, ring wrapper (`newRingLogger`) coverage via sized logger test path.
- **Integration role:** Behavioral safety net for stream splitting, metadata, and cancellation.
- **Risks:** Timeout-based tests can be environment-sensitive; benchmarks include OS pipes and sleep, so noise is expected.
- **Study notes:** `TestCopierWithPartial` is key for validating `PartialLogMetaData` invariants (`ID`, `Ordinal`, `Last`, timestamp consistency).

### `sources/virtualization-containers/moby/daemon/logger/factory.go`
- **Purpose:** Registry/factory for log drivers and option validators; supports built-in and plugin-backed drivers.
- **Important symbols/configuration:** `Creator`, `LogOptValidator`, global `factory`, `RegisterLogDriver`, `GetLogDriver`, `ValidateLogOpts`, `builtInLogOpts`.
- **Dependencies:** `plugingetter`, `go-units` (`RAMInBytes`), container log mode enums.
- **Integration role:** Entry point for driver resolution and config validation before container start.
- **Risks:** Global mutable state with init-order assumptions (`pluginGetter` may be nil early); plugin lookup errors surfaced during validation/registration checks.
- **Study notes:** `ValidateLogOpts` filters out built-in keys before handing options to driver-specific validator.

### `sources/virtualization-containers/moby/daemon/logger/log_cache_opts.go`
- **Purpose:** Extends logger option validation/built-in option set from external packages.
- **Important symbols/configuration:** `externalValidators`, `RegisterExternalValidator`, `AddBuiltinLogOpts`, `validateExternal`.
- **Dependencies:** Go `maps.Copy`.
- **Integration role:** Hook point for proxy/cache layers to add opts/validation without becoming a standalone log driver.
- **Risks:** Global slice/map mutation is not synchronized; intended for package init only.
- **Study notes:** Assumes one-time initialization pattern, not dynamic runtime registration.

### `sources/virtualization-containers/moby/daemon/logger/logger.go`
- **Purpose:** Defines core logger abstractions, message pooling, read APIs, and capability model.
- **Important symbols/configuration:** `Message`, `Logger`, `SizedLogger`, `LogReader`, `ReadConfig`, `LogWatcher`, `ErrReadLogsNotSupported`, `messagePool`.
- **Dependencies:** `backend.LogMessage` type aliasing/subtyping.
- **Integration role:** Shared contract all logger drivers/wrappers follow.
- **Risks:** `Message.Line` reuse/pooling requires strict ownership semantics; misuse can cause data races/corruption.
- **Study notes:** `PutMessage` resets but keeps underlying line buffer capacity for reuse; `LogWatcher` has explicit consumer-gone signaling.

### `sources/virtualization-containers/moby/daemon/logger/logger_error.go`
- **Purpose:** Centralized log-driver write error reporting with rate limiting + metrics.
- **Important symbols/configuration:** `logErrorLimiter` (`333/s` burst `333`), `logDriverError`.
- **Dependencies:** `x/time/rate`, containerd log package, metrics counter.
- **Integration role:** Prevents daemon log saturation while preserving failure counting.
- **Risks:** Rate-limited suppression can hide high-volume failure detail in daemon logs.
- **Study notes:** Counter always increments even when message emission is throttled.

### `sources/virtualization-containers/moby/daemon/logger/logger_test.go`
- **Purpose:** Test helper for deep-copying `Message`.
- **Important symbols/configuration:** `(*Message).copy()`.
- **Dependencies:** `backend.LogAttr` copying.
- **Integration role:** Avoids mutation aliasing across async tests.
- **Risks:** `PLogMetaData` pointer is shallow-copied here (intentional/acceptable in current tests but worth noting).
- **Study notes:** Line bytes and attrs are deep-copied; useful for stable expected/actual comparisons.

### `sources/virtualization-containers/moby/daemon/logger/loginfo.go`
- **Purpose:** Carries container/log context and derives metadata helpers for drivers.
- **Important symbols/configuration:** `Info` fields, attr constants (`env`, `labels`, regex variants, `tag`), `ExtraAttributes`, ID/name/image helpers.
- **Dependencies:** `stringid` truncation, regex compile, env/label parsing.
- **Integration role:** Supplies structured context and optional extra metadata to drivers/plugins.
- **Risks:** Bad regex in config returns error; metadata key collisions possible between explicit and regex-selected attrs.
- **Study notes:** `ExtraAttributes` supports optional key transformation callback for driver-specific naming schemes.

### `sources/virtualization-containers/moby/daemon/logger/metrics.go`
- **Purpose:** Declares/registers logger metrics counters.
- **Important symbols/configuration:** `logWritesFailedCount`, `logReadsFailedCount`, `totalPartialLogs`, namespace `logger`.
- **Dependencies:** `docker/go-metrics`.
- **Integration role:** Observability hooks used by copier/error paths.
- **Risks:** None major in-file; correctness depends on call sites incrementing appropriately.
- **Study notes:** Counters initialized in `init()` and globally accessible in package.

### `sources/virtualization-containers/moby/daemon/logger/plugin.go`
- **Purpose:** Plugin discovery/client creation and logger constructor for plugin-backed drivers.
- **Important symbols/configuration:** `pluginGetter`, `logPlugin` interface, `RegisterPluginGetter`, `getPlugin`, `makePluginClient`, `makePluginCreator`.
- **Dependencies:** `plugingetter`, plugin protocol/client packages, `logdriver` encoder, FIFO open helper.
- **Integration role:** Converts plugin handle into runtime logger instance with FIFO path and lifecycle management.
- **Risks:** Resource lifecycle complexity (Acquire/Release symmetry, FIFO cleanup, plugin protocol compatibility); errors must release plugin ref.
- **Study notes:** `makePluginCreator` wraps error path with deferred `Release`; read capability toggles wrapper type (`pluginAdapterWithRead`).

### `sources/virtualization-containers/moby/daemon/logger/plugin_unix.go`
- **Purpose:** Linux/FreeBSD FIFO stream opening for plugin logging.
- **Important symbols/configuration:** `openPluginStream`, flags `O_RDWR|O_CREAT|O_NONBLOCK`, mode `0700`.
- **Dependencies:** `containerd/fifo`, `x/sys/unix`.
- **Integration role:** Creates write endpoint used by adapter encoder to feed plugin.
- **Risks:** If plugin fails to read, container can block once FIFO fills (documented in comment).
- **Study notes:** Opens read+write intentionally to reduce broken-pipe behavior when plugin side is unstable.

### `sources/virtualization-containers/moby/daemon/logger/plugin_unsupported.go`
- **Purpose:** Non-Linux/FreeBSD fallback.
- **Important symbols/configuration:** `openPluginStream` returns fixed error.
- **Dependencies:** stdlib `errors`.
- **Integration role:** Build-tag guard to disable plugin logging on unsupported platforms.
- **Risks:** Feature unavailable by design.
- **Study notes:** Keeps cross-platform build working while clearly failing unsupported runtime path.

### `sources/virtualization-containers/moby/daemon/logger/proxy.go`
- **Purpose:** RPC proxy implementing `logPlugin` over plugin client calls/streams.
- **Important symbols/configuration:** `logPluginProxy`, request/response DTO structs, method names `LogDriver.*`.
- **Dependencies:** abstract `client` (`Call`, `Stream`), stdlib errors.
- **Integration role:** Serialization boundary between daemon and plugin process.
- **Risks:** Stringly-typed RPC method names and string error fields reduce type safety; transport issues surface as runtime errors.
- **Study notes:** `ReadLogs` is stream-based and does not wrap plugin-side error strings like other unary calls.

### `sources/virtualization-containers/moby/daemon/logger/ring.go`
- **Purpose:** Non-blocking/lossy wrapper logger with bounded in-memory queue and async forwarding.
- **Important symbols/configuration:** `ringLogger`, `messageRing`, `defaultRingMaxSize`, `NewRingLogger`, `Enqueue/Dequeue/Drain`, `errClosed`.
- **Dependencies:** underlying `Logger`/`SizedLogger`/`LogReader`, atomic close flag, wait condition variable.
- **Integration role:** Buffering layer used to decouple producer speed from slow logger backends.
- **Risks:** Intentional drop behavior under pressure (can lose logs); close sequencing and drain semantics are subtle; bug risk in size/drop policy changes.
- **Study notes:** Drop policy keeps old queued messages and drops new ones when full (except when queue empty, oversized message still accepted).

### `sources/virtualization-containers/moby/daemon/logger/ring_test.go`
- **Purpose:** Validates ring buffer capacity, drop behavior, close/drain semantics, and throughput benchmarks.
- **Important symbols/configuration:** `TestRingLogger`, `TestRingCap`, `TestRingClose`, `TestRingDrain`, delay-based benchmarks.
- **Dependencies:** mock loggers/channels, context cancellation helper.
- **Integration role:** Regression net for lossy semantics and close behavior expected by non-blocking mode.
- **Risks:** Throughput benchmarks reflect synthetic conditions; channel scheduling can vary by environment.
- **Study notes:** `TestRingCap` documents key policy: once queue has data and would exceed max bytes, newer messages are dropped.

