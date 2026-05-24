# Research: sources/virtualization-containers/moby/vendor/github.com/go-logr/logr/funcr/slogsink.go

Source group: `group-033316-2e2c08663d1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/go-logr/logr/funcr/funcr.go`

**Purpose**
- Core `funcr` implementation for `go-logr`: builds a `logr.LogSink` (`fnlogger`) backed by user-provided write funcs.
- Provides configurable structured formatting in either key-value (`k=v`) or strict JSON mode.
- Handles log metadata (timestamp, caller, level), saved context (`WithValues`, names), and value serialization.

**Important symbols / configuration**
- Constructors: `New`, `NewJSON`, `NewFormatter`, `NewFormatterJSON`.
- Sink + interface glue: `fnlogger` implements `logr.LogSink`, `logr.CallDepthLogSink`, and custom `Underlier`.
- `Options` controls behavior:
  - `LogCaller`, `LogCallerFunc`, `LogTimestamp`, `TimestampFormat`
  - `LogInfoLevel`, `Verbosity`, `MaxLogDepth`
  - Mutation hooks: `RenderBuiltinsHook`, `RenderValuesHook`, `RenderArgsHook`
- Formatting pipeline:
  - `FormatInfo` / `FormatError` assemble built-ins.
  - `render` + `flatten` combine built-ins, groups, saved values, call args.
  - `prettyWithFlags` recursively serializes values (fast paths + reflect fallback).
- Safety helpers: `sanitize`, `nonStringKey`, panic-safe `invokeMarshaler` / `invokeStringer` / `invokeError`.
- Caller attribution: `caller()` uses `runtime.Caller` and accumulated call depth.

**Dependencies**
- Stdlib-heavy: `bytes`, `reflect`, `runtime`, `encoding/json`, `encoding`, `time`, `strconv`, `strings`, `filepath`.
- External: `github.com/go-logr/logr`.

**Integration role (in Moby vendor tree)**
- Acts as a vendored logging formatter/sink utility that can adapt Moby/component logging to arbitrary outputs while preserving structured fields.
- Enables compatibility with both classic `logr` patterns and richer structured values/tags from upstream libraries.

**Risks / caveats**
- Reflection-based serialization (`prettyWithFlags`) is explicitly a performance hotspot.
- Map key iteration is unsorted for performance, so output order is non-deterministic.
- Hook functions can mutate/redact fields but also introduce inconsistency if misused.
- Depth-limited recursion (`MaxLogDepth`) prevents runaway nesting but may truncate diagnostic detail.
- Non-string keys and odd kv lengths are auto-repaired (`<non-string-key: ...>`, `<no-value>`), which may hide caller bugs.

**Study notes**
- `AddValues` pre-renders saved values (`valuesStr`) for per-log performance.
- JSON mode records logger name as `"logger"` field instead of prefix text.
- Group support (`startGroup`, `renderGroup`) is mainly for `slog` compatibility but reused in generic rendering.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/go-logr/logr/funcr/slogsink.go`

**Purpose**
- Go 1.21+ adapter layer implementing `logr.SlogSink` on top of `fnlogger`.
- Bridges `log/slog` records/attrs/groups into `funcr`’s logr-style key-value pipeline.

**Important symbols / configuration**
- Build constraint: `//go:build go1.21`.
- `Handle`: converts `slog.Record` attrs via `attrToKVs`, maps level, emits via `Info`/`Error`.
- `WithAttrs`: converts and stores attrs through `AddValues`.
- `WithGroup`: opens nested group scope using formatter `startGroup`.
- `attrToKVs`: recursively handles slog groups; unnamed group attrs are inlined, named groups become `PseudoStruct`.
- `levelFromSlog`: transforms slog level to non-negative logr V-level (`-level`, floored at `0`).
- `extraSlogSinkDepth = 3`: adjusts caller attribution to account for slog + adapter frames.

**Dependencies**
- Stdlib: `context`, `log/slog`.
- External: `github.com/go-logr/logr` plus local `funcr` types (`fnlogger`, `PseudoStruct`).

**Integration role (in Moby vendor tree)**
- Provides compatibility path for components using Go’s `slog` API while still logging through vendored logr/funcr infrastructure.
- Preserves grouping and attribute semantics when crossing from `slog` into existing logr-based sinks.

**Risks / caveats**
- Level translation semantics are lossy for positive slog levels (all clamp to `0` minimum after negation logic).
- Caller depth is fixed constant; wrapper stack changes could skew caller file/line attribution.
- Attr conversion drops attrs with empty keys unless they are groups (where inlining rules apply).

**Study notes**
- Error routing is based on `record.Level >= slog.LevelError`.
- Adapter design keeps serialization policy centralized in `funcr.go` (no duplicate formatting logic here).

