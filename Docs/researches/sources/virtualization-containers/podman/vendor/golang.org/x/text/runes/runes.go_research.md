# Research: sources/virtualization-containers/podman/vendor/golang.org/x/text/runes/runes.go

Source group: `group-035894-2092e4e73ffe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/text/runes/cond.go`

**Purpose**
Implements conditional UTF-8 transform routing: split input into consecutive rune runs based on `Set.Contains`, then apply `tIn` to matching runs and `tNotIn` to non-matching runs (`If(...)`).

**Important symbols / behavior**
- `If(s Set, tIn, tNotIn transform.Transformer) Transformer`
  - Normalizes `nil` transformers to `transform.Nop`.
  - Wraps non-spanning transformers with `dummySpan` so returned type satisfies package `Transformer` expectations.
- `cond` state machine:
  - `check` toggles between `is` and `isNot`.
  - `t` points to active transformer (`tIn` or `tNotIn`).
  - `Reset()` initializes in “in-set” mode and lazily resets the other side on first switch.
- UTF-8 handling policy is explicit: invalid UTF-8 is decoded as `RuneError` only for branch decision, but raw bytes are forwarded unchanged to the chosen transformer.

**Dependencies**
- `unicode/utf8` for rune boundary and short-source detection.
- `golang.org/x/text/transform` for transformer contracts (`Transform`, `Span`, reset, `ErrShortSrc`, `ErrEndOfSpan`).
- Local `Set`/`Transformer` abstractions from `runes` package.

**Integration role**
Acts as composition glue for higher-level rune-processing pipelines, enabling selective transformation (e.g., transform only specific scripts/categories) while preserving stream semantics and stateful transformer reset boundaries per run.

**Risks / edge cases**
- `Span` implementation is conservative and noted as suboptimal; may miss performance opportunities (especially frequent `Nop` cases).
- Chunked scanning (`maxChunk=4096`) and internal pointer math (`p`, `n`, `size`) are correctness-sensitive.
- Invalid UTF-8 passthrough is intentional but can surprise callers expecting normalization/sanitization.

**Study notes**
- This file is about stateful run segmentation, not rune rewriting logic itself.
- Compare with `Remove`/`Map` in `runes.go` to understand differing invalid-UTF-8 policies across APIs.

---

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/text/runes/runes.go`

**Purpose**
Defines core rune set abstractions and baseline UTF-8 transformers for filtering, mapping, and invalid-sequence normalization.

**Important symbols / behavior**
- `Set` interface + constructors:
  - `In(*unicode.RangeTable)`, `NotIn(...)`, `Predicate(func(rune) bool)`.
- `Transformer` wrapper:
  - Holds a `transform.SpanningTransformer`.
  - Convenience helpers `Bytes`/`String` reset internally and collapse errors to `nil`/`""`.
- `Remove(s Set)`:
  - Drops runes where predicate is true.
  - Replaces invalid input bytes with `utf8.RuneError` before predicate check (security/validity rationale in comments).
- `Map(mapping func(rune) rune)`:
  - Rune-to-rune mapping with invalid bytes presented as `RuneError`.
  - Optimizes unchanged and ASCII paths.
- `ReplaceIllFormed()`:
  - Leaves well-formed UTF-8 unchanged, replaces each invalid byte with `RuneError`.

**Dependencies**
- `unicode`/`unicode.RangeTable` for set membership.
- `unicode/utf8` for decode/encode and validity checks.
- `golang.org/x/text/transform` streaming transform protocol.

**Integration role**
This is the package foundation used by callers and by conditional composition (`If` in `cond.go`): it provides canonical building blocks (`Set`, `Transformer`, `Remove`, `Map`, `ReplaceIllFormed`) for text sanitation and rewrite pipelines.

**Risks / edge cases**
- Error handling is streaming-oriented (`ErrShortSrc`, `ErrShortDst`), so caller buffer management must be correct.
- `Bytes`/`String` hide transform errors by returning empty sentinel values; easy to miss failures if callers do not use lower-level APIs.
- Invalid-byte handling differs by transformer (`If` pass-through vs `Remove`/`Map` replacement), which can create subtle pipeline behavior differences.

**Study notes**
- `setFunc` specialization in `Remove` is a micro-optimization worth noting for predicate-heavy use.
- Fast paths (ASCII and unchanged rune copy) are significant for performance; this file balances correctness with streaming efficiency.

