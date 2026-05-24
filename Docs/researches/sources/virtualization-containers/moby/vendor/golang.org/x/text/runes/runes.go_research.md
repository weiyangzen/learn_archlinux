# Research: sources/virtualization-containers/moby/vendor/golang.org/x/text/runes/runes.go

Source group: `group-034340-a75642ee955f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/text/runes/cond.go`

**Purpose**
- Implements `If(s Set, tIn, tNotIn)` conditional rune transformation: it splits input into contiguous runs by predicate membership (`s.Contains`) and applies one transformer per run.

**Important symbols / behavior**
- `If(...) Transformer`: normalizes `nil` transformers to `transform.Nop`, wraps non-spanning transformers via `dummySpan`, and returns a package `Transformer`.
- `cond` state machine:
  - `check` toggles between `is` / `isNot` (current run predicate).
  - `t` toggles between `tIn` / `tNotIn` and resets on run boundary.
- `Span` and `Transform` both process in `maxChunk = 4096` blocks to limit wasted work when downstream span/transform stops early.
- UTF-8 policy is explicit: invalid UTF-8 is used as `RuneError` only for deciding branch, but raw bytes are forwarded unchanged to selected transformer.

**Dependencies**
- `unicode/utf8` for rune decode and short-source detection.
- `golang.org/x/text/transform` for `Transformer`, `SpanningTransformer`, `ErrShortSrc`, `ErrEndOfSpan`, `Nop`.

**Integration role**
- Core composition primitive in `runes` package: enables selective transforms (e.g., transform only runes in a set, leave others through another pipeline) while preserving streaming transformer semantics.

**Risks / edge cases**
- Invalid UTF-8 forwarding can surprise callers expecting sanitization; this file intentionally preserves bytes except for routing decisions.
- Span optimization is limited (explicit TODO); performance may degrade when `t.t == transform.Nop` or frequent run switching occurs.
- Correctness depends on downstream transformers handling `atEOF` and reset boundaries properly.

**Study notes**
- Key design tension: preserve `Nop` passthrough semantics vs. strict UTF-8 normalization.
- The run-boundary reset behavior is critical: each contiguous membership run is a fresh transformer session.

---

### `sources/virtualization-containers/moby/vendor/golang.org/x/text/runes/runes.go`

**Purpose**
- Defines the `runes` package public surface: rune `Set` abstractions and UTF-8 text transformers (`Remove`, `Map`, `ReplaceIllFormed`) plus wrapper `Transformer` helpers (`Bytes`, `String`).

**Important symbols / behavior**
- Set construction:
  - `Set` interface with `Contains(rune) bool`
  - `In`, `NotIn` over `*unicode.RangeTable`
  - `Predicate` for custom membership
- `Transformer` wrapper delegates to `transform.SpanningTransformer`; convenience methods return `nil`/`""` on errors.
- `Remove(s Set)`:
  - Drops matching runes.
  - Invalid bytes become `RuneError` before predicate to avoid accidental invalid→valid UTF-8 smuggling.
- `Map(mapping func(rune) rune)`:
  - Applies rune-to-rune mapping; supports ASCII fast path and re-encoding with `utf8.EncodeRune`.
- `ReplaceIllFormed()`:
  - Replaces every ill-formed UTF-8 byte sequence element with `utf8.RuneError`, preserving valid runes as-is.

**Dependencies**
- `unicode`, `unicode/utf8`.
- `golang.org/x/text/transform` (streaming transform contracts/errors).

**Integration role**
- Foundational text-processing utilities used by higher-level text normalization/filtering paths in consumers of vendored `x/text`.
- Provides stream-safe behavior (`Span`, `Transform`, `Reset`) suitable for chained transformer pipelines.

**Risks / edge cases**
- `Bytes`/`String` silently collapse errors to `nil`/empty string; easy to miss failures if caller ignores this API contract.
- `ErrShortSrc` and `ErrShortDst` handling is correct but requires callers to follow streaming retry patterns.
- `Map`/`Remove` invalid-UTF behavior differs from `cond.go`’s pass-through policy; mixing them requires understanding these semantics.

**Study notes**
- Performance-conscious patterns recur: ASCII fast paths, minimal allocations, explicit copy loops.
- The package intentionally separates “sanitize invalid UTF-8” (`ReplaceIllFormed`) from “conditional composition” (`If` in `cond.go`) and from mapping/removal semantics.

