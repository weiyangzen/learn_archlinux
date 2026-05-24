# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasmdebug/debug.go

Source group: `group-034025-ce5f5c123484`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasmdebug/debug.go`

**Purpose**
- Provides consistent WASM-facing naming/signature formatting and panic/error wrapping with WASM stack traces.
- Bridges recovered Go panics/errors into structured errors suitable for wazero runtime reporting.

**Important symbols / configuration**
- `FuncName(moduleName, funcName, funcIdx)`:
  - Canonical key format: `module.func`.
  - Fallback when function name missing: `module.$<funcIdx>` (important for TinyGo-like binaries).
- `signature(funcName, paramTypes, resultTypes)`:
  - Go-like rendering for function signatures from `api.ValueType`.
  - Handles multiple results defensively even if unusual.
- `ErrorBuilder` interface:
  - `AddFrame(...)` collects frame + optional source lines.
  - `FromRecovered(recovered)` converts recovered panic value into final `error`.
- `stackTrace` implementation:
  - Stores `lines []string`, tracks `frameCount`.
- `MaxFrames = 30`:
  - Hard cap to prevent unbounded trace growth; appends omission marker at limit.
- `GoRuntimeErrorTracePrefix`:
  - Stable prefix for appended Go runtime trace when panic is a `runtime.Error` (exported for tests).

**Dependencies**
- Stdlib: `fmt`, `runtime`, `runtime/debug`, `strconv`, `strings`.
- wazero internals:
  - `api` for value type names.
  - `wasmruntime.Error` to classify internal wasm errors.
  - `sys.ExitError` pass-through (not wrapped).

**Integration role**
- Used by execution/recovery paths to produce deterministic, searchable error text and stack frames across modules.
- Ensures host panics, runtime faults, and wasm-runtime errors are distinguished while preserving call context.

**Risks / edge cases**
- If no frames were added, formatted messages still include stack trace section but may be effectively empty.
- `runtime.Error` path includes full Go stack (`debug.Stack()`), which is useful but verbose and may expose host internals.
- Frame cap (`30`) may hide deep recursion context.

**Study notes**
- Error classification order matters: `*sys.ExitError` is intentionally exempt from wrapping.
- Signature rendering and `FuncName` are likely relied on by tests/log parsers; string format stability is important.
- The disabled `if false { debug.PrintStack() }` suggests a debugging hook kept intentionally inert.

---

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasmdebug/dwarf.go`

**Purpose**
- Resolves Wasm instruction offsets to source line metadata via DWARF, including inline-call chains.
- Supplies line annotations for stack frames used by debug/error reporting.

**Important symbols / configuration**
- `DWARFLines`:
  - Holds `*dwarf.Data`.
  - Caches parsed/sorted line entries per compilation-unit offset: `linesPerEntry map[dwarf.Offset][]line`.
  - Guarded by `mux sync.Mutex` for concurrent calls.
- `NewDWARFLines(d *dwarf.Data)`:
  - Returns `nil` if no DWARF data.
- `isTombstoneAddr(addr)`:
  - Filters invalid linker tombstone ranges (`-1`, `-2`, and `0` via int32 cast behavior).
- `Line(instructionOffset uint64) []string`:
  - Finds matching compile unit and inlined subroutines by range containment.
  - Builds/sorts CU line table once (cache), then binary-searches address.
  - Emits primary location plus inlined call-site chain, formatted with `formatLine`.
- `formatLine(prefix, fileName, line, col, inlined)`:
  - Standardized output `file[:line[:col]]` plus ` (inlined)` marker.

**Dependencies**
- Stdlib: `debug/dwarf`, `errors`, `fmt`, `io`, `sort`, `strings`, `sync`.
- No external package dependencies in this file.

**Integration role**
- Feeds source snippets/locations into higher-level stack trace assembly (`debug.go`’s `AddFrame(..., sources)`).
- Improves debuggability for optimized/inlined Wasm builds where raw function frames are insufficient.

**Risks / edge cases**
- Global mutex serializes all lookups per `DWARFLines` instance; safe but can become contention-heavy under many concurrent faults.
- Returns empty on many malformed/incomplete DWARF situations (best-effort behavior, low noisiness but lower observability).
- Panics if cached `LineReaderPos` becomes invalid (`BUG` sentinel), indicating internal assumption violation.
- Tombstone handling is applied to range scanning but not explicitly to cached line entries (`TODO` notes possible gap).
- Inline metadata can short-circuit to empty if `AttrCallFile` missing/out-of-range.

**Study notes**
- Important design choice: avoids `LineReader.SeekPC` due to ordering assumptions that fail for some producers (e.g., Zig interleaving); instead reads all entries then sorts.
- Inline routine traversal reverses collected order to present call chain from outer caller toward innermost/origin semantics.
- Prefix alignment (`0x...: ` then spaces) keeps multiline inline traces readable and grep-friendly.

