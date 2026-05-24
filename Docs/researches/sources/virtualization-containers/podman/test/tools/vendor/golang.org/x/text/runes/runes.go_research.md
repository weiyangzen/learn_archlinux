# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/runes/runes.go

Source group: `group-035065-bb1f6866e0dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/runes/cond.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/runes/cond.go)
- **Purpose**: Implements `If`, a conditional UTF-8 transformer that routes consecutive rune runs to `tIn` or `tNotIn` based on `Set.Contains`, while preserving stream-transform semantics (`Transform`, `Span`, `Reset`).
- **Important symbols/configuration**:
  - `If(s, tIn, tNotIn)` normalizes `nil` transformers to `transform.Nop`.
  - `cond` state machine fields: `check` (`is`/`isNot`) and active transformer `t` switch at run boundaries.
  - `dummySpan` adapts non-spanning transformers to `transform.SpanningTransformer` by always returning `ErrEndOfSpan`.
  - Chunking constant `maxChunk = 4096` limits wasted work and large-span calls.
- **Dependencies**:
  - `unicode/utf8` for rune decoding and short-source detection.
  - `golang.org/x/text/transform` for transformer contracts and sentinel errors (`ErrShortSrc`, `ErrEndOfSpan`).
  - Package-local `Set` interface (`Contains(rune) bool`).
- **Integration role**: Core composition primitive for higher-level rune transforms; lets callers apply different transform pipelines to “in-set” vs “out-of-set” text segments without losing streaming behavior.
- **Risks/edge cases**:
  - Invalid UTF-8 is decoded as `RuneError` only for branch selection, but raw bytes are forwarded unchanged; this is intentional but easy to misread.
  - Stateful switching plus partial buffers (`atEOF=false`) can surface subtle boundary bugs if downstream transformers assume whole-rune alignment.
  - `Span` is intentionally conservative and noted as non-optimized.
- **Study notes**:
  - Read this as a two-state run detector wrapped around arbitrary downstream transformers.
  - `Reset` behavior is per-run, not just per-stream start: each side transformer resets when switching sides.

### [sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/runes/runes.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/runes/runes.go)
- **Purpose**: Defines the package’s public rune-set and transformer API plus concrete transforms (`Remove`, `Map`, `ReplaceIllFormed`) for UTF-8 text.
- **Important symbols/configuration**:
  - `Set` interface and constructors: `In`, `NotIn`, `Predicate`.
  - `Transformer` wrapper over `transform.SpanningTransformer` with convenience `Bytes`/`String`.
  - `Remove(s Set)`: drops matching runes; invalid UTF-8 bytes are treated as `RuneError` replacement for safety.
  - `Map(mapping)`: rune-to-rune mapper with careful ASCII fast path and invalid-byte handling.
  - `ReplaceIllFormed()`: replaces malformed UTF-8 byte positions with `utf8.RuneError`.
  - `runeErrorString` caches UTF-8 bytes for `RuneError`.
- **Dependencies**:
  - `unicode` and `unicode.RangeTable` for set membership.
  - `unicode/utf8` for decode/encode and validity checks.
  - `golang.org/x/text/transform` for streaming transform protocol.
- **Integration role**: Base library layer used by conditional logic (`If` in `cond.go`) and other text pipelines; provides reusable, streaming-safe rune operations for vendored test/tooling code.
- **Risks/edge cases**:
  - Error signaling depends on `atEOF`; callers must provide correct streaming boundaries or they may see `ErrShortSrc`.
  - `Bytes`/`String` return `nil`/`""` on transform error, which can mask root cause if caller ignores error-producing custom transformers.
  - `Map` can change byte length per rune; downstream buffer sizing must handle `ErrShortDst`.
- **Study notes**:
  - Fast paths prioritize ASCII and unchanged-rune spans for performance.
  - Invalid UTF-8 handling differs by transform (`Remove`/`Map` may logically reinterpret via `RuneError`; `ReplaceIllFormed` explicitly normalizes malformed input).

