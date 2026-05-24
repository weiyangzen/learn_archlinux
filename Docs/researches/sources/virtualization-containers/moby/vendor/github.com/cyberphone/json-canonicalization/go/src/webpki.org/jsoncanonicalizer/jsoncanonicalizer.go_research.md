# Research: sources/virtualization-containers/moby/vendor/github.com/cyberphone/json-canonicalization/go/src/webpki.org/jsoncanonicalizer/jsoncanonicalizer.go

Source group: `group-033269-fad06a69dd8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cyberphone/json-canonicalization/go/src/webpki.org/jsoncanonicalizer/es6numfmt.go`

- **Purpose**: Normalizes `float64` values to ES6-compatible JSON number text for canonicalization (JCS-style stable output).
- **Important symbols/config**:
  - `invalidPattern`: bitmask for IEEE-754 exponent-all-ones detection.
  - `NumberToJSON(float64) (string, error)`: main formatter.
  - Rules implemented:
    - Reject `NaN`/`±Inf` (returns `"null"` plus error).
    - Collapse `-0` and `0` to `"0"`.
    - Use fixed form for `[1e-6, 1e21)`, otherwise exponent form.
    - Strip exponent zero padding (`1e+09` -> `1e+9`).
- **Dependencies**: `math` (`Float64bits`), `strconv` (`FormatFloat`, `FormatUint`), `strings` (`IndexByte`), `errors`.
- **Integration role**: Called by `parseSimpleType` in canonicalizer to ensure numeric canonical output before object/array reserialization.
- **Risks/edge cases**:
  - Returns textual `"null"` when number invalid, but also returns error; callers must honor the error or output may be semantically wrong.
  - Formatting behavior is tied to Go’s `FormatFloat` semantics; upstream/runtime changes could affect canonical stability.
- **Study notes**:
  - `ieeeF64 =-ieeeF64` is valid Go (`ieeeF64 = -ieeeF64`) but easy to misread.
  - This is spec-driven number normalization, not generic pretty-printing.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cyberphone/json-canonicalization/go/src/webpki.org/jsoncanonicalizer/jsoncanonicalizer.go`

- **Purpose**: Parses UTF-8 JSON and re-emits canonical JSON with deterministic object key ordering, normalized strings, and normalized numbers.
- **Important symbols/config**:
  - `Transform([]byte) ([]byte, error)`: top-level entry.
  - `nameValueType`: object member tuple (`name`, UTF-16 `sortKey`, canonicalized `value`).
  - Escape/literal tables: `asciiEscapes`, `binaryEscapes`, `literals`.
  - Core closures:
    - `parseElement`, `parseObject`, `parseArray`, `parseQuotedString`, `parseSimpleType`.
    - `decorateString`: re-escapes canonical string output.
    - `lexicographicallyPrecedes`: UTF-16 code-unit ordering + duplicate key detection.
- **Dependencies**: `container/list` (ordered insert sort), `unicode/utf16` (sort keys + surrogate handling), `strconv`, `strings`, `fmt`, `errors`.
- **Integration role**:
  - Canonicalization engine used by vendored Moby dependency chain where stable JSON byte representation is required (e.g., signatures/hashes/interoperable comparisons).
  - Delegates numeric canonicalization to `NumberToJSON`.
- **Risks/edge cases**:
  - Object key ordering uses insertion into linked list (`O(n^2)` per object in worst case).
  - `nextChar` rejects non-ASCII in tokenizer path; string-body bytes are handled separately, so correctness depends on this split.
  - Parses numbers via `ParseFloat`; lexical form is discarded and regenerated, which is intended for canonicalization but may surprise callers expecting original formatting retention.
  - Duplicate keys are treated as an error during sort comparison.
  - Uses draft JCS reference in comments (`draft-rundgren...-02`), potentially diverging from later finalized RFC behavior.
- **Study notes**:
  - Sorting on UTF-16 code units matches ECMAScript property ordering requirements for canonicalization.
  - String handling decodes `\u` escapes (including surrogate pairs) to runes, then re-escapes only required control/JSON escape chars on output.
  - Parser is hand-rolled and closure-heavy; good candidate for focused fuzzing around escapes, surrogates, and malformed token boundaries.

