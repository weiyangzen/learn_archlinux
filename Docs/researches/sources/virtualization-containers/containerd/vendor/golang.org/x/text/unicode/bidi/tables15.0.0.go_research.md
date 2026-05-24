# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/bidi/tables15.0.0.go

Source group: `group-029179-01e1392c4ce7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/bidi/bidi.go`
- **Purpose:** Public-facing bidi API layer (`Paragraph`, `Ordering`, `Run`) that preprocesses text into bidi classes/bracket metadata, invokes core UAX#9 processing, and exposes run order/direction helpers.
- **Important symbols/config:**
  - `Direction` enum: `LeftToRight`, `RightToLeft`, `Mixed`, `Neutral`.
  - `Option` + `DefaultDirection(d)` to force base paragraph direction when strong chars are absent.
  - `Paragraph.prepareInput()` builds `types`, `pairTypes`, `pairValues` via `LookupRune`, stops at paragraph separator `B`.
  - `Order()` and `Line(start,end)` call `newParagraph(...).getLevels(...)`, then `calculateOrdering`.
  - `AppendReverse` / `ReverseString` reverse text with bracket mirroring.
- **Dependencies:** `bytes`; internal `LookupRune` (prop/tables), `newParagraph` and `level` (core), bracket types (bracket.go).
- **Integration role:** Entry point used by callers; wraps lower-level core algorithm and property tables into simpler text/run APIs.
- **Risks/quirks:**
  - `Ordering.Direction()` returns first run direction, so “mixed paragraph” semantics are potentially lossy.
  - `RunAt(pos)` does not break after first hit; can drift to later runs.
  - `Order()` applies `opts` onto persistent `p.options` without clear reset between calls.
  - `Line(start,end)` has no explicit bounds checks.
- **Study notes:** Treat this file as orchestration/API glue; correctness-critical rule logic is mostly in `core.go` + `bracket.go`.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/bidi/bracket.go`
- **Purpose:** Implements UAX#9 paired-bracket handling (BD14–BD16, N0), ported from Unicode reference Java.
- **Important symbols/config:**
  - `bracketType` (`bpNone`, `bpOpen`, `bpClose`), `bracketPair`.
  - `resolvePairedBrackets(seq)` creates `bracketPairer`, sets embedding dir, runs locate+resolve.
  - `locateBrackets()` finds legal opener/closer pairs in isolating run sequence.
  - `assignBracketType()` applies N0 cases (content strong type, preceding strong type fallback).
  - `maxPairingDepth = 63`.
- **Dependencies:** `container/list`, `sort`, `fmt`; bidi classes/constants and `isolatingRunSequence` from core.
- **Integration role:** Called between weak-type and neutral-type resolution in core pipeline; mutates sequence types so both brackets resolve consistently.
- **Risks/quirks:**
  - Requires caller-side bracket canonicalization; wrong normalization means wrong pairing.
  - On depth overflow, pairing is abandoned for sequence (`openers.Init(); return`).
  - `sort.Sort` after each close can add overhead for bracket-heavy text.
- **Study notes:** Best read alongside UAX#9 N0 text; code comments map rule clauses well.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/bidi/core.go`
- **Purpose:** Main Unicode Bidirectional Algorithm engine (paragraph-level and line-level reordering) following reference implementation structure.
- **Important symbols/config:**
  - `level` (`int8`) with `implicitLevel = -1`.
  - `paragraph` state: initial/result types+levels, bracket metadata, isolate matching tables.
  - `newParagraph(...)` validates inputs then runs full pipeline.
  - Pipeline: isolate matching → paragraph level (P2/P3) → explicit embeddings (X1–X8) → per-isolating-run sequence W1–W7 + N0 + N1/N2 + I1/I2 → restore X9-removed chars.
  - Output helpers: `getLevels` (L1), `getReordering` / `computeReordering` (L2).
- **Dependencies:** `fmt`, `log`; `resolvePairedBrackets` from bracket.go.
- **Integration role:** Algorithmic core used by `bidi.go` (`Order`, `Line`) to derive visual runs.
- **Risks/quirks:**
  - Several internal invariant failures use `log.Panic*`, so bad states crash hard.
  - `validateLineBreaks(...)` is called but returned errors are ignored in `getLevels/getReordering`.
  - Some phases are O(n²) (e.g., isolate matching/backward scans) on large pathological inputs.
  - Designed for single paragraph assumptions (interior `B` restricted by validation).
- **Study notes:** This is the canonical behavior file; for debugging output differences, inspect sequence methods (`resolveWeakTypes`, `resolveNeutralTypes`, `resolveImplicitLevels`) first.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/bidi/prop.go`
- **Purpose:** Rune property lookup layer (bidi class + bracket metadata) over generated trie tables.
- **Important symbols/config:**
  - `Properties{entry,last}` packs class/control/bracket info.
  - `Class()` decodes low nibble; remaps `Control` via `controlByteToClass[last&0xF]`.
  - `IsBracket`, `IsOpeningBracket`, `reverseBracket`.
  - `LookupRune`, `Lookup([]byte)`, `LookupString(string)` implement custom UTF-8 decode paths.
- **Dependencies:** `unicode/utf8`; generated globals (`trie`, `bidiValues`, `bidiIndex`, `xorMasks`) from tables file.
- **Integration role:** Feeding classification/bracket signals into preprocessing and reversal helpers in `bidi.go`; foundation for all later bidi logic.
- **Risks/quirks:**
  - `Lookup`/`LookupString` index `s[0]` and require non-empty input.
  - Intentional invalid UTF-8 behavior (size=1) differs from some generic trie APIs; callers must know semantics.
  - Near-duplicate byte/string lookup logic increases maintenance surface.
- **Study notes:** Understand `entry` bit layout to reason about bracket mirroring and class decoding correctness.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/bidi/tables15.0.0.go`
- **Purpose:** Generated Unicode 15.0.0 data + trie decode functions for bidi properties.
- **Important symbols/config:**
  - `UnicodeVersion = "15.0.0"`.
  - `xorMasks` for bracket counterpart transformation.
  - `bidiTrie` lookup methods (`lookup`, `lookupUnsafe`, string variants, `lookupValue`).
  - Large static tables: `bidiValues` and `bidiIndex`.
  - Build constraint `//go:build !go1.27`.
- **Dependencies:** Consumed by `prop.go`; no external runtime deps beyond package internals.
- **Integration role:** Data backbone for classification and bracket metadata used across all bidi processing.
- **Risks/quirks:**
  - Generated artifact: edits should happen in generators, not here.
  - Large static tables affect binary size/readability.
  - Version/build-tag split can produce behavior differences across toolchains if alternate table files exist.
- **Study notes:** For updates/regressions, trace generation path (`go generate` hints in `bidi.go`) rather than auditing table literals manually.

