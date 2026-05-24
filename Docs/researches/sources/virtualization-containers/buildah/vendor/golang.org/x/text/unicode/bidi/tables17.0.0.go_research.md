# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/bidi/tables17.0.0.go

Source group: `group-028141-a14a613c9d2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/bidi/tables17.0.0.go`

**Purpose**
- Generated Unicode BiDi lookup table implementation for Unicode **17.0.0** (`UnicodeVersion = "17.0.0"`), gated by `//go:build go1.27`.
- Provides fast UTF-8 byte/string to BiDi-property lookup via compact trie arrays.

**Important symbols / configuration**
- `UnicodeVersion`: pins data version.
- `xorMasks`: bracket-pair reversal masks used with encoded bracket metadata.
- `bidiTrie` + `newBidiTrie`: trie handle (stateless shell; data is in global arrays).
- Lookup APIs:
  - `lookup([]byte) (v uint8, sz int)` and `lookupString(string)`: validated decode, report consumed byte count.
  - `lookupUnsafe([]byte)` and `lookupStringUnsafe(string)`: assume valid/full UTF-8, no safety checks.
- Core tables:
  - `bidiValues [17280]uint8` (class + bracket metadata payload).
  - `bidiIndex [1664]uint16` (compressed trie index).
- Size/checkpoint metadata is embedded in comments (helps regeneration/consistency checks).

**Dependencies**
- Internal dependency on `bidi` package decoding logic (notably class/bit interpretation from `trieval.go`).
- No runtime external deps; all data is static generated code.

**Integration role**
- This is the data plane for BiDi classification in `golang.org/x/text/unicode/bidi`.
- Higher-level BiDi algorithm code calls these lookups per rune to obtain class + bracket info.

**Risks**
- `unsafe` lookup variants can panic or misread if caller passes incomplete/invalid UTF-8.
- Safe lookup returns `v=0` for illegal sequences while advancing width; misuse of `v` without checking decode validity/size handling can hide malformed input issues.
- Vendor drift risk: Unicode semantics depend on regeneration; stale tables can diverge from upstream behavior.
- Build-tag lock (`go1.27`) means behavior/table source may differ from other Go-version-specific generated files.

**Study notes**
- Read `lookup*` control flow as a hand-rolled UTF-8 decoder feeding a two-level compressed trie (`bidiIndex` → `bidiValues`).
- The `v uint8` is not just class; upper bits may encode bracket pairing metadata (see `trieval.go` bit layout).
- The heavy table body is generated artifact; focus review on decoder edge cases, table versioning, and caller contracts.

---

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/bidi/trieval.go`

**Purpose**
- Defines the BiDi class model and bit-level encoding contract used by generated trie values.

**Important symbols / configuration**
- `type Class uint`: canonical BiDi class type.
- Enum constants:
  - Base classes: `L, R, EN, ES, ET, AN, CS, B, S, WS, ON, BN, NSM, AL, Control`.
  - Formatting/isolate controls: `LRO, RLO, LRE, RLE, PDF, LRI, RLI, FSI, PDI`.
  - `numClass`: boundary marker for base classes.
  - `unknownClass`: sentinel (`^Class(0)`).
- Bit packing contract for trie entries:
  - Bits `3..0`: class.
  - Bit `4` (`openMask`): bracket open/close.
  - Bits `7..5` (`xorMaskShift`): bracket XOR mask index.

**Dependencies**
- Consumed by generated table files (e.g., `tables17.0.0.go`) and BiDi resolution logic that decodes `uint8` table values into class/bracket semantics.

**Integration role**
- Serves as ABI between generated data and runtime BiDi processing: enum meanings + bit masks must stay consistent with table generation.

**Risks**
- Any mismatch between this encoding definition and generated table generator output causes silent misclassification (especially bracket pairing behavior).
- `numClass`/ordering changes are high-risk because table low-nibble class IDs are positional.

**Study notes**
- Treat this file as the decoding schema for `bidiValues` bytes.
- When debugging class anomalies, verify: (1) low 4-bit class ID, (2) bracket-open bit, (3) XOR mask index mapping (`xorMasks` in table file).

