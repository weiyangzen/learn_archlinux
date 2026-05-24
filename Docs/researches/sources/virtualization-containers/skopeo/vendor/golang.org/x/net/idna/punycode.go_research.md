# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/net/idna/punycode.go

Source group: `group-037615-46efe2d88c0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/idna/idna.go`

- **Purpose:** Core IDNA2008/UTS#46 processing pipeline for domain conversion and validation (`ToASCII`/`ToUnicode`) with configurable profiles.
- **Important symbols/configuration:** `Profile`, `Option`, `New`, preset profiles (`Punycode`, `Lookup`, `Display`, `Registration`), and option builders like `MapForLookup`, `ValidateForRegistration`, `Transitional`, `VerifyDNSLength`, `CheckHyphens`, `CheckJoiners`, `BidiRule`.
- **Version-sensitive behavior:** `unicode16` and `code16` switch error-code and validation behavior by Unicode runtime version; `transitionalLookup` is `false` by default.
- **Core flow:** `process` does mapping/normalization, optional leading-dot removal, label iteration, ACE (`xn--`) decode/encode, per-label validation, optional bidi enforcement, and DNS length checks.
- **Validation internals:** `validateLabel` enforces hyphen rules, optional Unicode-16 delayed rune validity checks, STD3 ASCII restriction, and joiner-context state machine (`joinStates`).
- **Dependencies:** `golang.org/x/text/secure/bidirule`, `golang.org/x/text/unicode/bidi`, `golang.org/x/text/unicode/norm`, plus local trie and punycode helpers.
- **Integration role:** Main API surface of vendored `idna`; other code using `golang.org/x/net/idna` relies on these profiles and behaviors for domain normalization/validation.
- **Risks/notes:** Returns partially processed strings on error by design; behavior can shift with Unicode version and profile options; strict checks (`VerifyDNSLength`, `ValidateLabels`, bidi/joiner rules) may reject real-world but nonconformant host labels.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/idna/punycode.go`

- **Purpose:** RFC 3492 Punycode encode/decode engine used by IDNA ACE label conversion.
- **Important symbols/configuration:** RFC parameters (`base`, `damp`, `initialBias`, `initialN`, `skew`, `tmin`, `tmax`), `decode`, `encode`, `adapt`, `madd`.
- **Safety mechanics:** Uses `int32` arithmetic with explicit overflow detection (`madd`); decode checks malformed input and caps decoded rune count (`len(output) >= 1024`).
- **Unicode-16 nuance:** `encode` rejects `U+FFFD` when `unicode16` is active (`labelError` `"A3"` path).
- **Dependencies:** `math`, `strings`, `unicode/utf8`, and local error helpers (`punyError`, `labelError`, `code16`).
- **Integration role:** Called from `idna.go` during per-label ACE decode (`decode`) and re-encode (`encode`) in `process`.
- **Risks/notes:** Malformed or overflow cases map to punycode label errors; behavior consistency depends on shared error-code/version toggles from `idna.go`.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/idna/trie.go`

- **Purpose:** Sparse trie block lookup utility for rune metadata used by IDNA mapping/validation.
- **Important symbols/configuration:** `valueRange`, `sparseBlocks`, `idnaSparse`, and `(*sparseBlocks).lookup`.
- **Algorithm:** For each block index, reads header then binary-searches range entries; returns value with stride arithmetic (`r.value + (b-r.lo)*stride`).
- **Dependency linkage:** Uses generated tables (`idnaSparseValues`, `idnaSparseOffset`) and `idnaTrie` type from companion generated files.
- **Integration role:** Underpins `trie.lookupString` consumers in `idna.go` (mapping categories, bidi/joining attributes, normalization hints).
- **Risks/notes:** Correctness depends on generated table integrity/order; low-level table lookup means bad table data would propagate directly into validation decisions.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/idna/trieval.go`

- **Purpose:** Defines packed-bit schema for trie values and helper accessors for IDNA category/joining/attribute interpretation.
- **Important symbols/configuration:** `type info uint16`, bit masks/shifts (`catSmallMask`, `catBigMask`, `indexShift`, `xorBit`, `inlineXOR`, `joinShift`, `attributesMask`, `mayNeedNorm`), `category` enum values, join-type constants.
- **Helpers:** `isMapped`, `category`, `joinType`, `isModifier`, `isViramaModifier`.
- **Integration role:** Decoding layer between raw trie values and higher-level logic in `idna.go` (`simplify`, joiner checks, mapping application).
- **Dependencies:** Shared with generator pipeline (`gen_trieval.go` origin) and generated trie data; no external imports.
- **Risks/notes:** Bit-layout contract is strict; any generator/runtime mismatch would silently skew category/joining interpretation and thus domain validity outcomes.

