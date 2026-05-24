# Research: sources/virtualization-containers/skopeo/vendor/github.com/cyberphone/json-canonicalization/go/src/webpki.org/jsoncanonicalizer/jsoncanonicalizer.go

Source group: `group-037273-d404786c2179`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/cyberphone/json-canonicalization/go/src/webpki.org/jsoncanonicalizer/es6numfmt.go`

### Purpose
Converts `float64` values to ES6/JCS-compatible JSON number text, including canonical formatting rules needed by JSON canonicalization.

### Important symbols/configuration
- `invalidPattern`: bitmask (`0x7ff0000000000000`) used to detect IEEE-754 `NaN`/`Infinity`.
- `NumberToJSON(float64) (string, error)`:
  - Rejects `NaN`/`Infinity` (returns `"null"` plus error).
  - Normalizes `-0` and `0` to `"0"`.
  - Uses `f` format for `[1e-6, 1e21)` and `e` otherwise (ES6-style choice).
  - Post-processes exponent to remove zero padding (`1e+09` -> `1e+9`).

### Dependencies
- `math.Float64bits` for IEEE inspection.
- `strconv.FormatFloat` and `FormatUint` for numeric serialization/error detail.
- `strings.IndexByte` for exponent cleanup.

### Integration role
Numeric backend for canonicalizer parsing path (`parseSimpleType` in `jsoncanonicalizer.go`) so all numeric tokens are rewritten into deterministic JCS/ES6 form.

### Risks
- Returns `"null"` alongside error for invalid numbers; callers that ignore errors could silently emit wrong canonical output.
- Behavior is tied to ES6/JCS draft-era formatting assumptions; any spec/version drift would require revalidation.

### Study notes
- Key canonicalization insight: parse as binary float, then re-serialize in one canonical textual form.
- `ieeeF64 = -ieeeF64` sign handling is intentional to format magnitude and prepend sign separately.


## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/cyberphone/json-canonicalization/go/src/webpki.org/jsoncanonicalizer/jsoncanonicalizer.go`

### Purpose
Implements full JSON canonicalization transform (UTF-8 input -> canonical JSON bytes) per JCS draft behavior: normalized strings/numbers, sorted object keys, minimal whitespace.

### Important symbols/configuration
- `Transform(jsonData []byte) ([]byte, error)`: main entrypoint.
- `nameValueType`: object member tuple (`name`, UTF-16 `sortKey`, serialized `value`).
- Escape/literal tables:
  - `asciiEscapes`, `binaryEscapes` for JSON string escaping/unescaping.
  - `literals` for `true/false/null`.
- Parser closures:
  - `parseQuotedString`, `decorateString` (decode then canonical re-escape).
  - `parseSimpleType` (literal or number canonicalization via `NumberToJSON`).
  - `parseArray`, `parseObject`, `parseElement`.
- Object key ordering:
  - UTF-16 code unit sort (`utf16.Encode([]rune(rawUTF8))`) via insertion into `container/list`.
  - Duplicate key detection in `lexicographicallyPrecedes`.

### Dependencies
- Standard libs: `errors`, `container/list`, `fmt`, `strconv`, `strings`, `unicode/utf16`.
- Internal dependency: `NumberToJSON` from `es6numfmt.go`.

### Integration role
Core canonicalizer engine in vendored `cyberphone/json-canonicalization`; likely used by higher-level signing/verifying paths that require stable byte-level JSON representation.

### Risks
- Top-level handling only accepts array/object (not scalar JSON values).
- O(n²) object-key insertion sort may be costly on very large objects.
- Surrogate handling checks first unit but relies on `utf16.DecodeRune` for second-unit validity; malformed pairs may degrade to replacement behavior instead of hard failure.
- Parser is byte-oriented and manual; correctness depends on many closure interactions and strict error propagation discipline.
- Non-ASCII bytes outside strings trigger immediate error (strict structural ASCII assumption).

### Study notes
- Canonicalization strategy is “parse -> normalize -> reserialize,” not textual patching.
- Duplicate-key rejection is explicit and tied to UTF-16 sort equality, matching JCS ordering semantics.
- `globalError` preserves first failure while parser keeps local flow simple.

