# Research: sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/unstable/unmarshaler.go

Source group: `group-028949-50c5df3191a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/unstable/ast.go`
- **Purpose**: Defines the in-memory AST node model and traversal helpers (`Node`, `Iterator`, `Range`) for parsed TOML expressions.
- **Important symbols/configuration**:
  - `Node{Kind, Raw, Data, next, child, nodes}`: compact graph using slice indices (`next`/`child`) plus back-reference for navigation.
  - `Iterator.Next/Node/IsLast`: sequential child/sibling traversal.
  - `Node.Key()` supports only `KeyValue`, `Table`, `ArrayTable`; panics on misuse.
  - `Node.Value()` assumes `KeyValue` layout (`first child = value`, then key chain).
- **Dependencies**: `errors`, `fmt`; relies on `Kind` enum and builder/parser wiring that sets `nodes`.
- **Integration role**: Core read API used by higher-level parse consumers to inspect top-level expressions and nested keys/values without reparsing raw bytes.
- **Risks**:
  - Multiple panic paths if AST shape invariants are broken or wrong `Kind` API used.
  - `Node` pointers depend on backing slice lifetime; unsafe if used after parser moves/reset.
- **Study notes**: Internal representation is adjacency-list-like; learn `child + next` traversal first, then `KeyValue` special ordering.

### `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/unstable/builder.go`
- **Purpose**: Mutable AST constructor used during parsing; produces immutable `root` once expression parse completes.
- **Important symbols/configuration**:
  - `reference` (`int`) with `invalidReference = -1`.
  - `Push`, `PushAndChain`, `AttachChild`, `Chain` establish node graph links.
  - `Reset()` reuses node slice memory for low allocations.
- **Dependencies**: Internal only (`Node`, `root`).
- **Integration role**: Parser’s write-side companion; all parse routines emit nodes through this builder.
- **Risks**:
  - Index-based linking assumes small AST and valid refs; malformed logic can silently corrupt traversal.
  - Not concurrency-safe.
- **Study notes**: `PushAndChain` depends on `lastIdx`; parse routines must manage call order carefully.

### `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/unstable/doc.go`
- **Purpose**: Package contract marker: APIs are explicitly unstable (no backward-compatibility guarantee yet).
- **Important symbols/configuration**: Package comment only.
- **Dependencies**: None.
- **Integration role**: Signals downstream vendored users to treat this namespace as experimental.
- **Risks**: Upstream changes can break call sites across vendor updates.
- **Study notes**: Treat all public symbols here as low-stability integration points.

### `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/unstable/kind.go`
- **Purpose**: Enumerates TOML AST node kinds and stringification.
- **Important symbols/configuration**:
  - `Kind` constants include metadata (`Comment`, `Key`) and value/container/table categories.
  - `Kind.String()` exhaustive switch; panics for unknown values.
- **Dependencies**: `fmt`.
- **Integration role**: Type discriminator used across parser, AST navigation, and caller logic.
- **Risks**: Panic on invalid/unknown enum value; callers should avoid unchecked integer conversions.
- **Study notes**: Distinguish top-level constructs (`Table`, `ArrayTable`, `KeyValue`) from value constructs (`Array`, `InlineTable`, scalars).

### `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/unstable/parser.go`
- **Purpose**: Incremental parser producing one top-level TOML expression AST at a time, with raw-range mapping to source bytes.
- **Important symbols/configuration**:
  - `Parser{data,left,builder,ref,err,first,KeepComments}` state machine.
  - Lifecycle: `Reset` -> repeated `NextExpression` -> `Expression` + `Error`.
  - `ParserError{Highlight,Message,Key}` with `NewParserError`.
  - Source mapping: `Range`, `Raw`, `Shape`, `Position`.
  - Parse routines for tables, key-values, arrays, inline tables, strings, numerics, date/time.
  - `KeepComments` controls whether comments become AST nodes.
- **Dependencies**: `bytes`, `fmt`, `reflect`, `unicode`, and `internal/characters` UTF-8 validators.
- **Integration role**: Low-level engine behind unstable TOML AST access; bridges raw text and structured nodes while preserving byte spans.
- **Risks**:
  - AST/node pointers and `ParserError.Highlight` tied to parser input buffer lifetime/reset.
  - API misuse can panic (e.g., using nodes after advancing/reset).
  - Some numeric/date recognition is scan-based and permissive during tokenization; semantic validation may be deferred.
  - Not thread-safe/stateful.
- **Study notes**:
  - Key invariant: in `KeyValue`, parser chains `value -> key1 -> key2...` and attaches value as first child.
  - `rangeOfToken`/`subsliceOffset` are central for accurate source diagnostics.

### `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/unstable/scanner.go`
- **Purpose**: Token-level scanners used by parser for lexical recognition (strings, comments, whitespace, literals, delimiters).
- **Important symbols/configuration**:
  - `scanFollows*` helpers for fixed keywords/delimiters.
  - Key scanners: `scanBasicString`, `scanMultilineBasicString`, `scanLiteralString`, `scanMultilineLiteralString`.
  - Structural scanners: `scanWhitespace`, `scanComment`, `scanWindowsNewline`, `scanUnquotedKey`.
- **Dependencies**: `internal/characters` for UTF-8 validation.
- **Integration role**: Parser delegates byte-walking here; scanner returns token/rest slices and errors, enabling zero-copy-ish parsing.
- **Risks**:
  - Strict CRLF handling (`\r` requires `\n`) may surface platform-specific input issues.
  - Returns slices into original buffer; lifetime/immutability assumptions propagate upward.
- **Study notes**: Scanner intentionally validates framing/termination and basic legality; parser layers semantic interpretation on top.

### `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/unstable/unmarshaler.go`
- **Purpose**: Defines unstable unmarshaler extension point and raw TOML capture type.
- **Important symbols/configuration**:
  - `Unmarshaler` interface: `UnmarshalTOML(data []byte) error`.
  - `RawMessage []byte` implementing `UnmarshalTOML` via defensive copy.
- **Dependencies**: None.
- **Integration role**: Hook for decoder-side custom handling; enables deferred decode or raw section capture (including adjusted table bytes per comment).
- **Risks**:
  - Interface semantics depend on decoder behavior outside this file.
  - Consumers must handle potentially large raw payloads.
- **Study notes**: `RawMessage` copy pattern (`append((*m)[0:0], data...)`) avoids aliasing parser/decoder buffers.

