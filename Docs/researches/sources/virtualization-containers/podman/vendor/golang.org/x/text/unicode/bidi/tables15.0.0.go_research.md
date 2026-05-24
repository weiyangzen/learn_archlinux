# Research: sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/bidi/tables15.0.0.go

Source group: `group-035897-4ef9629b4fc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/bidi/bidi.go`
- **Purpose:** Public-facing bidi API (`Paragraph`, `Ordering`, `Run`) that prepares text, invokes core UAX#9 processing, and exposes run direction/order helpers plus reverse utilities.
- **Important symbols/config:** `Direction` enum (`LeftToRight`, `RightToLeft`, `Mixed`, `Neutral`), `Option`/`DefaultDirection`, `Paragraph.prepareInput`, `Paragraph.Order`, `Line`, `RunAt`, `AppendReverse`, `ReverseString`.
- **Dependencies:** Uses `LookupRune`/`Properties` from `prop.go`; calls `newParagraph` + level computation from `core.go`; bracket metadata (`bracketType`) from `bracket.go`.
- **Integration role:** Entry point used by higher layers (here vendored in Podman) to classify paragraph direction and split text into directional runs without directly handling full bidi internals.
- **Risks:** `RunAt` appears logically wrong (keeps scanning after first match, likely returning last run for many positions); `Ordering.Direction()` can panic on empty `directions`; byte-vs-rune position semantics are mixed (`Set*` returns byte counts, run APIs often use rune indices); “under construction” API warning indicates instability.
- **Study notes:** Trace flow `SetBytes/SetString -> prepareInput -> Order -> newParagraph.run -> calculateOrdering`; verify callers’ expectations for index units (bytes vs runes) before relying on `RunAt`, `Line`, and `Run.Pos`.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/bidi/bracket.go`
- **Purpose:** Implements paired-bracket resolution (UAX#9 BD14–BD16 + N0), ported from Unicode reference Java implementation.
- **Important symbols/config:** `bracketType` (`bpNone`, `bpOpen`, `bpClose`), `bracketPair`, `bracketPairer`, `maxPairingDepth=63`, `resolvePairedBrackets`, `locateBrackets`, `assignBracketType`.
- **Dependencies:** Operates on `isolatingRunSequence` from `core.go`; consumes precomputed `pairTypes`/`pairValues` from `bidi.go` preprocessing and class constants (`L`, `R`, `ON`, `EN`, `AN`, etc.).
- **Integration role:** Called during paragraph run phase between weak-type and neutral-type resolution; mutates run-sequence types so bracket pairs resolve consistently with embedding context.
- **Risks:** Requires caller-side bracket canonicalization correctness (explicitly delegated); depth cap clears opener state and returns, potentially degrading behavior on pathological nesting; linked-list matching and index remapping are subtle and easy to break if surrounding sequence logic changes.
- **Study notes:** Focus on N0 decision path: inside-content strong type -> preceding strong type fallback -> embedding direction fallback; verify NSM propagation behavior around opener/closer.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/bidi/core.go`
- **Purpose:** Core Unicode Bidirectional Algorithm engine (paragraph-level + line-level reordering), including isolates, explicit embeddings, weak/neutral/implicit resolution.
- **Important symbols/config:** `paragraph` state machine, `level` (`implicitLevel=-1`), `maxDepth=125`, `determineMatchingIsolates`, `determineExplicitEmbeddingLevels`, `determineIsolatingRunSequences`, `resolveWeakTypes`, `resolveNeutralTypes`, `resolveImplicitLevels`, `computeReordering`.
- **Dependencies:** Uses bracket resolver from `bracket.go`; consumes bidi classes/bracket arrays prepared upstream; validation helpers enforce type and linebreak invariants.
- **Integration role:** Algorithmic backbone behind `Paragraph.Order` and `Paragraph.Line`; transforms logical class stream into embedding levels and visual ordering runs.
- **Risks:** Many invariants rely on panic-style assertions (`log.Panic*`), so malformed/internally inconsistent state can hard-fail; correctness depends on strict preprocessing assumptions (single paragraph, matched array lengths, X9-removable handling); complexity makes regressions likely in edge-case scripts/isolates.
- **Study notes:** Read in algorithm order: `run()` steps 1–7, then X9 level assignment and line reordering (`L1/L2`); isolate matching and run-sequence construction are critical for understanding downstream behavior.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/bidi/prop.go`
- **Purpose:** Fast rune/string/byte lookup of bidi properties via generated trie tables, including bracket flags and control-class decoding.
- **Important symbols/config:** `Properties` (`entry`, `last`), `Class()`, `IsBracket()`, `IsOpeningBracket()`, `reverseBracket`, `Lookup`, `LookupString`, `LookupRune`, `controlByteToClass`.
- **Dependencies:** Relies on generated trie/index/value data (`tables15.0.0.go`) and Go `unicode/utf8`.
- **Integration role:** Front-door classification used by `bidi.go` preprocessing and reverse helpers; bridges raw UTF-8 input to bidi classes + bracket metadata.
- **Risks:** Functions assume non-empty input slices/strings (`s[0]` access); invalid UTF-8 handling intentionally differs from generic trie behavior (returns size 1 for ill-formed bytes), so callers must understand these semantics.
- **Study notes:** Compare `Lookup` vs generated trie lookup comments to understand why this file keeps a custom path (bidirule compatibility + performance).

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/bidi/tables15.0.0.go`
- **Purpose:** Generated Unicode 15.0.0 data tables and trie lookup code backing bidi property resolution.
- **Important symbols/config:** `UnicodeVersion = "15.0.0"`, build tag `//go:build !go1.27`, `xorMasks` (bracket mirroring), `bidiTrie` lookup methods, huge `bidiValues`/`bidiIndex` tables.
- **Dependencies:** Consumed by `prop.go` (`newBidiTrie`, lookup paths, bracket XOR masks).
- **Integration role:** Data layer that determines actual class/bracket outcomes for every rune; all higher-level bidi behavior depends on these tables.
- **Risks:** Generated artifact should not be hand-edited; version skew against newer Unicode data can produce classification differences; very large static table increases maintenance/readability burden.
- **Study notes:** Treat as generated source-of-truth data plus fast lookup machinery; if behavior seems wrong, check generator inputs/version before touching runtime logic.

