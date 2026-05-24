# Research: sources/virtualization-containers/containerd/vendor/github.com/go-logr/logr/funcr/slogsink.go

Source group: `group-028865-9e6abd8ffb0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/go-logr/logr/funcr/funcr.go`

**Purpose**
- Core `funcr` implementation for `go-logr`: builds `logr.Logger`/`logr.LogSink` backed by user-provided write functions.
- Formats structured logs in two modes: key-value (`k=v`) and strict JSON.
- Adds optional built-ins (timestamp, caller, level), supports `WithValues`, `WithName`, call-depth, and rich value rendering.

**Important symbols / configuration**
- Constructors:
  - `New(fn, opts)` for key-value output.
  - `NewJSON(fn, opts)` for strict JSON output.
  - `NewFormatter` / `NewFormatterJSON` for embedding formatter in custom sinks.
- `Options` drives behavior:
  - `LogCaller`, `LogCallerFunc`, `LogTimestamp`, `TimestampFormat`, `LogInfoLevel`, `Verbosity`.
  - Hooks: `RenderBuiltinsHook`, `RenderValuesHook`, `RenderArgsHook`.
  - `MaxLogDepth` recursion guard (default `16`).
- `fnlogger` implements `logr.LogSink`, `logr.CallDepthLogSink`, and `Underlier`.
- `Formatter` owns render state (`prefix`, saved `values`, call `depth`, slog group state).
- Rendering pipeline:
  - `FormatInfo` / `FormatError` build built-in fields.
  - `render` + `flatten` compose record and grouped fields.
  - `prettyWithFlags` recursively serializes values with handling for `logr.Marshaler`, `fmt.Stringer`, `error`, structs/tags, maps/slices, pointers, and `PseudoStruct`.
- Safety helpers:
  - `sanitize` enforces key/value pairing and string keys (`<no-value>`, `<non-string-key: ...>`).
  - `invokeMarshaler` / `invokeStringer` / `invokeError` recover panics.
  - `caller()` uses `runtime.Caller` and `WithCallDepth`/`Init` adjustments.

**Dependencies**
- Stdlib: `bytes`, `encoding`, `encoding/json`, `fmt`, `reflect`, `runtime`, `strconv`, `strings`, `time`, `path/filepath`.
- External: `github.com/go-logr/logr`.

**Integration role**
- Vendored logging backend used by containerd-transitive code that depends on `logr`.
- Acts as adapter layer from application log calls to arbitrary output sinks while preserving structured context and compatibility with logr semantics.
- Base formatter also supports slog integration (group-aware state fields used by companion file).

**Risks / edge cases**
- Performance: reflection-heavy `prettyWithFlags` is called out as slow; deep/large objects can be expensive.
- Map output order is intentionally unsorted (non-deterministic logs).
- Hook functions can mutate data; misuse may break schema consistency.
- `WithValues` pre-renders current value set; large persistent context can increase memory/CPU.
- Depth truncation emits `"<max-log-depth-exceeded>"`, potentially hiding useful nested fields.
- Caller attribution depends on accurate call-depth stacking; wrappers must adjust depth correctly.

**Study notes**
- `outputJSON` changes separators and moves logger name into `"logger"` field.
- JSON tag handling supports `-` and `omitempty`, ignores `,string` behavior intentionally.
- Special handling for `json.RawMessage` in JSON mode avoids byte-array rendering.
- Panic-resistant interface invocation prevents logging from crashing callers.

---

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/go-logr/logr/funcr/slogsink.go`

**Purpose**
- Go 1.21+ bridge implementing `logr.SlogSink` on top of `fnlogger`, enabling `log/slog` records to flow through `funcr`.

**Important symbols / configuration**
- Build tags restrict compilation to `go1.21`.
- `var _ logr.SlogSink = &fnlogger{}` asserts interface conformance.
- `Handle(ctx, record)`:
  - Converts `slog.Record` attrs to logr kv list via `attrToKVs`.
  - Routes `LevelError+` to `Error`, others to `Info` with converted level.
  - Adds `extraSlogSinkDepth = 3` to preserve caller attribution through slog stack.
- `WithAttrs(attrs)` appends persistent attrs via `AddValues`.
- `WithGroup(name)` maps slog grouping to formatter group stack (`startGroup`).
- `attrToKVs`:
  - Resolves values.
  - Flattens unnamed slog groups inline.
  - Encodes named groups as `PseudoStruct`.
  - Skips attrs with empty non-group keys.
- `levelFromSlog(level)` converts slog level to non-negative logr V-level (`max(0, -level)`).

**Dependencies**
- Stdlib: `context`, `log/slog`.
- External: `github.com/go-logr/logr`.
- Relies on types/functions from `funcr.go` (`fnlogger`, `PseudoStruct`, `startGroup`, `AddValues`).

**Integration role**
- Compatibility layer so code using `slog` APIs can emit through the same `funcr` formatting/output path as logr users.
- Preserves grouped attrs and aligns level semantics as closely as possible within logr constraints.

**Risks / edge cases**
- Level mapping is lossy for positive slog levels (warn/error collapse toward `V(0)` path); may reduce granularity.
- Correct caller location depends on fixed depth constant; unusual wrappers can still misattribute.
- Attr conversion ignores empty non-group keys, which may surprise callers expecting those entries.

**Study notes**
- Group translation strategy (`PseudoStruct`) is key to preserving nested slog structure in both kv and JSON output.
- `WithAttrs` pre-renders via formatter internals, so repeated logger reuse benefits from cached value formatting.

