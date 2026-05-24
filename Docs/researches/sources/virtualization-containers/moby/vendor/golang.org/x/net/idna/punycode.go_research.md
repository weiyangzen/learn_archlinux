# Research: sources/virtualization-containers/moby/vendor/golang.org/x/net/idna/punycode.go

Source group: `group-034270-306c30ceec12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/idna/idna.go`

- **Purpose**: Core IDNA2008/UTS#46 processing pipeline for domain labels and full domain names, including mapping, validation, bidi checks, joiner checks, and ASCII/Punycode conversion orchestration.
- **Important symbols/configuration**:
  - `Profile`, `Option`, `New(...)`: configurable policy object.
  - High-level options: `MapForLookup`, `ValidateForRegistration`, `ValidateLabels`, `StrictDomainName`, `BidiRule`, `VerifyDNSLength`, `Transitional`, `CheckHyphens`, `CheckJoiners`, `RemoveLeadingDots`.
  - Prebuilt profiles: `Punycode`, `Lookup`, `Display`, `Registration`.
  - `transitionalLookup = false` (non-transitional default since Go 1.18 behavior change).
  - `unicode16` gate toggles behavior for Unicode <16 vs >=16 (error codes/timing of validation).
  - `process(...)`: main algorithm driver; handles label iteration, puny decode/encode, validation, DNS length checks.
  - `validateAndMap`, `validateRegistration`, `validateFromPunycode`, `validateLabel`: main rule-enforcement functions.
  - `labelIter`: mutable label iterator supporting in-place replacement of labels.
- **Dependencies**:
  - Stdlib: `fmt`, `strings`, `unicode`, `unicode/utf8`.
  - `golang.org/x/text`: `secure/bidirule`, `unicode/bidi`, `unicode/norm`.
  - Internal generated data/types from sibling files: `trie`, `idnaTrie`, `info/category`, punycode `encode/decode`, mapping tables.
- **Integration role**:
  - Public entrypoint for callers in `x/net/idna` via top-level `ToASCII`/`ToUnicode` and profile methods.
  - Bridges Unicode normalization/trie-based classification with RFC-constrained domain processing and punycode conversion.
  - Serves as policy layer; lower-level table lookup and puny math are delegated.
- **Risks / edge cases**:
  - Returns partially processed output with errors by design; consumers must check `error` strictly.
  - Behavior depends on runtime Unicode version gate (`unicode16`), so semantics/error codes can shift across toolchain versions.
  - Bidi/joiner validation correctness depends on generated trie tables and `x/text` bidi logic.
  - DNS length validation differs with trailing dot handling and Unicode mode; subtle interoperability issues possible.
- **Study notes**:
  - Read `process()` first, then `validateAndMap()` and `validateLabel()` for the main control flow.
  - Track error code strings (`A4`, `V7`, `C`, etc.) as conformance tags rather than user-facing detail.
  - Note performance hints: delayed normalization (`mayNeedNorm`) and sparse error setting (first error retained).

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/idna/punycode.go`

- **Purpose**: Implements RFC 3492 Punycode encoding/decoding used by IDNA A-label/U-label conversions.
- **Important symbols/configuration**:
  - RFC constants: `base`, `damp`, `initialBias`, `initialN`, `skew`, `tmin`, `tmax`.
  - `decode(encoded string)`, `encode(prefix, s string)`.
  - `madd(a,b,c)` for overflow-safe `a + b*c` using `int64` checks.
  - `adapt(...)`: bias adaptation function per RFC section 6.1.
  - `decodeDigit` / `encodeDigit` map basic code points.
  - `punyError(...)` maps to `labelError` code (`A3`/`P4` via `code16`).
- **Dependencies**:
  - Stdlib: `math`, `strings`, `unicode/utf8`.
  - Integrates with `idna.go` (`labelError`, `code16`, Unicode 16 behavior via `unicode16`).
- **Integration role**:
  - Called from `Profile.process()` when encountering `xn--` labels and when emitting ASCII for non-ASCII labels.
  - Implements algorithmic core while policy/validation remains in `idna.go`.
- **Risks / edge cases**:
  - Strict overflow handling intentionally rejects oversized/intermediate states.
  - `decode` hard-fails malformed delimiter/digit sequences; cap `len(output) >= 1024` prevents pathological expansion.
  - In Unicode 16 mode, encoding replacement rune `U+FFFD` triggers error path to avoid invalid round-trip behavior.
- **Study notes**:
  - Compare `decode` and `encode` loops to RFC sections 6.2/6.3 line-by-line; implementation is close to spec.
  - Overflow guards (`madd`, `delta < 0`, rune bounds) are security-critical, not optional checks.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/idna/trie.go`

- **Purpose**: Sparse block lookup helper for generated IDNA trie data.
- **Important symbols/configuration**:
  - `valueRange`, `sparseBlocks` structures.
  - `idnaSparse` global backed by generated arrays `idnaSparseValues`, `idnaSparseOffset`.
  - `trie = &idnaTrie{}` intentionally avoids unconditional table linkage via constructor path.
  - `(*sparseBlocks).lookup(n,b)` does binary search over per-block ranges and computes value with stride math.
- **Dependencies**:
  - Generated tables and `idnaTrie` definition (not shown here; likely adjacent generated file).
- **Integration role**:
  - Low-level character property retrieval used by mapping/validation in `idna.go`.
  - Critical data-path primitive for classifying runes efficiently.
- **Risks / edge cases**:
  - Offsets/range headers must match generated table invariants; corruption would misclassify runes silently.
  - Returns `0` when not found, so callers must interpret zero-category safely.
- **Study notes**:
  - This file is purely lookup mechanics; semantic meaning of returned bits is defined in `trieval.go`.

## `sources/virtualization-containers/moby/vendor/golang.org/x/net/idna/trieval.go`

- **Purpose**: Bitfield schema and helpers for interpreting trie values (`info`) from generated IDNA tables.
- **Important symbols/configuration**:
  - `type info uint16` with packed representation for mapped/unmapped rune metadata.
  - Bit masks/shifts: `catSmallMask`, `catBigMask`, `indexShift`, `xorBit`, `inlineXOR`, `joinShift`, `joinMask`, `attributesMask`, `mayNeedNorm`.
  - `category` enums: `mapped`, `deviation`, `valid`, `disallowed`, `ignored`, STD3 variants, Unicode-v8 variants.
  - Join-type constants: `joiningL/D/T/R`, synthetic `joinZWJ`, `joinZWNJ`, `joinVirama`.
  - Methods: `isMapped`, `category`, `joinType`, `isModifier`, `isViramaModifier`.
- **Dependencies**:
  - Consumed by `idna.go` mapping/validation logic and `appendMapping` handling.
  - Coupled to generator output format (`gen*.go` comment indicates shared schema with generator).
- **Integration role**:
  - Canonical contract between generated tables and runtime validator/mapping engine.
  - Enables compact tables and fast branch decisions during rune scanning.
- **Risks / edge cases**:
  - Any mismatch between generator and runtime bit interpretation can cause broad validation/mapping errors.
  - Compact encoding increases maintenance risk; seemingly small constant changes are high-impact.
- **Study notes**:
  - Treat this as “ABI” for generated IDNA metadata.
  - When debugging mapping issues, inspect `info.category()` and `Profile.simplify(...)` interaction first.

