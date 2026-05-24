# Research: sources/virtualization-containers/buildah/vendor/github.com/cyberphone/json-canonicalization/go/src/webpki.org/jsoncanonicalizer/jsoncanonicalizer.go

Source group: `group-027661-f88b1fdb32cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyberphone/json-canonicalization/go/src/webpki.org/jsoncanonicalizer/es6numfmt.go`

- **Purpose**: Converts `float64` values into ES6/JCS-compatible JSON numeric text, including canonical handling of sign, exponent format, and `-0`.
- **Important symbols/configuration**:
  - `invalidPattern` (`0x7ff0000000000000`): used to detect NaN/Infinity bit patterns.
  - `NumberToJSON(float64) (string, error)`: main formatter.
  - Formatting rule: use `'f'` for `1e-6 <= n < 1e21`, otherwise `'e'`, then normalize exponent like `e+09 -> e+9`.
- **Dependencies**: `math.Float64bits`, `strconv.FormatFloat`, `strconv.FormatUint`, `strings.IndexByte`, `errors.New`.
- **Integration role**: Called by parser/canonicalizer when token is treated as number, so numeric lexemes are normalized independent of input spelling.
- **Risks**:
  - Returns string `"null"` plus error for NaN/Infinity; callers must check error or they may accidentally serialize invalid data as literal `null`.
  - Behavior depends on Go float formatting semantics; if runtime formatting behavior changes, canonical output could drift.
- **Study notes**:
  - `if ieeeF64 == 0` intentionally collapses both `0` and `-0`.
  - `ieeeF64 =-ieeeF64` is valid Go (`ieeeF64 = -ieeeF64`), not a decrement operator.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyberphone/json-canonicalization/go/src/webpki.org/jsoncanonicalizer/jsoncanonicalizer.go`

- **Purpose**: Implements JSON Canonicalization Scheme transform for UTF-8 JSON bytes: parse JSON, normalize strings/numbers, sort object keys lexicographically on UTF-16 code units, emit deterministic JSON.
- **Important symbols/configuration**:
  - `Transform(jsonData []byte) ([]byte, error)`: entrypoint.
  - `nameValueType`: stores object member name, UTF-16 sort key, canonicalized value.
  - `asciiEscapes` / `binaryEscapes`: escape/unescape maps.
  - `literals`: allowed simple literals (`true`, `false`, `null`).
  - Internal closures: `parseElement`, `parseQuotedString`, `parseSimpleType`, `parseArray`, `parseObject`.
  - Duplicate key detection via `lexicographicallyPrecedes` when sort keys are equal.
- **Dependencies**: `container/list` (ordered insertion), `strconv` (number/hex parsing), `unicode/utf16` (surrogates + UTF-16 sort keys), `strings.Builder`, `fmt` (control char `\u` escape formatting), plus local `NumberToJSON`.
- **Integration role**: Core canonicalization engine used to produce stable serialized JSON for signing/hashing workflows in vendored JCS implementation.
- **Risks**:
  - Parsing is custom and byte-driven; malformed UTF-8 outside escapes is mostly passed through unless it trips ASCII control logic, so strict UTF-8 validation is limited.
  - Numeric tokens are accepted via `ParseFloat`; non-I-JSON edge lexemes rely on float parser behavior before rejection/normalization.
  - Object key sorting uses linked-list insertion (`O(n^2)` per object), potentially slow for very large objects.
  - Error handling is “first error wins”; functions may keep scanning after fault, so partial internal state can continue until return.
- **Study notes**:
  - String canonicalization round-trip is explicit: parse escape sequences to raw bytes/runes, then re-escape only required characters.
  - Sorting by UTF-16 code units matches JCS requirements, not Go’s native rune/string ordering.
  - Top-level input must be object or array; trailing non-whitespace is rejected as improper termination.

