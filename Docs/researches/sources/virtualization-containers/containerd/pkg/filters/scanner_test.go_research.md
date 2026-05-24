# Research: sources/virtualization-containers/containerd/pkg/filters/scanner_test.go

Source group: `group-028517-f4c5a51ac6d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/pkg/filters/adaptor.go`
- **Purpose:** Defines the abstraction that lets filter logic read fields from arbitrary object types.
- **Important symbols/config:**
  - `Adaptor` interface with `Field(fieldpath []string) (value string, present bool)`.
  - `AdapterFunc` function type + method adapter for lightweight implementations.
- **Dependencies:** None beyond package-local types.
- **Integration role:** Bridge between parsed filter selectors and concrete resource structs (caller supplies mapping logic).
- **Risks:** Correctness depends entirely on adaptor implementations (fieldpath semantics, presence behavior, normalization).
- **Study notes:** Field path contract is protobuf-style by comment, but enforcement is external.

### `sources/virtualization-containers/containerd/pkg/filters/filter.go`
- **Purpose:** Core runtime matching model for parsed filters.
- **Important symbols/config:**
  - `Filter`, `FilterFunc`, `Always`.
  - Combinators: `Any` (OR), `All` (AND).
  - `operator` enum: present/equal/not-equal/regex.
  - `selector` with `fieldpath`, `operator`, `value`, optional compiled `re`.
- **Dependencies:** `regexp`, `github.com/containerd/log`.
- **Integration role:** Executed after parse; each selector queries an `Adaptor` and applies operator logic.
- **Risks:**
  - `selector.Match` has **value receiver**; `m.re` caching does not persist across calls, so regex may recompile repeatedly.
  - `operatorNotEqual` returns `value != m.value` without checking `present`; missing fields may match unexpectedly.
- **Study notes:** `All`/`Any` short-circuit as expected; `Always` supports empty filter behavior.

### `sources/virtualization-containers/containerd/pkg/filters/filter_test.go`
- **Purpose:** End-to-end parser+matcher behavior tests, operator string tests, and a parse fuzz invariant.
- **Important symbols/config:**
  - `TestFilters` table covers presence, equality, inequality, regex, quoted labels, malformed syntax.
  - Local `adapt` function demonstrates recommended `Adaptor` mapping style.
  - `FuzzFiltersParse`: asserts parse returns either filter or error, not both.
- **Dependencies:** `testing`, `reflect`, `strings`.
- **Integration role:** Regression suite for filter syntax contract and matching semantics.
- **Risks:** Tests encode current semantics (including `!=` behavior and quote rules), so changing semantics may break broad expectations.
- **Study notes:** Error-string assertions are strict and include parse location formatting, making parser diagnostics part of API surface.

### `sources/virtualization-containers/containerd/pkg/filters/parser.go`
- **Purpose:** Parses filter expression strings into executable `Filter` trees.
- **Important symbols/config:**
  - Public APIs: `Parse`, `ParseAll`.
  - Internal recursive-descent parser: `selectors`, `selector`, `fieldpath`, `field`, `operator`, `value`, `unquote`.
  - Error model: wrapped `parseError` with precise cursor formatting.
  - Grammar in comments defines syntax contract.
- **Dependencies:** `fmt`, `io`, `github.com/containerd/errdefs`, internal `scanner`/`unquote`.
- **Integration role:** Converts user/API filter text to `All`/`Any` and `selector` nodes consumed by matching layer.
- **Risks:**
  - `ParseAll` wraps errors with `ErrInvalidArgument`; callers may rely on this typed wrapping.
  - Alternate quotes (`/` and `|`) are only allowed for regex operator values (`~=`), intentionally rejected elsewhere.
- **Study notes:** Empty string intentionally maps to `Always` for “match all”.

### `sources/virtualization-containers/containerd/pkg/filters/quote.go`
- **Purpose:** Custom unquoting implementation (stdlib-derived) extended to support `/.../` and `|...|` quoting.
- **Important symbols/config:**
  - `unquoteChar`, `unquote`, `contains`, `unhex`, `errQuoteSyntax`.
  - Supports escapes (`\x`, `\u`, `\U`, octal, standard escaped chars).
- **Dependencies:** `errors`, `unicode/utf8`.
- **Integration role:** Used by parser to decode quoted field segments and values, especially regex literals with alternate delimiters.
- **Risks:** Divergence from Go stdlib behavior over time (forked logic) could create subtle escape/Unicode differences.
- **Study notes:** Single-quote mode enforces one rune; slash/pipe treated like double-quote behavior.

### `sources/virtualization-containers/containerd/pkg/filters/scanner.go`
- **Purpose:** Tokenizer for filter expressions.
- **Important symbols/config:**
  - Token set: `tokenEOF`, `tokenQuoted`, `tokenValue`, `tokenField`, `tokenSeparator`, `tokenOperator`, `tokenIllegal`.
  - Stateful scanner fields: `pos`, `ppos`, `value` (context after operator), `err`.
  - Rune classifiers: `isFieldRune`, `isValueRune`, `isQuoteRune`, etc.
- **Dependencies:** `unicode`, `unicode/utf8`.
- **Integration role:** Feeds parser with token stream and lexical error state.
- **Risks:**
  - `scanner.init` does not reset `value`/`err`; safe in current usage patterns but risky if scanner is reused across parses.
  - Scanner accepts single `=` as operator token; parser later rejects unsupported operators (two-phase validation).
  - Quote recognition excludes `'` and backtick despite unquote support, creating intentionally narrower lexical grammar.
- **Study notes:** Whitespace is skipped; quoted literals validate escapes during scan and return `tokenIllegal` on bad escapes/termination.

### `sources/virtualization-containers/containerd/pkg/filters/scanner_test.go`
- **Purpose:** Token-level validation for lexical behavior and error reporting.
- **Important symbols/config:**
  - `tokenResult` fixture struct.
  - Extensive table tests for operators, field paths, Unicode values, quoted regex, escapes, malformed quotes/escapes/nulls.
- **Dependencies:** `testing`, `fmt`.
- **Integration role:** Locks down scanner contract consumed by parser; ensures position tracking and `tokenIllegal` diagnostics stay stable.
- **Risks:** Heavy reliance on exact token positions/text can make refactors noisy; good for safety, high maintenance.
- **Study notes:** Includes cases where scanner accepts syntax parser later rejects, highlighting intentional parser/scanner responsibility split.

