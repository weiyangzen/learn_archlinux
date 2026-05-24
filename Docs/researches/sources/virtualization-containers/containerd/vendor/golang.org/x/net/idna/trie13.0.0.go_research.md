# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/net/idna/trie13.0.0.go

Source group: `group-029125-ba61cbc7a01d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/net/idna/go118.go`
- Purpose: Go 1.18+ override for IDNA lookup behavior.
- Important symbols/config: `const transitionalLookup = false`; build tag `//go:build go1.18`.
- Dependencies: none (package-local constant only).
- Integration role: feeds profile defaults in `idna10.0.0.go` (`lookup.transitional`).
- Risks: semantic drift across Go toolchains if callers assume transitional mapping (e.g., `ß` handling).
- Study notes: paired with `pre_go118.go`; this file flips only one policy bit.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/net/idna/idna10.0.0.go`
- Purpose: main IDNA implementation for Go 1.10+, with UTS #46 mapping/validation and RFC-based checks.
- Important symbols/config: `Profile`, `Option`, `MapForLookup`, `ValidateForRegistration`, `process`, `validateAndMap`, `validateLabel`, predefined profiles (`Punycode`, `Lookup`, `Display`, `Registration`).
- Dependencies: `golang.org/x/text/secure/bidirule`, `golang.org/x/text/unicode/bidi`, `golang.org/x/text/unicode/norm`, plus local trie/punycode tables/helpers.
- Integration role: central API layer (`ToASCII`, `ToUnicode`, `New`) used by consumers; orchestrates mapping, label iteration, punycode decode/encode, bidi/joiner/hyphen/DNS length checks.
- Risks: partial-output-on-error behavior may surprise strict callers; many behavior switches via options and Go-version constants; bidi/joiner correctness depends on generated trie data; compatibility differences vs older branch.
- Study notes: key architecture is “profile + pipeline”; compare with `idna9.0.0.go` for behavior changes (bidi handling stage, mapping signatures, `transitionalLookup` default source).

## `sources/virtualization-containers/containerd/vendor/golang.org/x/net/idna/idna9.0.0.go`
- Purpose: fallback IDNA implementation for pre-Go-1.10 toolchains.
- Important symbols/config: same surface API as `idna10.0.0.go`; build tag `//go:build !go1.10`; `MapForLookup` includes `RemoveLeadingDots(true)`.
- Dependencies: `bidirule`, `norm`, local trie/punycode. No `unicode/bidi` import in this branch.
- Integration role: compatibility branch selected only on old compilers; preserves mostly same profile/options model.
- Risks: behavior divergence from Go 1.10+ path (mapping function signature, bidi validation placement, default transitional/leading-dot policy in predefined profiles).
- Study notes: useful for understanding historical semantics and why modern branch split exists.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/net/idna/pre_go118.go`
- Purpose: pre-Go-1.18 companion constant file.
- Important symbols/config: `const transitionalLookup = true`; build tag `//go:build !go1.18`.
- Dependencies: none.
- Integration role: sets older default transitional lookup mode consumed by lookup profile initialization.
- Risks: same codebase yields different default IDNA mapping across compiler versions.
- Study notes: direct counterpart to `go118.go`; policy toggle only.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/net/idna/punycode.go`
- Purpose: RFC 3492 punycode codec implementation.
- Important symbols/config: constants (`base`, `damp`, `initialBias`, etc.), `decode`, `encode`, `adapt`, `madd`, `decodeDigit`, `encodeDigit`.
- Dependencies: `math`, `strings`, `unicode/utf8`, plus local `labelError` for error codes.
- Integration role: used by IDNA processing when converting A-label/U-label (`xn--` prefix handling).
- Risks: overflow/invalid-sequence paths must remain correct; max output guard (`len(output) >= 1024`) is a policy limit; panic in `encodeDigit` indicates internal invariant dependence.
- Study notes: implementation uses `int32` math explicitly for deterministic overflow behavior across architectures.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/net/idna/trie.go`
- Purpose: sparse trie block lookup infrastructure for IDNA rune metadata.
- Important symbols/config: `valueRange`, `sparseBlocks`, global `idnaSparse`, `trie = &idnaTrie{}`, method `lookup`.
- Dependencies: generated arrays `idnaSparseValues`, `idnaSparseOffset`; `idnaTrie` type from other generated files.
- Integration role: foundational lookup primitive used by mapping/validation logic to classify runes.
- Risks: correctness tightly coupled to generated table layout; binary-search/range math errors would corrupt all classifications.
- Study notes: comment indicates link-size optimization by avoiding unconditional table linking.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/net/idna/trie12.0.0.go`
- Purpose: pre-Go-1.16 mapping expansion helper for trie info entries.
- Important symbols/config: `info.appendMapping` using direct `mappings[index:]` layout and optional XOR post-processing.
- Dependencies: generated `mappings`, `xorData`; constants from `trieval.go`.
- Integration role: invoked during `validateAndMap` for mapped/deviation categories.
- Risks: index/xor arithmetic is compact and fragile; wrong table assumptions produce invalid UTF-8 output mapping.
- Study notes: replaced in Go 1.16+ by indexed-slice layout (`trie13.0.0.go`).

## `sources/virtualization-containers/containerd/vendor/golang.org/x/net/idna/trie13.0.0.go`
- Purpose: Go 1.16+ variant of `appendMapping`.
- Important symbols/config: build tag `//go:build go1.16`; mapping extraction via `mappingIndex[p]:mappingIndex[p+1]`; same XOR branch as older file.
- Dependencies: `mappings`, `mappingIndex`, `xorData`, `info` bit layout.
- Integration role: active mapping decoder on modern toolchains; same call sites as trie12 variant.
- Risks: depends on consistency between index table and mapping blob; XOR inline/non-inline paths still sensitive to malformed metadata.
- Study notes: change is table-format evolution, not algorithmic behavior intent.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/net/idna/trieval.go`
- Purpose: shared bit-level schema for interpreting trie values (`info`) and IDNA categories/join classes.
- Important symbols/config: `type info uint16`, category constants (`mapped`, `deviation`, `valid`, `disallowed`, etc.), bit masks (`xorBit`, `inlineXOR`, `mayNeedNorm`, attribute/join masks), helper methods (`isMapped`, `category`, `joinType`, `isModifier`, `isViramaModifier`).
- Dependencies: consumed by mapping/validation code and trie mapping helpers.
- Integration role: semantic contract between generated data tables and runtime logic.
- Risks: any mismatch between generator and runtime interpretation breaks classification globally.
- Study notes: this is the key decoding spec; understanding these bits is prerequisite for debugging IDNA behavior.

