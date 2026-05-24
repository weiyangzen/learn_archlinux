# Research: sources/virtualization-containers/podman/vendor/github.com/go-logr/logr/funcr/slogsink.go

Source group: `group-035253-c9635ace52c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/go-logr/logr/funcr/funcr.go`

- **Purpose:** Core `funcr` implementation of `logr.LogSink` plus reusable `Formatter` for structured log rendering in either key=value style or strict JSON. It handles names, persistent values, call depth, caller/timestamp metadata, and value serialization.
- **Important symbols/configuration:**
- `New`, `NewJSON`: construct `logr.Logger` backed by arbitrary write funcs.
- `Options`: controls caller/timestamp emission, level key, verbosity, render hooks, max recursive log depth.
- `Formatter`: stateful renderer (`prefix`, saved values, group stack, call depth, options).
- `FormatInfo` / `FormatError`: build built-in fields (`msg`, `error`, `ts`, `caller`, optional level) then call `render`.
- `prettyWithFlags`: main serializer; supports `logr.Marshaler`, `fmt.Stringer`, `error`, structs with JSON tags (except `"string"`), maps/slices, `PseudoStruct`, recursion limit.
- `sanitize` / `flatten`: enforce even kv pairs and string keys (replace invalid keys with marker strings).
- `Caller` + `caller()`: stack attribution with optional function name.
- `AddValues`: pre-renders saved kvs for reuse on each log call.
- **Dependencies:** stdlib `bytes`, `reflect`, `runtime`, `time`, `encoding/json`, `encoding`, `strconv`, `strings`, `path/filepath`, plus `github.com/go-logr/logr`.
- **Integration role:** This is the vendor logging formatter/sink Podman can use (directly or through libraries) to bridge `logr` calls into plain-function outputs while preserving structured metadata and compatible serialization.
- **Risks/edge cases:**
- Performance hot spot is reflection-based `prettyWithFlags`; large/deep objects can be expensive.
- Map key iteration is intentionally unsorted, so output order is nondeterministic.
- Hooks (`Render*Hook`) can mutate/reshape kv data; bad hooks can break expected fields or leak sensitive data.
- Caller accuracy depends on `AddCallDepth` discipline across wrappers.
- Non-string keys and odd kv lengths are coerced, potentially hiding caller mistakes.
- **Study notes:**
- Value-receiver sink methods (`WithName`, `WithValues`, `WithCallDepth`) copy logger state, preserving immutability semantics expected by `logr`.
- Panic-safe wrappers (`invokeMarshaler`, `invokeStringer`, `invokeError`) prevent logging from crashing callers.
- Group support exists in `Formatter` and is consumed by the `slog` bridge file.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/go-logr/logr/funcr/slogsink.go`

- **Purpose:** Go 1.21+ adapter implementing `logr.SlogSink` on top of `fnlogger`, enabling `log/slog` records to flow through `funcr`.
- **Important symbols/configuration:**
- Build tag `//go:build go1.21` gates this file to environments with `log/slog`.
- `Handle`: converts `slog.Record` attrs to logr kvs, maps level, forwards to `Info`/`Error`.
- `WithAttrs`: converts and stores slog attrs via `AddValues`.
- `WithGroup`: opens nested group scope via `startGroup`.
- `attrToKVs`: recursively flattens/encodes `slog.Attr`, representing named groups as `PseudoStruct`; unnamed groups are inlined.
- `extraSlogSinkDepth = 3`: adjusts caller attribution to account for slog and sink stack frames.
- `levelFromSlog`: converts slog levels to non-negative logr verbosity (`-level`, floor at 0).
- **Dependencies:** stdlib `context`, `log/slog`, and `github.com/go-logr/logr`.
- **Integration role:** Compatibility bridge so code using `slog` can reuse the same `funcr` formatting/output pipeline and hooks as native `logr`.
- **Risks/edge cases:**
- Level translation is lossy for negative resulting verbosity (clamped to 0), which can change filtering semantics.
- Incorrect depth constants would misattribute caller file/line.
- Attr conversion drops attrs with empty keys unless they are groups to inline, matching slog behavior but surprising if misused.
- **Study notes:**
- Group handling is tightly coupled to `Formatter`’s `groupName/groups/valuesStr` pipeline from `funcr.go`.
- `Handle` always returns `nil`; upstream error signaling from write path is not represented here.

