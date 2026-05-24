# Research: sources/virtualization-containers/containerd/vendor/sigs.k8s.io/json/internal/golang/encoding/json/kubernetes_patch.go

Source group: `group-029425-6d79f152c453`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `decode.go`
- **Purpose**: Core JSON deserialization engine (`Unmarshal` + `decodeState`) for reflection-based decode into Go values.
- **Important symbols/config**:
  - `Unmarshal(data, v, opts...)`: validates syntax first (`checkValid`) then decodes.
  - `decodeState`: holds scanner state, flags (`useNumber`, `disallowUnknownFields`, `caseSensitive`, `preserveInts`, `disallowDuplicateFields`), and deferred errors.
  - `indirect(...)`: pointer/interface walk that discovers `Unmarshaler` / `encoding.TextUnmarshaler`.
  - `array`, `object`, `literalStore`: main type-specific decode paths.
  - `convertNumber`: `Number` vs `float64`, plus Kubernetes `preserveInts` behavior.
- **Dependencies**: `scanner.go` tokenizer states, `fold.go` case-folded field matching, `kubernetes_patch.go` strict error helpers/options, reflection and strconv/base64.
- **Integration role**: Main decode runtime used by both package-level `Unmarshal` and `Decoder.Decode` (`stream.go`).
- **Risks**:
  - Heavy reflection path can be expensive on deep/large payloads.
  - Silent partial decode model (`saveError`) can leave partially-mutated targets before returning.
  - `,string` tag misuse and map key conversions are common failure points.
  - Duplicate/unknown-field checks are opt-in and capped (strict errors max 100).
- **Study notes**:
  - Trace flow: `unmarshal -> value -> object/array/literalStore`.
  - Understand strict path stack (`strictFieldStack`) for field-path errors.
  - Note panic guards (`phasePanicMsg`) indicate internal parser-state corruption assumptions.

## `encode.go`
- **Purpose**: Core JSON serialization engine (`Marshal`, encoder dispatch, struct/map/slice encoders).
- **Important symbols/config**:
  - `Marshal`, `MarshalIndent`.
  - `encodeState` with pooled buffers and cycle detection (`ptrLevel`, `ptrSeen`).
  - `typeEncoder` cache (`sync.Map`) + recursive bootstrap with `WaitGroup`.
  - `newTypeEncoder`: dispatch by interfaces (`Marshaler`, `TextMarshaler`) then kind.
  - `typeFields`/`cachedTypeFields`: struct field discovery, tag handling (`omitempty`, `omitzero`, `string`), embedding conflict rules.
  - `appendString`: escaping and UTF-8 coercion; HTML-safe behavior tied to `escapeHTML`.
- **Dependencies**: `tags.go` (`parseTag`), `fold.go` (folded names), `tables.go` (safe char tables), `indent.go` (`appendIndent` via `MarshalIndent`).
- **Integration role**: Shared serialization backend for `Marshal` and `Encoder.Encode`.
- **Risks**:
  - Reflection and field-cache warmup costs on first-use types.
  - Cycle detection starts only after deep pointer nesting threshold (1000); edge-case behavior under pathological graphs.
  - `omitzero` + custom `IsZero` has subtle nil/interface/pointer handling.
- **Study notes**:
  - Focus on encoder construction pipeline: `typeEncoder -> newTypeEncoder -> kind encoder`.
  - Review map key normalization (`resolveKeyName`) and deterministic key sorting.

## `fold.go`
- **Purpose**: Case-folding utilities for case-insensitive field-name matching equivalent to `bytes.EqualFold`.
- **Important symbols/config**:
  - `foldName`, `appendFoldedName`, `foldRune`.
- **Dependencies**: Unicode folding (`unicode.SimpleFold`), UTF-8 decoding.
- **Integration role**: Supports field lookup maps in struct decoding/encoding metadata.
- **Risks**:
  - Unicode fold behavior can be non-obvious for non-ASCII keys.
- **Study notes**:
  - Compare folded-name map behavior with `caseSensitive` option in decode path.

## `fuzz.go`
- **Purpose**: Fuzz harness (`//go:build gofuzz`) for round-trip robustness of unmarshal/marshal/unmarshal.
- **Important symbols/config**:
  - `Fuzz(data []byte)`: tries decode targets `*any`, `*map[string]any`, `*[]any`.
- **Dependencies**: package `Unmarshal`/`Marshal`.
- **Integration role**: Testing-only entrypoint; not production runtime.
- **Risks**:
  - Panics deliberately on unexpected marshal/unmarshal errors to surface bugs.
- **Study notes**:
  - Useful for understanding invariants expected by the package (valid decode should re-encode and decode again).

