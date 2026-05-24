# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasmdebug/debug.go

Source group: `group-029020-dfb015365164`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasmdebug/debug.go`

**Purpose**
- Provides consistent naming and error formatting utilities for Wasm execution/debug paths.
- Builds user-facing wasm stack traces and wraps recovered panics/errors with contextual information.

**Important symbols / configuration**
- `FuncName(moduleName, funcName, funcIdx)`:
  - Canonical key format: `module.func`.
  - Falls back to `module.$<funcIdx>` when no debug name exists.
- `signature(funcName, paramTypes, resultTypes)`:
  - Formats function signatures from `api.ValueType` arrays.
  - Tolerates multiple results even if unusual/invalid in some contexts.
- `ErrorBuilder` interface:
  - `AddFrame(...)` accumulates wasm frames plus optional source lines.
  - `FromRecovered(recovered)` classifies and formats panic/error outputs.
- `stackTrace` implementation:
  - Stores `lines` and `frameCount`.
  - `MaxFrames = 30` truncation guard.
- `GoRuntimeErrorTracePrefix`:
  - Stable marker before appended Go runtime stack trace (test-visible constant).

**Dependencies**
- Stdlib: `fmt`, `runtime`, `runtime/debug`, `strconv`, `strings`.
- Wazero internals: `api`, `wasmruntime`, `sys`.
- Design note in file: avoids importing `wasm` to prevent cyclic dependency.

**Integration role**
- Called by execution/recovery paths to normalize function identifiers and stack output.
- Bridges wasm-level diagnostics with host Go panic/error handling.
- Distinguishes:
  - `*sys.ExitError` passthrough (no wrap),
  - `*wasmruntime.Error` as internal wasm error,
  - `runtime.Error` with full Go stack included,
  - generic `error`/non-error panic values with recovery suffix.

**Risks / edge cases**
- Hard cap (`MaxFrames`) can hide deep-call detail.
- Signature strings omit parameter names (`TODO`), reducing readability.
- Runtime error path includes full Go stack (`debug.Stack()`), potentially verbose/sensitive.
- Formatting depends on upstream `api.ValueTypeName` consistency.

**Study notes**
- Read this with wasm call-stack construction sites to see frame ordering assumptions.
- Validate how `sources []string` is populated; this file only appends and indents.
- `if false { debug.PrintStack() }` is a dormant debug hook (no runtime effect).

---

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasmdebug/dwarf.go`

**Purpose**
- Resolves instruction offsets to source lines via DWARF metadata, including inline-call context.
- Produces formatted line strings suitable for wasm stack trace augmentation.

**Important symbols / configuration**
- `DWARFLines`:
  - Holds `*dwarf.Data`, cache `linesPerEntry map[dwarf.Offset][]line`, and `sync.Mutex`.
- `line`:
  - Cached pair of instruction address and `dwarf.LineReaderPos`.
- `NewDWARFLines(d)`:
  - Nil-safe constructor (`nil` input returns `nil`).
- `isTombstoneAddr(addr)`:
  - Filters invalid/tombstone addresses (`-1`, `-2`, and `0` as `1<<32` artifact coverage).
- `Line(instructionOffset)`:
  - Finds containing `CompileUnit` and relevant `InlinedSubroutine` entries.
  - Builds/sorts per-CU line cache instead of `SeekPC` due to non-monotonic line tables in some toolchains.
  - Binary-searches for exact or nearest-previous address mapping.
  - Emits primary line plus inline-call chain (with `(inlined)` markers).
- `formatLine(...)`:
  - Renders `prefix + file[:line[:col]]` and optional inline suffix.

**Dependencies**
- Stdlib: `debug/dwarf`, `errors`, `fmt`, `io`, `sort`, `strings`, `sync`.
- No external non-stdlib imports in this file.

**Integration role**
- Supplies source-location strings likely consumed by `ErrorBuilder.AddFrame(..., sources)` in `debug.go`.
- Enables richer wasm trace output, especially for optimized code with inlining.

**Risks / edge cases**
- Global mutex serializes all `Line` lookups per `DWARFLines` instance; safe but could contend under heavy fault concurrency.
- Returns empty on many malformed/missing DWARF conditions (quiet failure mode).
- Panics if cached `LineReaderPos` becomes invalid (`BUG` guard), indicating internal cache logic inconsistency.
- Inline metadata assumptions (`AttrCallFile` index validity) are guarded; invalid data truncates output.

**Study notes**
- Key rationale: avoids `debug/dwarf` `SeekPC` assumptions about sorted entries; supports interleaved-emission languages (e.g., Zig).
- Cache key is CU offset (`cu.Offset`), so repeated lookups in same CU become cheaper.
- Inline chain order is intentionally reversed to report call origin path coherently.

