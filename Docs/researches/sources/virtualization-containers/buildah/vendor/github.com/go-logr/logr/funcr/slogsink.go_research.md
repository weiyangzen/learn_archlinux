# Research: sources/virtualization-containers/buildah/vendor/github.com/go-logr/logr/funcr/slogsink.go

Source group: `group-027696-458bd4028727`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/go-logr/logr/funcr/funcr.go`

**Purpose**
- Core `funcr` implementation of `logr.LogSink` formatting and emission.
- Provides two entry points:
  - `New(...)`: key/value text format (`k=v` style).
  - `NewJSON(...)`: strict JSON output.
- Also exposes reusable `Formatter` for embedding in custom sinks.

**Important symbols / configuration**
- `Options`: controls behavior (`LogCaller`, `LogCallerFunc`, `LogTimestamp`, `TimestampFormat`, `LogInfoLevel`, `Verbosity`, hooks, `MaxLogDepth`).
- `MessageClass` (`None`, `All`, `Info`, `Error`): filters caller annotation policy by message type.
- `Formatter`: stateful renderer (name prefix, saved values, call depth, slog groups).
- `FormatInfo` / `FormatError`: assemble built-ins (`msg`, optional `ts`, `caller`, `level`, `error`) + user args.
- Hooks:
  - `RenderBuiltinsHook`
  - `RenderValuesHook`
  - `RenderArgsHook`
- `PseudoStruct`: lets arbitrary kv pairs render like a struct/object.
- Safety helpers: `sanitize`, `nonStringKey`, `noValue`, panic-safe invokers (`invokeMarshaler`, `invokeStringer`, `invokeError`).

**Dependencies**
- Stdlib heavy use: `bytes`, `reflect`, `runtime`, `encoding/json`, `encoding`, `time`, `strconv`, `strings`, `fmt`, `filepath`.
- External API dependency: `github.com/go-logr/logr` interfaces (`LogSink`, `CallDepthLogSink`, `Marshaler`, runtime info).

**Integration role**
- Acts as an adapter between generic `logr.Logger` calls and arbitrary output functions (`write func(prefix,args string)`).
- Supports both structured output styles without changing caller code.
- Pre-renders `WithValues` state for performance and reuses it in each log line.
- Handles call depth propagation (`WithCallDepth`, `Init`, `caller`) to keep source attribution correct through wrappers.

**Risks / edge cases**
- Reflection path is expensive (`prettyWithFlags` TODO notes perf hotspot).
- Map iteration order is unsorted: log output order nondeterministic.
- Hook functions can mutate content and potentially leak/redact incorrectly if misused.
- Non-string keys and odd kv arity are auto-repaired, which may hide caller bugs.
- `MaxLogDepth` truncates deeply nested data with placeholder string (possible observability loss).
- Caller info and timestamp add overhead.
- `error` in `FormatError` is reduced to `err.Error()` string (structured error fields lost).

**Study notes**
- Key design: “sanitize then flatten” for robustness with minimal per-entry overhead.
- Dual-format abstraction via `outputFormat` and `comma/colon/quoted` helpers is central.
- `json.RawMessage` special-case in JSON mode avoids byte-slice numeric dump.
- Embedded anonymous struct fields are inlined unless JSON tag sets explicit name.
- Panic-protected interface calls make logging resilient to buggy `String()` / `Error()` / `MarshalLog()` implementations.

---

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/go-logr/logr/funcr/slogsink.go`

**Purpose**
- Go 1.21+ bridge from `log/slog` records into `funcr`/`logr` sink (`logr.SlogSink` implementation on `fnlogger`).

**Important symbols / configuration**
- Build tag: `//go:build go1.21` (compiled only with Go 1.21+).
- `Handle(context.Context, slog.Record)`: converts slog attrs to logr kv pairs, maps levels, emits via `Info`/`Error`.
- `WithAttrs([]slog.Attr)`: converts and persists attrs as sink values.
- `WithGroup(name string)`: maps slog grouping to formatter group stack (`startGroup`).
- `attrToKVs(...)`: recursively converts slog groups; inlines unnamed groups, wraps named groups as `PseudoStruct`.
- `extraSlogSinkDepth = 3`: adjusts stack depth to offset slog + adapter frames.
- `levelFromSlog`: converts slog levels to non-negative logr V-levels (`result := -level`, clamped at 0).

**Dependencies**
- Stdlib: `context`, `log/slog`.
- External: `github.com/go-logr/logr` (for `SlogSink` interface compatibility).

**Integration role**
- Enables using `funcr` logger as a backend for slog handlers and grouped attrs while preserving structured output behavior from `Formatter`.
- Reuses existing `fnlogger` methods rather than duplicating formatting logic.

**Risks / edge cases**
- Level mapping is lossy by design for negative V semantics; warnings and above may collapse to V0.
- Error detection uses `record.Level >= slog.LevelError`; no automatic extraction of dedicated error object unless present in attrs.
- Group handling depends on recursive `attrToKVs`; malformed/complex attr trees may increase allocation/CPU.
- Correct caller attribution depends on fixed `extraSlogSinkDepth`; wrapper stacks beyond expected depth may still misattribute.

**Study notes**
- This file is a thin compatibility layer; most behavior inherits from `funcr.go`.
- `PseudoStruct` is the key glue for representing slog groups in logr-style kv lists.
- The conversion path intentionally avoids introducing new output semantics; it funnels all records through existing `Info`/`Error` formatting.

