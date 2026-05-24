# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/bidi/tables15.0.0.go

Source group: `group-028140-78fe847fc2e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/bidi/bidi.go`
- **Purpose:** Public-facing API layer for bidi paragraph processing: input setup, direction detection, run extraction, and simple reversal helpers.
- **Important symbols/configuration:** `Direction` (`LeftToRight`, `RightToLeft`, `Mixed`, `Neutral`), `Option`/`DefaultDirection`, `Paragraph` (`SetBytes`, `SetString`, `Order`, `Line`, `RunAt`), `Ordering`, `Run`, `AppendReverse`, `ReverseString`.
- **Dependencies:** Uses `LookupRune`/`Properties` from `prop.go`, and `newParagraph`/level resolution from `core.go`; bracket metadata (`pairTypes`, `pairValues`) is prepared here for `bracket.go`.
- **Integration role:** Bridges raw UTF-8 text to internal algorithm inputs (`types`, bracket pairing info), then exposes visual runs to callers.
- **Risks:** `Ordering.Direction()` assumes at least one run (possible panic on empty ordering); `RunAt` keeps iterating after match and can select the wrong run; `Line(start,end)` has no bounds checks; `Run.Pos()` uses inclusive end (`start+len-1`) which is easy to misuse.
- **Study notes:** `prepareInput` truncates at first paragraph separator class `B`; default direction only seeds paragraph level and is overridden by strong directional content.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/bidi/bracket.go`
- **Purpose:** Implements UAX#9 paired bracket handling (BD14–BD16, rule N0) for isolating run sequences.
- **Important symbols/configuration:** `bracketType` (`bpNone`, `bpOpen`, `bpClose`), `bracketPair`, `bracketPairer`, `maxPairingDepth=63`, `resolvePairedBrackets`, `locateBrackets`, `assignBracketType`.
- **Dependencies:** Uses `isolatingRunSequence`/`Class` from `core.go`; relies on caller-supplied `pairTypes` and canonicalized `pairValues`.
- **Integration role:** Runs after weak type resolution and before neutral resolution; mutates per-sequence bidi classes so matched brackets resolve consistently.
- **Risks:** If opener depth hits 63, it clears state and returns early (drops further pairing); correctness depends on external canonicalization of bracket equivalents; repeated sorting in `locateBrackets` can be a hot path for bracket-heavy text.
- **Study notes:** N0 treats `EN`/`AN` as `R` in this phase; adjacent `NSM` near brackets can be reassigned with bracket direction.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/bidi/core.go`
- **Purpose:** Core Unicode Bidirectional Algorithm engine (paragraph-level + line reordering utilities), ported from Unicode reference implementation.
- **Important symbols/configuration:** `paragraph`, `level` (`implicitLevel=-1`), `directionalStatusStack`, `maxDepth=125`, pipeline in `run()` (`determineMatchingIsolates` → X rules → W/N/I rules), `computeReordering`, validation helpers.
- **Dependencies:** `resolvePairedBrackets` from `bracket.go`; class/paired-bracket inputs prepared upstream in `bidi.go`; uses `fmt` and `log`.
- **Integration role:** Main computational backend called by `newParagraph`; produces `resultTypes`/`resultLevels` and visual reordering maps.
- **Risks:** Multiple internal `log.Panic*` assertions (`assertOnly`, etc.) can crash on unexpected state; `validateLineBreaks` is called but returned errors are ignored in `getLevels`/`getReordering`; algorithm assumes single-paragraph contract from callers.
- **Study notes:** Isolate matching (`matchingPDI`, `matchingIsolateInitiator`) is foundational; rules X9-removal is modeled logically (not physically removing runes), then levels are patched back for removed controls.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/bidi/prop.go`
- **Purpose:** Rune property lookup layer for bidi class and bracket metadata, backed by generated trie tables.
- **Important symbols/configuration:** `Properties` (`entry`, `last`), `Class()`, `IsBracket()`, `IsOpeningBracket()`, `reverseBracket()`, `Lookup`, `LookupString`, `LookupRune`, `controlByteToClass`.
- **Dependencies:** Generated trie/data (`newBidiTrie`, `bidiValues`, `bidiIndex`, `xorMasks`) from `tables15.0.0.go`; `unicode/utf8`.
- **Integration role:** Used by `bidi.go` preprocessing and reverse helpers; provides bracket flags and class decoding used throughout algorithm.
- **Risks:** `Lookup`/`LookupString` index `s[0]` directly (caller must ensure non-empty input); control-class decoding depends on `last` byte nibble coupling; malformed UTF-8 handling intentionally differs from generic trie behavior.
- **Study notes:** Low nibble of `entry` encodes class; high bits encode bracket/open/xor-mask metadata used for mirroring.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/bidi/tables15.0.0.go`
- **Purpose:** Generated Unicode 15.0.0 bidi data tables and trie lookup implementation.
- **Important symbols/configuration:** `UnicodeVersion = "15.0.0"`, build tag `//go:build !go1.27`, `bidiTrie` lookup methods, `bidiValues`, `bidiIndex`, `xorMasks`.
- **Dependencies:** Consumed by `prop.go` (`newBidiTrie`, lookup paths, bracket mirroring masks).
- **Integration role:** Data backbone for all class/bracket property queries; performance-critical for scanning text.
- **Risks:** Huge generated static asset (maintenance/regeneration burden); Unicode/version drift can silently alter behavior; accidental manual edits would corrupt semantic mapping.
- **Study notes:** Entry encoding is compact and multi-purpose (class + bracket metadata), which explains specialized decoding logic in `prop.go`.

