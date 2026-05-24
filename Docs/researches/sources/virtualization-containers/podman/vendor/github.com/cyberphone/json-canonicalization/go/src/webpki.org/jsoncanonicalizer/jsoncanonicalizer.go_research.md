# Research: sources/virtualization-containers/podman/vendor/github.com/cyberphone/json-canonicalization/go/src/webpki.org/jsoncanonicalizer/jsoncanonicalizer.go

Source group: `group-035197-5ecf6b8a743c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyberphone/json-canonicalization/go/src/webpki.org/jsoncanonicalizer/es6numfmt.go`

### Purpose
Implements ES6/JCS-compliant JSON number serialization from `float64` (IEEE-754), ensuring canonical numeric text form for deterministic JSON canonicalization.

### Important symbols / configuration
- `const invalidPattern uint64 = 0x7ff0000000000000`
  - Bitmask used to detect `NaN`/`Infinity` classes in IEEE-754 encoding.
- `func NumberToJSON(ieeeF64 float64) (string, error)`
  - Rejects non-JSON numbers (`NaN`, infinities).
  - Collapses both `0` and `-0` to `"0"` (JCS/ES6 requirement).
  - Chooses format:
    - `'f'` for `[1e-6, 1e21)`
    - `'e'` otherwise
  - Uses `strconv.FormatFloat(..., -1, 64)` and normalizes exponent formatting (`e+09` -> `e+9`).

### Dependencies
- `math.Float64bits` for raw IEEE-754 bits.
- `strconv` for float/uint formatting.
- `strings.IndexByte` for exponent post-processing.
- `errors.New` for invalid-number signaling.

### Integration role
Low-level numeric canonicalizer called by higher-level JSON transform logic (`parseSimpleType` in companion file). It is a critical determinism point: same numeric value must produce same canonical bytes.

### Risks / caveats
- Returns `"null"` plus error for invalid numbers; caller must honor the error to avoid silent semantic drift.
- Converts via `float64`, so lexical distinctions in input numeric strings are intentionally lost (canonicalization behavior, but worth noting for callers expecting source-preserving formatting).
- Exponent cleanup assumes a specific `strconv` exponent shape; behavior depends on Go formatter conventions.

### Study notes
- This file is narrowly focused and intentionally minimal; canonicalization correctness largely depends on ES6 boundary rules (`1e-6`, `1e21`) and `-0` handling.
- Good place to add regression tests around thresholds and exponent formatting if extending.

---

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyberphone/json-canonicalization/go/src/webpki.org/jsoncanonicalizer/jsoncanonicalizer.go`

### Purpose
Parses UTF-8 JSON and emits canonicalized JSON per JCS-style rules:
- normalized string escaping,
- normalized number formatting,
- lexicographically sorted object keys by UTF-16 code units,
- preserved array order.

### Important symbols / configuration
- `type nameValueType { name, sortKey, value }`
  - Internal object-entry representation for sorting + reserialization.
- Escape/literal tables:
  - `asciiEscapes`, `binaryEscapes` for bidirectional escape decoding/encoding.
  - `literals = []string{"true","false","null"}`.
- `func Transform(jsonData []byte) ([]byte, error)`
  - Main entry point.
  - Internal closures implement scanner/parser pipeline:
    - `scan`, `scanFor`, `nextChar`, `testNextNonWhiteSpaceChar`
    - `parseQuotedString`, `decorateString`
    - `parseSimpleType`, `parseArray`, `parseObject`, `parseElement`
  - Tracks first failure in `globalError`.

### Dependencies
- Standard library: `errors`, `container/list`, `fmt`, `strconv`, `strings`, `unicode/utf16`.
- Internal dependency: `NumberToJSON` (same package) for numeric canonical form.

### Integration role
Core canonicalization engine in this vendored package. Upstream callers can feed arbitrary JSON bytes and get deterministic canonical output, suitable for signature/hashing workflows that require stable byte representation.

### Risks / caveats
- Parser is custom and byte-oriented, not `encoding/json`; behavior differences are possible on edge syntax.
- Root type handling is restricted to object/array start paths in this implementation (not arbitrary top-level primitives).
- `nextChar` flags any non-ASCII byte as error in its path; string parsing mostly bypasses this by direct indexing, but this split behavior is subtle and worth careful testing for non-ASCII scenarios.
- Duplicate object keys are treated as error during UTF-16 sort-key comparison.
- Uses insertion into linked list for sorted keys; large objects may have O(n²) insertion behavior.

### Study notes
- Object key ordering uses UTF-16 code unit collation (`utf16.Encode([]rune(...))`), matching JCS expectations rather than raw UTF-8 byte order.
- Canonicalization pipeline is parse-to-intermediate-to-reserialize, not token-preserving.
- Error model is “first error wins,” with continued local flow in some closures; caller must always check returned error even if output bytes are present.

