# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/net/idna/trie12.0.0.go

Source group: `group-028095-892c0bc5f262`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/net/idna/go118.go`
- **Purpose:** Go 1.18+ build-gated config file setting default IDNA lookup behavior.
- **Important symbols/config:** `const transitionalLookup = false`; `//go:build go1.18`.
- **Dependencies:** None beyond package-level constant consumption.
- **Integration role:** Feeds profile initialization in `idna10.0.0.go` (`lookup.transitional`) so Go 1.18+ defaults to non-transitional processing.
- **Risks:** Subtle behavior shift across toolchains if callers assume transitional mappings (e.g., `ß -> ss`) during lookup.
- **Study notes:** This file exists only to split defaults by compiler version; logic lives elsewhere.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/net/idna/idna10.0.0.go`
- **Purpose:** Main IDNA implementation for `go1.10` builds, combining UTS #46 mapping + IDNA2008 validation + punycode conversion.
- **Important symbols/config:**
  - Public API: `ToASCII`, `ToUnicode`, `New`, `Option` funcs (`MapForLookup`, `ValidateForRegistration`, `BidiRule`, etc.).
  - Core engine: `(*Profile).process`.
  - Preset profiles: `Punycode`, `Lookup`, `Display`, `Registration`.
  - Validation/mapping: `validateAndMap`, `validateRegistration`, `validateFromPunycode`, `validateLabel`, joiner state machine (`joinStates`).
  - Config split point: `transitionalLookup` (from `go118.go`/`pre_go118.go`).
- **Dependencies:** `golang.org/x/text/secure/bidirule`, `golang.org/x/text/unicode/bidi`, `golang.org/x/text/unicode/norm`, generated trie/tables (`trie`, `info`, mappings), local punycode (`encode`/`decode`).
- **Integration role:** This is the operational heart of vendored IDNA behavior used by Buildah’s dependency graph for domain normalization/validation.
- **Risks:**
  - Error model returns partially processed strings with errors; downstream misuse can accept sanitized-but-invalid output.
  - Behavior varies by options/profile and Go build tags; portability surprises between environments.
  - Complex Unicode/joiner/Bidi logic is correctness-sensitive; regressions likely if generated tables and logic drift.
- **Study notes:** Compare with `idna9.0.0.go` to understand modernized bidi handling and mapping return shape (`(mapped, isBidi, err)`).

### `sources/virtualization-containers/buildah/vendor/golang.org/x/net/idna/idna9.0.0.go`
- **Purpose:** Legacy fallback implementation for `!go1.10` builds.
- **Important symbols/config:**
  - Same API/profile surface as 10.0.0 variant.
  - `//go:build !go1.10`.
  - `MapForLookup` explicitly enables `RemoveLeadingDots(true)`.
  - Mapping signature differs: `mapping func(*Profile, string) (string, error)`.
  - `lookup` preset hardcodes `transitional: true` and `removeLeadingDots: true`.
  - `validateLabel` performs per-label bidi check directly (`p.bidirule`), unlike 10.0.0’s accumulated bidi pass.
