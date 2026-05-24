# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/unicode/bidi/tables15.0.0.go

Source group: `group-035068-80062fa0db8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/unicode/bidi/bidi.go`
- **Purpose:** Public-facing bidi API layer (`Paragraph`, `Ordering`, `Run`) on top of the core UAX#9 engine; prepares rune classes/bracket metadata and exposes paragraph/line run ordering helpers.
- **Important symbols/config:** `Direction` (`LeftToRight`, `RightToLeft`, `Mixed`, `Neutral`), `Option` and `DefaultDirection`, `Paragraph.prepareInput`, `Paragraph.Order`, `Paragraph.Line`, `AppendReverse`, `ReverseString`.
- **Dependencies:** `bytes` stdlib; internal package functions/types (`LookupRune`, `Class`, bracket types, `newParagraph`, `level`).
- **Integration role:** Entry point most callers use; converts raw text into bidi classes, calls core resolver, then provides run-level results to layout/line-breaking code.
- **Risks:** `RunAt` appears incorrect for byte positions (uses rune-slice lengths and does not break after match); `Ordering.Direction()` can panic on empty ordering (`o.directions[0]`); `Line(start,end)` has no explicit bounds checks; API marked “UNDER CONSTRUCTION”.
- **Study notes:** Track the lifecycle `SetBytes/SetString -> prepareInput -> Order -> Run/Line`; note bracket reversal behavior in `AppendReverse`/`ReverseString` for RTL display transforms.

### FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/unicode/bidi/bracket.go`
- **Purpose:** Implements UAX#9 bracket rules (BD14–BD16 and N0), ported from Unicode reference Java implementation.
- **Important symbols/config:** `bracketType` (`bpNone`, `bpOpen`, `bpClose`), `bracketPair`, `bracketPairer`, `maxPairingDepth = 63`, `resolvePairedBrackets`, `assignBracketType`.
- **Dependencies:** `container/list`, `sort`, `fmt`; internal classes/types (`Class`, `isolatingRunSequence`, initial bidi types).
- **Integration role:** Called during core paragraph processing after weak-type resolution and before neutral resolution; mutates run-sequence types for bracket pairs.
- **Risks:** Canonical bracket normalization is required from caller (not enforced here); depth overflow clears openers and exits pairing early; repeated `sort.Sort` inside scan can be non-trivial on bracket-heavy input.
- **Study notes:** Understand N0 decision path: classify inside pair -> maybe inspect preceding strong type -> assign both brackets (and adjacent NSM) to resolved direction.

### FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/unicode/bidi/core.go`
- **Purpose:** Core Unicode Bidirectional Algorithm engine (paragraph-level and line-level phases), including isolates, explicit embeddings, weak/neutral/implicit resolution, and visual reordering.
- **Important symbols/config:** `paragraph` state, `level` (`implicitLevel = -1`), `newParagraph`, `run`, `determineExplicitEmbeddingLevels`, `isolatingRunSequence`, `computeReordering`, `maxDepth = 125`, validation helpers.
- **Dependencies:** `fmt`, `log`; internal bracket resolver (`resolvePairedBrackets`) and bidi class constants.
- **Integration role:** Computational backbone used by API wrapper in `bidi.go`; produces resolved levels/types that later become runs and visual order.
- **Risks:** Multiple `log.Panic` assertion paths (`assertOnly`, isolate bounds check) can hard-fail process on invariant violations; `validateLineBreaks` return value is ignored in `getLevels/getReordering`; assumes single-paragraph input with `B` only at end.
- **Study notes:** Follow UAX#9 phase order implemented in `run()`; isolate matching arrays (`matchingPDI`, `matchingIsolateInitiator`) are central for FSI/LRI/RLI handling.

### FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/unicode/bidi/prop.go`
- **Purpose:** Rune-to-bidi-property lookup layer, including class extraction and bracket metadata operations.
- **Important symbols/config:** `Properties{entry,last}`, `Class()`, `IsBracket()`, `IsOpeningBracket()`, `reverseBracket`, `Lookup`, `LookupRune`, `LookupString`, `controlByteToClass`.
- **Dependencies:** `unicode/utf8`; generated trie/data (`newBidiTrie`, `bidiValues`, `bidiIndex`, `xorMasks`).
- **Integration role:** Property decoder used by input preprocessing and bracket reversal logic; foundational for all higher-level bidi steps.
- **Risks:** `Lookup`/`LookupString` dereference `s[0]` without internal empty-check (caller must pass non-empty slice/string); invalid UTF-8 semantics intentionally return size `1` for compatibility behavior.
- **Study notes:** `entry` low nibble stores class code; high bits encode bracket/opening/xor-mask metadata; control-class remapping depends on `last` byte.

### FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/unicode/bidi/tables15.0.0.go`
- **Purpose:** Generated Unicode 15.0.0 data tables and trie methods backing bidi property lookup.
- **Important symbols/config:** `UnicodeVersion = "15.0.0"`, build tag `//go:build !go1.27`, `xorMasks`, `bidiTrie.lookup*`, `bidiValues` and `bidiIndex` compressed tables.
- **Dependencies:** None external; consumed by `prop.go`.
- **Integration role:** Static dataset + lookup mechanics for class/bracket metadata; determines correctness of all property resolution.
- **Risks:** Generated snapshot can become semantically stale as Unicode evolves; very large vendored table increases footprint and review noise; manual edits are unsafe (`DO NOT EDIT`).
- **Study notes:** Treat as generated artifact; when behavior seems wrong, verify generator inputs/version before hand-editing data.

