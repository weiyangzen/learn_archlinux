# Research: sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/unstable/unmarshaler.go

Source group: `group-033880-67904e54c93c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/unstable/ast.go`
- **Purpose:** Defines the in-memory AST node model and traversal API (`Node`, `Iterator`, `Range`) for parsed TOML expressions.
- **Important symbols/configuration:**  
  - `Iterator.Next/Node/IsLast` for linked-sibling traversal over backing `[]Node`.  
  - `Node.Kind`, `Node.Raw`, `Node.Data`, with internal links `next` and `child`.  
  - `Node.Key()` supports only `KeyValue`, `Table`, `ArrayTable`; panics on malformed/unsupported kinds.
- **Dependencies:** Uses `Kind` enum and parser-produced node graph; standard `errors`/`fmt` only.
- **Integration role:** Consumer-facing AST navigation layer used after parser/builder populate node slices.
- **Risks:** Multiple methods panic on invariant violations (`Key()` wrong kind, malformed child layout); `Node.Valid()` only checks non-nil pointer (not semantic validity); `nodes` backing pointer must be set correctly by parser/builder.
- **Study notes:** Child/sibling model is a linked structure encoded via indices, not nested slices; `KeyValue` children are ordered as `value -> key parts`.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/unstable/builder.go`
- **Purpose:** Internal mutable constructor for AST slices; produces immutable `root` after expression build.
- **Important symbols/configuration:**  
  - `builder.Push`, `PushAndChain`, `AttachChild`, `Chain` manage adjacency via int32 indices.  
  - `reference` with `invalidReference=-1` encodes optional node refs.  
  - `Reset()` reuses allocated slice memory.
- **Dependencies:** Tight coupling to `Node` internal fields (`next`, `child`, `nodes`).
- **Integration role:** Parser’s low-level assembly engine for each top-level expression.
- **Risks:** Assumes AST sizes fit int32 (explicit `//nolint:gosec`); incorrect chaining/attach order can silently corrupt traversal semantics.
- **Study notes:** `NodeAt` sets `n.nodes = &b.tree.nodes`, critical for later `Node.Next/Child` navigation.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/unstable/doc.go`
- **Purpose:** Package marker and stability contract note.
- **Important symbols/configuration:** `package unstable`; explicitly declares no backward-compatibility guarantee.
- **Dependencies:** None.
- **Integration role:** Signals vendored API volatility to callers/maintainers.
- **Risks:** Upstream changes may break downstream code relying on these APIs.
- **Study notes:** Treat this package as internal-ish even if exported.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/unstable/kind.go`
- **Purpose:** Enumerates TOML AST node kinds and stringification.
- **Important symbols/configuration:** `Kind` constants for meta, table/key-value, container, and scalar/date-time forms; `Kind.String()` exhaustive switch.
- **Dependencies:** `fmt` for panic formatting.
- **Integration role:** Central type discriminator used throughout parse, navigation, and consumer logic.
- **Risks:** `Kind.String()` panics for unknown enum values; callers must not pass arbitrary ints.
- **Study notes:** `Invalid` is sentinel; actual node validity is mostly pointer/invariant-driven elsewhere.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/unstable/parser.go`
- **Purpose:** Main iterative TOML parser producing one top-level AST expression at a time.
- **Important symbols/configuration:**  
  - `Parser.Reset`, `NextExpression`, `Expression`, `Error` define incremental parse lifecycle.  
  - `KeepComments` toggles comment node retention.  
  - `ParserError` carries `Highlight`, `Message`, optional `Key`.  
  - `Range`, `Shape`, `Position` provide byte and line/column mapping.
- **Dependencies:** Internal scanners (`scan*` funcs), `builder`, `kind`, and `internal/characters` UTF-8 validation.
- **Integration role:** Core decode frontend used by higher-level unmarshaling/decoding paths; constructs AST and preserves raw byte regions.
- **Risks:**  
  - Lifetimes: many `Data`/`Raw` slices alias input buffer; invalid after mutation/reset if retained unsafely.  
  - Panics possible if API used out of sequence (documented: must fully process expression before next).  
  - Parsing permissiveness/heuristics for date-time vs number classification can be subtle at boundaries.
- **Study notes:**  
  - Key-value node layout is intentionally `value` first, then dotted key nodes.  
  - `subsliceOffset` uses pointer arithmetic via `reflect` and panics for non-subslices.  
  - Array parsing supports comments/newlines/trailing commas with comment nodes optionally linked into child chain.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/unstable/scanner.go`
- **Purpose:** Token scanners and lexical helpers for TOML grammar fragments.
- **Important symbols/configuration:** `scanBasicString`, `scanMultilineBasicString`, `scanLiteralString`, `scanComment`, `scanWhitespace`, key and literal prefix checks (`scanFollows*`).
- **Dependencies:** `internal/characters` for UTF-8 and rune-boundary validation.
- **Integration role:** Parser’s low-level byte walkers; returns token/rest splits and precise lexical errors.
- **Risks:** Scanner/parser contract is strict; parser assumes scanners guarantee delimiter balance and certain structural invariants. CRLF handling is explicit and can surface edge-case errors if malformed.
- **Study notes:** Multiline scanners are “eager” around closing quote/apostrophe runs to enforce TOML rules about extra delimiter chars.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/unstable/unmarshaler.go`
- **Purpose:** Defines extension point for custom TOML decoding and raw capture.
- **Important symbols/configuration:**  
  - `Unmarshaler` interface with `UnmarshalTOML([]byte) error`.  
  - `RawMessage` implementation copies input bytes for deferred decode/introspection.
- **Dependencies:** None beyond package types.
- **Integration role:** Bridge between parser/decoder and user-defined types needing custom table/value handling.
- **Risks:** Custom implementations must validate/parse provided fragment correctly; semantics differ for tables (documented raw key-value subset with adjusted headers).
- **Study notes:** `RawMessage.UnmarshalTOML` reuses existing capacity (`append((*m)[0:0], data...)`) to minimize allocations while copying content safely.