## `indent.go`
- **Purpose**: JSON post-processing utilities: HTML escaping, compaction, and pretty indentation.
- **Important symbols/config**:
  - `HTMLEscape`, `Compact`, `Indent`.
  - Internal `appendCompact`, `appendIndent`, `indentGrowthFactor`.
- **Dependencies**: `scanner.go` state machine for syntax-aware compaction/indent.
- **Integration role**:
  - `MarshalIndent` and `Encoder` indentation path rely on these helpers.
  - HTML escaping reused by string encoding safety model.
- **Risks**:
  - These functions preserve/alter whitespace with specific rules; callers relying on exact formatting should verify.
- **Study notes**:
  - `appendIndent` is scanner-driven, not parser-tree-driven; important for performance characteristics.

## `kubernetes_patch.go`
- **Purpose**: Kubernetes-specific extensions layered on stdlib-like JSON implementation.
- **Important symbols/config**:
  - Type aliases to `encoding/json` error/data types (`UnmarshalTypeError`, `Number`, `RawMessage`, etc.).
  - `UnmarshalOpt` and option setters: `UseNumber`, `DisallowUnknownFields`, `CaseSensitive`, `PreserveInts`, `DisallowDuplicateFields`.
  - Strict error machinery: `strictError`, `UnmarshalStrictError`, stack/path builders.
- **Dependencies**: `decodeState` internals in `decode.go`; `Decoder` in `stream.go`.
- **Integration role**: Exposes non-stdlib decode controls and strict multi-error reporting used by Kubernetes consumers.
- **Risks**:
  - Behavioral divergence from stdlib `encoding/json` (case sensitivity, duplicate field handling, integer preservation).
  - Strict errors are deferred and bounded; consumers must handle `UnmarshalStrictError` explicitly.
- **Study notes**:
  - Treat this file as policy layer over core decode engine.

## `scanner.go`
- **Purpose**: Byte-wise JSON lexical/state machine used for validation and token boundary detection.
- **Important symbols/config**:
  - `scanner` struct with `step` function pointer state transitions.
  - Opcodes (`scanBeginObject`, `scanEndArray`, `scanError`, etc.) and parse states.
  - `Valid`, `checkValid`, `SyntaxError`.
  - `maxNestingDepth = 10000`.
- **Dependencies**: used by decode, stream decode, compact/indent.
- **Integration role**: foundational parser automaton across package; central to correctness and performance.
- **Risks**:
  - Handwritten FSM complexity; subtle regressions possible in edge literals/escapes.
  - Nesting-depth hard limit may reject extremely deep but otherwise valid inputs.
- **Study notes**:
  - Learn opcode contract first; many higher-level functions assume exact scanner transitions.

## `stream.go`
- **Purpose**: Streaming APIs (`Decoder`, `Encoder`) over `io.Reader`/`io.Writer`.
- **Important symbols/config**:
  - `Decoder.Decode`, `Token`, `More`, `Buffered`, `InputOffset`.
  - Internal buffering (`scanp`, `scanned`, `refill`, `readValue`) and token-state machine.
  - `Encoder.Encode`, `SetIndent`, `SetEscapeHTML`.
- **Dependencies**: `decodeState` (`decode.go`), `encodeState` (`encode.go`), scanner utilities.
- **Integration role**: Runtime interface for incremental JSON I/O beyond whole-buffer marshal/unmarshal.
- **Risks**:
  - Decoder may read beyond one value (documented buffering behavior).
  - Token/Decode mixed usage depends on correct token state progression.
  - Persistent `enc.err` / `dec.err` stickiness can short-circuit later operations.
- **Study notes**:
  - Distinguish value-mode decode vs token-mode parsing paths; they share state but have different invariants.

## `tables.go`
- **Purpose**: Static ASCII safety lookup tables for string escaping.
- **Important symbols/config**:
  - `safeSet`: standard JSON-safe ASCII.
  - `htmlSafeSet`: stricter set for embedding in HTML `<script>`.
- **Dependencies**: consumed by `appendString` in `encode.go`.
- **Integration role**: Hot-path micro-optimization for escaping decisions.
- **Risks**:
  - Any table mistake impacts output correctness/security.
- **Study notes**:
  - Compare differences (`<`, `>`, `&`) to understand `escapeHTML` effect.

## `tags.go`
- **Purpose**: Parsing and querying struct `json` tag components.
- **Important symbols/config**:
  - `parseTag(tag) -> (name, tagOptions)`.
  - `tagOptions.Contains(optionName)`.
- **Dependencies**: used by field discovery in `encode.go` (and related struct metadata logic).
- **Integration role**: Small utility but critical to honoring tag-driven behavior.
- **Risks**:
  - Minimal parser: relies on comma-splitting conventions; malformed tags degrade to defaults.
- **Study notes**:
  - Straightforward helper; main complexity lives in consumers (`typeFields`).

