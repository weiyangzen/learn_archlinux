# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/unstable/unmarshaler.go

Source group: `group-034975-03f402dc214a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/unstable/ast.go`
- **Purpose:** Defines the in-memory AST node model and traversal API (`Node`, `Iterator`) for TOML expressions parsed by the unstable parser.
- **Important symbols/config:** `Node{Kind, Raw, Data, next, child}`, `Range{Offset,Length}`, `Iterator.Next/IsLast/Node`, `Node.Key/Value/Children/Next/Child`.
- **Dependencies:** Uses `unsafe` plus internal `danger.Stride` for pointer arithmetic across a contiguous `[]Node` backing store.
- **Integration role:** Read-side surface for parser output; consumers iterate children/keys/values without knowing builder internals.
- **Risks:** Heavy reliance on offset correctness and memory layout; malformed link fields can panic or mis-traverse. `Key()` panics on wrong `Kind` or malformed child shape. `Valid()` only checks non-nil, not structural validity.
- **Study notes:** Child/key ordering is semantic: `KeyValue` stores value first, then dotted key nodes. `Raw` points into parser input; `Data` may be borrowed or allocated depending on parse path.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/unstable/builder.go`
- **Purpose:** Internal mutable AST constructor that appends nodes and wires relative `next`/`child` links.
- **Important symbols/config:** `root{nodes []Node}`, `builder{tree,lastIdx}`, `reference` (`invalidReference = -1`), methods `Push`, `PushAndChain`, `AttachChild`, `Chain`, `Reset`.
- **Dependencies:** Works with `ast.go` link encoding strategy (relative index deltas converted later via pointer stride).
- **Integration role:** Parser’s write-side assembly mechanism; `Parser.Expression()` returns nodes built here.
- **Risks:** No bounds/validity guards on `reference` usage; correctness depends on parser always passing valid references and call ordering. `PushAndChain` behavior depends on `lastIdx` state.
- **Study notes:** `root.Iterator()` exposes top-level iteration when a full tree exists; parser typically resets builder per expression, so most usage is expression-scoped.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/unstable/doc.go`
- **Purpose:** Package-level declaration and stability warning.
- **Important symbols/config:** Only package comment: APIs are explicitly outside backward-compatibility guarantees.
- **Dependencies:** None.
- **Integration role:** Signals vendored consumers should avoid hard-coupling to this API surface.
- **Risks:** Upgrade churn is expected; downstream code using `unstable` may break across go-toml versions.
- **Study notes:** Treat as internal/experimental despite being importable.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/unstable/kind.go`
- **Purpose:** Enumerates TOML node kinds and stringification.
- **Important symbols/config:** `Kind` enum includes meta (`Invalid`, `Comment`, `Key`), structural (`Table`, `ArrayTable`, `KeyValue`, `Array`, `InlineTable`), scalar/time types (`String`, `Bool`, `Float`, `Integer`, `LocalDate`, `LocalTime`, `LocalDateTime`, `DateTime`).
- **Dependencies:** `fmt` only for panic formatting in `String()`.
- **Integration role:** Primary type discriminator for parser output and AST consumers.
- **Risks:** `String()` panics on unknown enum values, so corrupted/unexpected `Kind` values are fail-fast.
- **Study notes:** `Invalid` is sentinel but `Node.Valid()` does not check `Kind`; validity is pointer-based in this package.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/unstable/parser.go`
- **Purpose:** Core tokenizer+parser orchestration that incrementally parses TOML top-level expressions into AST nodes.
- **Important symbols/config:** `Parser` state (`data`, `left`, `builder`, `ref`, `err`, `first`, `KeepComments`), iteration API (`Reset`, `NextExpression`, `Expression`, `Error`), source mapping (`Range`, `Raw`, `Shape`, `Position`), error type (`ParserError`).
- **Dependencies:** Internal helpers `characters` (UTF-8 validation), `danger` (subslice offsets), and scanner functions from `scanner.go`.
- **Integration role:** Main entry point for unstable AST parsing; emits one top-level expression at a time for streaming-like processing.
- **Risks:** Lifetime coupling to input slice (`Raw`/`Highlight` can dangle after reset/mutation), many panic paths if API contract violated (e.g., malformed AST assumptions), and strict newline sequencing (`parseNewline`) may surprise callers. Numeric/date scanning is permissive in token collection and defers some semantic strictness.
- **Study notes:** Comments are optional nodes gated by `KeepComments`; arrays/inline tables can include comment nodes in child chains. `KeyValue` child chain is intentionally `value -> key1 -> key2...`.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/unstable/scanner.go`
- **Purpose:** Low-level lexical scanners for tokens and delimiters (strings, comments, whitespace, booleans/special floats, keys, newlines).
- **Important symbols/config:** `scanBasicString`, `scanMultilineBasicString`, `scanLiteralString`, `scanMultilineLiteralString`, `scanComment`, `scanWhitespace`, `scanWindowsNewline`, plus pattern helpers (`scanFollows*`).
- **Dependencies:** `internal/characters` for UTF-8 rune-width validation.
- **Integration role:** Parser’s primitive token readers; parser layers semantic node construction and structure linking on top.
- **Risks:** Manual byte-index loops are error-prone; CRLF handling is strict and can reject malformed mixed endings. Escaping checks ensure balance but semantic escape interpretation occurs later in parser, splitting validation responsibility.
- **Study notes:** Scanners often return token slice + remaining slice without allocations, enabling parser zero-copy behavior where possible.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/unstable/unmarshaler.go`
- **Purpose:** Declares extension hook for custom decode behavior from unstable AST nodes.
- **Important symbols/config:** `type Unmarshaler interface { UnmarshalTOML(value *Node) error }`.
- **Dependencies:** Depends on `Node` type contract from `ast.go`.
- **Integration role:** Allows downstream types to interpret parsed nodes directly instead of default decoding paths.
- **Risks:** Interface stability is weak due to `unstable` package status; implementations may break with AST shape/API changes.
- **Study notes:** Contract passes raw `*Node`, so implementers must handle `Kind`, child ordering, and raw/data lifetimes carefully.

