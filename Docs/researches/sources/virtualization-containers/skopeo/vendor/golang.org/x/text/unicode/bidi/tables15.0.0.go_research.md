# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/bidi/tables15.0.0.go

Source group: `group-037674-4eba6b615651`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/bidi/bidi.go`

- **Purpose**
  - Public-facing bidi API: paragraph setup (`SetBytes`, `SetString`), ordering computation (`Order`, `Line`), run access (`Ordering`, `Run`), and simple reverse helpers.
- **Important symbols / config**
  - `Direction` (`LeftToRight`, `RightToLeft`, `Mixed`, `Neutral`).
  - `Option` + `DefaultDirection` for base paragraph direction override.
  - `Paragraph` state: raw bytes, rune classes, bracket metadata, computed `Ordering`.
  - `AppendReverse` / `ReverseString`: reverse text while mirroring brackets.
- **Dependencies**
  - Uses `LookupRune` (from `prop.go`) for class/bracket properties.
  - Calls internal engine via `newParagraph(...).getLevels(...)` path (`core.go`).
  - Depends on bracket type/value prep consumed by `bracket.go` rule N0 handling.
- **Integration role**
  - Entry point wrapper around lower-level UAX#9 implementation; converts text into class/bracket arrays and exposes run-level results.
- **Risks / caveats**
  - `RunAt` logic appears incorrect: it keeps iterating after first hit, so later runs can overwrite `runNumber`.
  - `Ordering.Direction()` dereferences `o.directions[0]`; can panic on empty ordering.
  - `Line(start,end)` and `Run(i)` rely on caller-valid indices (no guard checks).
  - API notes “UNDER CONSTRUCTION”; backward compatibility is not guaranteed.
- **Study notes**
  - Read this file as API shell; actual bidi correctness is in `core.go` + `bracket.go`.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/bidi/bracket.go`

- **Purpose**
  - Implements UAX#9 paired-bracket processing (BD14–BD16, rule N0), ported from Unicode reference Java implementation.
- **Important symbols / config**
  - `bracketType`: `bpNone`, `bpOpen`, `bpClose`.
  - `bracketPair{opener, closer}` and `bracketPairer` state machine.
  - `maxPairingDepth = 63` hard cap for nested openers.
  - Key flow: `locateBrackets` → `resolveBrackets` → `assignBracketType`.
- **Dependencies**
  - Operates on `isolatingRunSequence` from `core.go`.
  - Uses `pairTypes`/`pairValues` prepared by `Paragraph.prepareInput` in `bidi.go`.
- **Integration role**
  - Injected between weak-type and neutral-type resolution in the core bidi pipeline to ensure paired brackets resolve consistently.
- **Risks / caveats**
  - Canonical-equivalence normalization is required by caller; this file assumes pair values are already normalized.
  - On depth overflow, it clears opener state and exits bracket pairing early.
  - Sorting `pairPositions` inside close-bracket scan adds avoidable overhead.
- **Study notes**
  - Focus on `classifyPairContent` and `classBeforePair`; they encode N0(b/c/d) decision logic.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/bidi/core.go`

- **Purpose**
  - Core Unicode Bidirectional Algorithm engine (single paragraph), including explicit levels, isolating run sequences, weak/neutral resolution, implicit levels, and reordering.
- **Important symbols / config**
  - `level` (`int8`), `implicitLevel = -1`, `maxDepth = 125`.
  - `paragraph` state (`initialTypes`, `resultTypes`, `resultLevels`, isolate match maps).
  - Main pipeline: `run()` with X/W/N/I/L-stage methods.
  - Reordering helpers: `computeReordering`, `computeMultilineReordering`.
- **Dependencies**
  - Uses bracket resolution hook `resolvePairedBrackets` (`bracket.go`).
  - Input `types/pairTypes/pairValues` comes from `bidi.go` preprocessing + `prop.go` classification.
- **Integration role**
  - Algorithmic backbone consumed by higher-level `Paragraph.Order` / `Paragraph.Line`.
- **Risks / caveats**
  - `getLevels` / `getReordering` call `validateLineBreaks(...)` but ignore returned errors.
  - Several assertions use `log.Panic*`; malformed/internal-inconsistent data can panic rather than return error.
  - Strict validation rejects empty type input at `newParagraph`.
- **Study notes**
  - Best reading order: `run()` first, then `determineExplicitEmbeddingLevels`, `determineIsolatingRunSequences`, and per-sequence W/N/I methods.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/bidi/prop.go`

- **Purpose**
  - Rune/property lookup layer: maps UTF-8 input to bidi class + bracket metadata.
- **Important symbols / config**
  - `Properties{entry,last}` with methods `Class`, `IsBracket`, `IsOpeningBracket`, `reverseBracket`.
  - `Lookup`, `LookupString`, `LookupRune` optimized UTF-8 decoders using generated trie tables.
  - `controlByteToClass` maps control pseudo-class nibble to actual bidi control classes.
- **Dependencies**
  - Uses generated trie/index/value tables from `tables15.0.0.go`.
  - Serves `bidi.go` preprocessing and reverse utilities.
- **Integration role**
  - Fast classification front-end feeding the entire bidi algorithm.
- **Risks / caveats**
  - `Lookup`/`LookupString` index `s[0]` directly; empty input would panic if caller violates precondition.
  - Invalid UTF-8 handling intentionally differs from generic trie behavior (returns width 1 in many invalid cases).
- **Study notes**
  - `entry` bit packing is central: low nibble class, high bits bracket metadata/xor-mask selector.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/bidi/tables15.0.0.go`

- **Purpose**
  - Generated Unicode 15.0.0 data tables and trie lookup implementation for bidi properties.
- **Important symbols / config**
  - `UnicodeVersion = "15.0.0"`.
  - `xorMasks` for bracket mirroring.
  - `bidiTrie` methods (`lookup`, `lookupString`, `lookupUnsafe`, `lookupValue`).
  - Large static arrays: `bidiValues` (class/metadata payload) and `bidiIndex` (UTF-8 trie navigation).
  - Build tag `//go:build !go1.27`.
- **Dependencies**
  - Consumed by `prop.go` lookup functions and bracket reversal behavior.
- **Integration role**
  - Data source enabling O(1)-style property lookup without runtime Unicode table parsing.
- **Risks / caveats**
  - Generated file: manual edits are unsafe and non-durable.
  - Large embedded tables increase binary/data footprint.
  - Unicode/version drift risk if generator inputs are not periodically updated.
- **Study notes**
  - Treat as generated artifact; reason about semantics via `prop.go` rather than raw table contents.

