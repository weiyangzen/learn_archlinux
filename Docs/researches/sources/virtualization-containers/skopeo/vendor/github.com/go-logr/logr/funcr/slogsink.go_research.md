# Research: sources/virtualization-containers/skopeo/vendor/github.com/go-logr/logr/funcr/slogsink.go

Source group: `group-037304-d742cc20a923`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/go-logr/logr/funcr/funcr.go`

**Purpose**
- Implements `go-logr` `LogSink` using a user-supplied write function.
- Provides two output modes: key/value text (`New`, `NewFormatter`) and strict JSON (`NewJSON`, `NewFormatterJSON`).
- Centralizes structured value rendering, caller/timestamp enrichment, and `WithValues`/name/call-depth behavior.

**Important symbols and configuration**
- `Options`: controls caller logging (`LogCaller`, `LogCallerFunc`), timestamps (`LogTimestamp`, `TimestampFormat`), verbosity (`Verbosity`), info-level key (`LogInfoLevel`), hooks (`RenderBuiltinsHook`, `RenderValuesHook`, `RenderArgsHook`), recursion limit (`MaxLogDepth`).
- `fnlogger`: `logr.LogSink` implementation that delegates formatting to `Formatter` and output to `write`.
- `Formatter`: stateful formatter with saved prefix/values/group stack, methods like `FormatInfo`, `FormatError`, `AddValues`, `AddName`, `AddCallDepth`, `Enabled`.
- `prettyWithFlags`: core serializer handling primitives, `logr.Marshaler`, `fmt.Stringer`, `error`, structs with JSON tags, maps/slices, pointers/interfaces, and depth limiting.
- `Caller`: structured caller info used when caller logging is enabled.
- Constants/defaults: `defaultTimestampFormat`, `defaultMaxLogDepth`, `noValue`.

**Dependencies**
- External: `github.com/go-logr/logr`.
- Stdlib: `bytes`, `encoding`, `encoding/json`, `fmt`, `path/filepath`, `reflect`, `runtime`, `strconv`, `strings`, `time`.

**Integration role**
- Vendored as a generic adapter so surrounding code can emit structured logs through `logr` while choosing sink/output shape without depending on a concrete logging backend.
- `Formatter` can be embedded in custom sinks, so this file is both default implementation and extension point.

**Risks / caveats**
- Reflection-heavy serialization (`prettyWithFlags`) is explicitly noted as a perf hotspot.
- Map key order is not sorted, so output ordering is non-deterministic.
- Hook functions can mutate/sanitize KV lists; misuse can alter expected fields.
- Panic recovery in marshaler/stringer/error conversion prevents crashes but can mask underlying bugs.
- Caller attribution depends on depth math (`AddCallDepth`, runtime stack), so wrapper layers can misattribute if depth isn’t adjusted.
- Non-string keys and odd-length KV lists are auto-corrected (`<non-string-key: ...>`, `<no-value>`), which can hide caller mistakes.

**Study notes**
- Read flow in order: `FormatInfo/Error` -> `render` -> `flatten`/`renderGroup` -> `prettyWithFlags`.
- Compare JSON vs key/value behavior via `comma()`, `colon()`, `quoted()`.
- Focus on how `AddValues` pre-renders and caches `valuesStr` for per-call efficiency.

---

## `sources/virtualization-containers/skopeo/vendor/github.com/go-logr/logr/funcr/slogsink.go`

**Purpose**
- Adds Go 1.21 `slog` interoperability for `fnlogger` by implementing `logr.SlogSink`.
- Converts `slog.Record`/`slog.Attr` into logr-style key/value pairs and forwards to existing `Info`/`Error` paths.

**Important symbols and configuration**
- Build tag: `//go:build go1.21` (only compiled with Go 1.21+).
- `Handle`: translates record attrs, maps level, applies extra call-depth, writes as info/error.
- `WithAttrs`: converts and stores attrs via `AddValues`.
- `WithGroup`: opens formatter group scope via `startGroup`.
- `attrToKVs`: recursive group handling; unnamed slog groups are inlined, named groups become `PseudoStruct`.
- `levelFromSlog`: maps slog levels to non-negative logr V-levels by negating and clamping at 0.
- `extraSlogSinkDepth = 3`: compensates stack depth for slog wrapper frames.

**Dependencies**
- External: `github.com/go-logr/logr`.
- Stdlib: `context`, `log/slog`.

**Integration role**
- Bridge layer allowing code written against `slog` APIs to emit through the same vendored funcr/logr sink and formatting pipeline.
- Reuses `funcr.go` grouping and rendering behavior (`PseudoStruct`, `startGroup`, `Info`/`Error`).

**Risks / caveats**
- Level translation is lossy by design (negative results clamped to 0), which can compress severity distinctions.
- Correct caller reporting depends on fixed `extraSlogSinkDepth`; additional wrappers may still skew attribution.
- Attr conversion drops attrs with empty keys unless they are groups (per slog rules), which may surprise callers.

**Study notes**
- Verify mental model with the included level-mapping example comments.
- For debugging unexpected structured output, inspect `attrToKVs` group flattening/inlining first.