- **Dependencies:** Similar minus direct `unicode/bidi` import; still uses `bidirule`, `norm`, trie, punycode helpers.
- **Integration role:** Compatibility path for old Go toolchains; kept in vendor for multi-version build reproducibility.
- **Risks:** Divergent semantics vs `idna10.0.0.go` (transitional default, bidi flow, leading-dot behavior) can change outputs/errors across build targets.
- **Study notes:** Treat as behaviorally close but not identical; build tag determines which source is authoritative.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/net/idna/pre_go118.go`
- **Purpose:** Pre-Go-1.18 counterpart to `go118.go`.
- **Important symbols/config:** `const transitionalLookup = true`; `//go:build !go1.18`.
- **Dependencies:** None; consumed by profile initialization in `idna10.0.0.go`.
- **Integration role:** Keeps lookup profile transitional by default on older compilers.
- **Risks:** Cross-version behavior mismatch if binaries are built with different Go versions.
- **Study notes:** Tiny file, but it controls user-visible normalization differences.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/net/idna/punycode.go`
- **Purpose:** RFC 3492 punycode encoder/decoder used by IDNA label conversion.
- **Important symbols/config:**
  - Core funcs: `decode`, `encode`.
  - Overflow-safe math: `madd`.
  - Digit codecs: `decodeDigit`, `encodeDigit`.
  - Bias adaptation: `adapt`.
  - RFC constants: `base`, `damp`, `initialBias`, `initialN`, `skew`, `tmin`, `tmax`.
- **Dependencies:** `math`, `strings`, `unicode/utf8`, local `labelError` for code `A3`.
- **Integration role:** Called by `process` when handling `xn--` labels and when emitting A-labels in `ToASCII`.
- **Risks:** Any arithmetic/overflow bug can corrupt IDN conversion or cause rejection; correctness tightly coupled to RFC details.
- **Study notes:** Good standalone unit-test target because algorithm boundaries are explicit.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/net/idna/trie.go`
- **Purpose:** Sparse trie block lookup utilities for generated IDNA property tables.
- **Important symbols/config:** `valueRange`, `sparseBlocks`, `idnaSparse`, `lookup`.
- **Dependencies:** Generated arrays `idnaSparseValues`/`idnaSparseOffset`; `idnaTrie` type from other generated code.
- **Integration role:** Low-level data access backing `trie.lookupString(...)` calls used throughout mapping/validation.
- **Risks:** Binary-search or stride misinterpretation would systematically misclassify runes.
- **Study notes:** Performance-critical table access path; intentionally avoids eager table linking (`var trie = &idnaTrie{}` comment).

### `sources/virtualization-containers/buildah/vendor/golang.org/x/net/idna/trie12.0.0.go`
- **Purpose:** Pre-Go-1.16 implementation of `info.appendMapping` for mapped runes.
- **Important symbols/config:** `//go:build !go1.16`; uses legacy `mappings` encoding where length is embedded in data.
- **Dependencies:** `info` bit layout (`indexShift`, `xorBit`, `inlineXOR`), tables `mappings`, `xorData`.
- **Integration role:** Converts mapped/deviation categories into replacement bytes in `validateAndMap`.
- **Risks:** Byte-level XOR/mapping logic is compact and easy to break; relies on exact table encoding contract.
- **Study notes:** Compare with `trie13.0.0.go` for the Go 1.16+ table index format change.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/net/idna/trie13.0.0.go`
- **Purpose:** Go 1.16+ `appendMapping` variant using separate `mappingIndex` table.
- **Important symbols/config:** `//go:build go1.16`; direct slice bounds via `mappingIndex[p]:mappingIndex[p+1]`.
- **Dependencies:** Same bitfields/XOR tables as pre-1.16 path plus `mappingIndex`.
- **Integration role:** Same functional role as `trie12.0.0.go`, selected by build tags.
- **Risks:** Incorrect index table generation would return wrong mapped strings or panic on bounds.
- **Study notes:** Cleaner than length-prefixed scheme; behavior should match older variant for identical data.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/net/idna/trieval.go`
- **Purpose:** Defines trie value encoding/decoding primitives for IDNA rune metadata.
- **Important symbols/config:**
  - Core type: `type info uint16`.
  - Bitfield constants: category masks, mapping/index bits, join bits, attributes (`rtl`, `modifier`, `viramaModifier`), `mayNeedNorm`.
  - Categories: `mapped`, `deviation`, `valid`, `disallowed`, `ignored`, etc.
  - Methods: `isMapped`, `category`, `joinType`, `isModifier`, `isViramaModifier`.
- **Dependencies:** Consumed by trie mapping/validation code and `appendMapping` implementations.
- **Integration role:** Semantic bridge from compressed Unicode tables to high-level IDNA policy decisions.
- **Risks:** Bitfield contract is a single point of truth; any mismatch with generated tables causes widespread misbehavior.
- **Study notes:** Read this first when debugging rune classification anomalies; it explains table value interpretation.

