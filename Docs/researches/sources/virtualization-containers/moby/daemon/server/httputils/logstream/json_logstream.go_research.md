# Research: sources/virtualization-containers/moby/daemon/server/httputils/logstream/json_logstream.go

Source group: `group-032642-ba1e6d5a6f3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/server/httputils/logstream/json_logstream.go`

**Purpose**
- Implements JSON log streaming for container logs over HTTP.
- Emits one JSON object per log message, with optional details/metadata fields.

**Important symbols / configuration**
- `WriteJSON(ctx, w, msgs, config)`: main stream loop; writes `200 OK` early, flushes immediately, then consumes `msgs` until context cancel or channel close.
- `jsonLogWriter`: wraps `httputils.EncoderFn` and `details` flag.
- `newJSONLogWriter(w, contentType, opts)`: chooses stream JSON encoder based on response `Content-Type`; enables attrs only when `opts.Details`.
- `jsonLogMessage`: wire shape with fields `Line`, `Source`, `Timestamp`, `Attrs`, `MetaData`, `Error`.
- `(*jsonLogWriter).write(msg)`: maps `backend.LogMessage` to `jsonLogMessage`; includes `Error` text when `msg.Err != nil`.

**Dependencies**
- `backend`: `LogMessage`, `ContainerLogsOptions`, `LogAttr`, `PartialLogMetaData`.
- `httputils`: `NewJSONStreamEncoder`.
- `ioutils`: `NewWriteFlusher` for streaming/flushing behavior.
- Standard: `context`, `io`, `net/http`, `time`.

**Integration role**
- JSON-path counterpart to byte-stream logging (`logstream.go`), likely selected by API output format/content negotiation.
- Preserves structured fields (`Attrs`, partial metadata) for clients that parse logs programmatically.

**Risks / edge cases**
- Encoder errors are ignored (`_ = w.encode(...)`), so broken client connections/serialization failures are silent.
- Unknown `msg.Source` values are dropped without visibility.
- Converts `msg.Line` bytes to string directly; assumes UTF-8 semantics for `Line`.
- For error messages, stream continues after emitting error object (no hard stop), which may affect client assumptions.

**Study notes**
- Early `WriteHeader` + `Flush` is a deliberate workaround tied to moby issue `#47448`.
- TODO indicates `jsonLogMessage` should move to API module/swagger generation, suggesting current shape is server-local but externally consumed.


## `sources/virtualization-containers/moby/daemon/server/httputils/logstream/logstream.go`

**Purpose**
- Implements non-JSON log streaming as raw bytes, optionally stdcopy-multiplexed (`stdout`/`stderr`/`systemerr` framing).
- Adds optional timestamps and detail attrs inline into each line.

**Important symbols / configuration**
- `rfc3339NanoFixed`: fixed-width timestamp format (zero-padded nanos) for stable column width.
- `Write(ctx, w, msgs, config, mux)`: core stream loop.
- Stream routing:
- `mux=false`: all writes go directly to response stream.
- `mux=true`: wraps with `stdcopymux.NewStdWriter` for `Stdout`, `Stderr`, `Systemerr`.
- Message shaping:
- `config.Details`: prefix `key=value,...` from `msg.Attrs`.
- `config.Timestamps`: prefix formatted timestamp.
- Source gating: `config.ShowStdout` / `config.ShowStderr`.
- `attrsByteSlice(a)`: sorts attrs in place by key, then URL-escapes key/value and joins with commas.
- `byKey`: sort adapter for `[]backend.LogAttr`.

**Dependencies**
- `backend`: `LogMessage`, `ContainerLogsOptions`, `LogAttr`.
- `stdcopy` + internal `stdcopymux`: Docker stream multiplex protocol support.
- `ioutils`: response write flusher.
- Standard: `context`, `fmt`, `io`, `net/http`, `net/url`, `sort`.

**Integration role**
- Primary plain-text/byte-stream path for container logs API.
- Handles both TTY-like direct output and Docker multiplexed stream mode via `mux` flag.

**Risks / edge cases**
- Error log messages (`msg.Err`) are written to `systemerr` text and processing continues; may interleave with normal logs.
- Unknown sources are silently ignored.
- `attrsByteSlice` mutates `msg.Attrs` order in place; comment says acceptable, but this is a hidden side effect if shared elsewhere.
- Write errors are discarded (`_, _ = ...Write(...)`), so backpressure/disconnects are not surfaced.
- Small code-quality signal: comment typo (`isalways`) in constant docstring.

**Study notes**
- Like JSON variant, forces early header write + flush for streaming behavior (same issue reference `#47448`).
- Detail prefix uses URL query escaping, so consumers must decode `%`-escaped keys/values if they parse attrs.

