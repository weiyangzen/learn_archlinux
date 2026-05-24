# Research: sources/virtualization-containers/moby/vendor/golang.org/x/text/unicode/bidi/tables15.0.0.go

Source group: `group-034343-4125e0280e17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/text/unicode/bidi/bidi.go`
- **Purpose:** Public-facing bidi API layer (`Paragraph`, `Ordering`, `Run`) on top of the core UAX#9 engine. Handles input preparation, paragraph slicing at `B` separator, run segmentation, and convenience reverse helpers.
- **Important symbols/config:**
  - `Direction` enum: `LeftToRight`, `RightToLeft`, `Mixed`, `Neutral`.
  - `Option` pattern with `DefaultDirection`.
  - `Paragraph.prepareInput()` computes `types`, `pairTypes`, `pairValues` via `LookupRune`.
  - `Order()` calls `newParagraph(...)` and converts resolved levels into visual runs with `calculateOrdering`.
  - `AppendReverse` / `ReverseString` reverse characters and mirror brackets.
- **Dependencies:** `bytes` stdlib; internal `LookupRune`, `Class`, `bracketType`, `newParagraph`, `level`.
- **Integration role:** Entry point used by callers in vendored `x/text` to get bidi runs and directionality without directly handling embedding levels.
- **Risks:**
  - `Ordering.Direction()` assumes at least one run (`o.directions[0]`), so empty/zero-value usage can panic.
  - `RunAt` keeps scanning after finding a match; likely returns the last run for many positions.
  - `RunAt` position semantics are ambiguous (counts runes, not bytes).
  - `SetString` stores `[]byte(s)` without copy guarantees across later mutation patterns.
- **Study notes:** Pair this with `core.go` for actual UAX#9 resolution and with `prop.go` for property classification performance behavior.

## `sources/virtualization-containers/moby/vendor/golang.org/x/text/unicode/bidi/bracket.go`
- **Purpose:** Implements UAX#9 bracket-pairing logic (BD14–BD16, N0), ported from Unicode’s Java reference.
- **Important symbols/config:**
  - `bracketType` (`bpNone`, `bpOpen`, `bpClose`) and `bracketPair`.
  - `resolvePairedBrackets` entrypoint operating on an `isolatingRunSequence`.
  - `maxPairingDepth = 63` guard.
  - `locateBrackets`, `classifyPairContent`, `classBeforePair`, `assignBracketType`, `setBracketsToType`.
- **Dependencies:** `container/list`, `sort`, `fmt`; internal `Class` constants (`ON`, `L`, `R`, `EN`, `AN`, `NSM`, etc.), run-sequence data from `core.go`.
- **Integration role:** Mid-pipeline resolver called from `core.go` between weak-type and neutral-type resolution; ensures paired brackets resolve consistently.
- **Risks:**
  - On depth overflow, `locateBrackets` clears opener state and returns early, potentially dropping later bracket resolution.
  - `sort.Sort` inside close-bracket handling adds overhead for long bracket-heavy text.
  - Correctness depends on caller-supplied canonicalized `pairValues`; bad normalization upstream degrades behavior.
- **Study notes:** Validate behavior on deeply nested brackets and mixed-script text with isolates; this file is correctness-critical for security-sensitive bidi contexts.

## `sources/virtualization-containers/moby/vendor/golang.org/x/text/unicode/bidi/core.go`
- **Purpose:** Core Unicode Bidirectional Algorithm engine (paragraph-level + line-level), including explicit embeddings, isolates, weak/neutral resolution, implicit levels, and reordering maps.
- **Important symbols/config:**
  - `level` (`int8`) with `implicitLevel = -1`.
  - `paragraph` state: `initialTypes`, `resultTypes`, `resultLevels`, bracket metadata, isolate matching arrays.
  - `maxDepth = 125` embedding depth limit.
  - Main flow in `paragraph.run()`: matching isolates → paragraph level → X-rules → per-IRS W/N/I rules → X9 restoration.
  - Output helpers: `getLevels`, `getReordering`, `computeReordering`.
- **Dependencies:** `fmt`, `log`; internal bracket resolver (`resolvePairedBrackets`) and type utilities/constants.
- **Integration role:** Algorithmic backbone invoked by `bidi.go` API; transforms bidi classes into resolved levels/reordering.
- **Risks:**
  - Multiple `log.Panic`/`Panicf` assertions can crash process on inconsistent internal state.
  - Validation helpers return errors, but some callers may ignore them.
  - Complexity and mutable shared slices make maintenance/error introduction likely without strong tests.
- **Study notes:** For auditing, trace one end-to-end sample through `determineIsolatingRunSequences` and rule groups W1–W7, N0/N1/N2, I1/I2.

## `sources/virtualization-containers/moby/vendor/golang.org/x/text/unicode/bidi/prop.go`
- **Purpose:** Fast rune/string lookup of bidi properties and bracket metadata using generated trie tables.
- **Important symbols/config:**
  - `Properties` bit-packed fields (`entry`, `last`).
  - `Class()`, `IsBracket()`, `IsOpeningBracket()`, internal `reverseBracket`.
  - `LookupRune`, `Lookup`, `LookupString` with custom UTF-8 decoding path and invalid-sequence behavior tuned for bidi/bidirule semantics.
  - `controlByteToClass` remaps packed `Control` subtype nibble to concrete bidi control class.
- **Dependencies:** `unicode/utf8`; generated globals (`trie`, `bidiValues`, `bidiIndex`, masks) from `tables*.go`.
- **Integration role:** Property frontend used during input prep and reversal/mirroring; performance-sensitive hot path.
- **Risks:**
  - `Lookup`/`LookupString` index `s[0]`; empty input must be guarded by caller.
  - Custom UTF-8 error-size semantics differ from generic trie patterns; easy to misuse if assumptions differ.
- **Study notes:** Compare this path with generated trie helpers in `tables15.0.0.go` to understand why the custom decoder exists (bidirule compatibility + perf).

## `sources/virtualization-containers/moby/vendor/golang.org/x/text/unicode/bidi/tables15.0.0.go`
- **Purpose:** Generated Unicode 15.0.0 data tables and trie accessors for bidi class/bracket properties.
- **Important symbols/config:**
  - Build tag: `//go:build !go1.27`.
  - `UnicodeVersion = "15.0.0"`.
  - `xorMasks` for bracket mirroring.
  - `bidiTrie` lookup methods (`lookup`, `lookupUnsafe`, string variants, `lookupValue`).
  - Large data blobs: `bidiValues`, `bidiIndex`.
- **Dependencies:** Consumed by `prop.go`; generated via `go generate` directives in package.
- **Integration role:** Data plane for all property lookups; correctness and coverage depend entirely on this generated artifact.
- **Risks:**
  - Manual edits are unsafe (`DO NOT EDIT` generated file).
  - Unicode/version drift risk if other components expect newer property data.
  - Build-tag split means behavior may vary by Go version if alternate table files differ.
- **Study notes:** Treat as immutable generated source; if behavior issues arise, inspect generator inputs and regeneration process, not this file directly.

