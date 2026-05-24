# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/filters/adaptor.go

Source group: `group-033184-6377a3dcec9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/filters/adaptor.go`
- **Purpose**: Defines the abstraction layer between parsed filter expressions and concrete resource types.
- **Important symbols/config**:
  - `Adaptor` interface: `Field(fieldpath []string) (value string, present bool)`.
  - `AdapterFunc`: function adapter implementing `Adaptor`.
- **Dependencies**: No external imports; pure contract/helper.
- **Integration role**: All filter matching (`selector`, `Any`, `All`) depends on this interface to read object fields using protobuf-like field paths.
- **Risks**:
  - Semantics of `present` are delegated to implementers; inconsistent adaptor behavior can change filter correctness.
- **Study notes**:
  - This file is the key extension point for applying the filter engine to arbitrary structs/messages.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/filters/filter.go`
- **Purpose**: Implements filter execution model and selector-level matching logic.
- **Important symbols/config**:
  - `Filter`/`FilterFunc`.
  - `Always` (match-all), `Any` (OR), `All` (AND).
  - `operator` enum: presence, `==`, `!=`, `~=`.
  - `selector` with `fieldpath`, `value`, and optional compiled regex `re`.
- **Dependencies**:
  - `regexp` (matching).
  - `github.com/containerd/log` (regex compile failure logging).
  - Internal dependency on `Adaptor`.
- **Integration role**: Runtime evaluator consumed after parser output; provides composable filter sets for API list/filter operations.
- **Risks**:
  - `operatorNotEqual` returns `value != m.value` without checking `present`; missing fields may match unexpectedly.
  - `selector.Match` uses a **value receiver**; caching `m.re` does not persist, so regex may recompile per match call.
  - Invalid regex is detected at match time, not parse time.
- **Study notes**:
  - Composition is straightforward: parser emits `All{selector...}`; `ParseAll` wraps multiple expressions in `Any`.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/filters/parser.go`
- **Purpose**: Parses filter strings into executable `Filter` trees.
- **Important symbols/config**:
  - `Parse(string)` and `ParseAll(...string)`.
  - Recursive-descent style methods: `selectors`, `selector`, `fieldpath`, `field`, `operator`, `value`.
  - `parseError` with positional context formatting.
  - `unquote` usage gated by `allowAltQuotes` for regex values.
- **Dependencies**:
  - `fmt`, `io`.
  - `github.com/containerd/errdefs` (`ErrInvalidArgument` wrapping in `ParseAll`).
  - Internal `scanner` and `unquote`.
- **Integration role**: Entry point from user/API filter text to runtime objects (`selector`, `All`, `Any`).
- **Risks**:
  - Quoting behavior depends heavily on scanner tokenization; parser accepts some quote forms that scanner may not emit.
  - Error wrapping in `ParseAll` converts parse failures to invalid-argument class, which is good for API boundaries but can hide internal error typing.
- **Study notes**:
  - Empty filter string intentionally maps to `Always`.
  - Comma-separated selectors are strict AND within a single expression; multiple expressions in `ParseAll` are OR.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/filters/quote.go`
- **Purpose**: Custom unquoting/escape decoding (adapted from `strconv`) with extra delimiters for regex-friendly quoting.
- **Important symbols/config**:
  - `unquoteChar`, `unquote`.
  - Supports quote delimiters: `"`, `'`, `` ` ``, plus custom `|` and `/`.
  - Escape handling includes octal, hex, unicode escapes.
- **Dependencies**:
  - `errors`, `unicode/utf8`.
- **Integration role**: Parser calls `unquote` for quoted fields/values; critical for labels and regex literals containing separators/special chars.
- **Risks**:
  - Expanded quote syntax (`|` and `/`) is nonstandard and can surprise users expecting strict Go literal rules.
  - Strict syntax errors (`errQuoteSyntax`) can reject partially escaped input that looks visually valid.
- **Study notes**:
  - This layer performs semantic string decoding after scanner token recognition; scanner and unquote must stay aligned.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/filters/scanner.go`
- **Purpose**: Lexical scanner/tokenizer for filter grammar.
- **Important symbols/config**:
  - Token types: `Quoted`, `Value`, `Field`, `Separator`, `Operator`, `Illegal`, `EOF`.
  - Stateful `scanner.value` mode toggles whether next token should be parsed as value.
  - Rune classifiers: `isFieldRune`, `isValueRune`, `isQuoteRune`, `isOperatorRune`, etc.
- **Dependencies**:
  - `unicode`, `unicode/utf8`.
- **Integration role**: Feeds parser with token stream and positional offsets; foundational for parse correctness.
- **Risks**:
  - `isQuoteRune` accepts only `/`, `|`, `"` (not `'` or `` ` ``), while `unquote` supports more; potential grammar/documentation mismatch.
  - Error state `s.err` is sticky-first-message; later lexical issues are suppressed.
  - Broad `isValueRune` includes many graphic/punct characters; may allow unexpected unquoted values.
- **Study notes**:
  - Whitespace is skipped globally.
  - Separators include both `,` and `.`; parser context decides whether separator means selector split or fieldpath segment.

