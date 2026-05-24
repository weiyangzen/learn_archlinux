# Research: sources/virtualization-containers/buildah/vendor/github.com/clipperhouse/uax29/v2/graphemes/splitfunc.go

Source group: `group-027630-3b642901a559`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/github.com/clipperhouse/uax29/v2/graphemes/README.md`
- **Purpose:** User-facing overview of the `graphemes` package: Unicode 17 grapheme-cluster segmentation per UAX #29, plus optional ANSI escape handling.
- **Important symbols/config:** `FromString`, `FromBytes`, `FromReader`; iterator `Next()`/`Value()`; scanner `Scan()`/`Text()`/`Err()`; toggles `AnsiEscapeSequences` and `AnsiEscapeSequences8Bit`.
- **Dependencies:** UAX #29, Unicode conformance tests, ECMA-48 control-sequence model, Go stdlib (`bufio.Scanner`, `unicode/utf8` guidance).
- **Integration role:** Serves as contract for how callers should tokenize display characters, and clarifies that ANSI grouping is opt-in behavior layered over grapheme rules.
- **Risks:** Invalid UTF-8 is explicitly “undefined behavior”; users must pre-validate input if correctness matters. 8-bit C1 handling intentionally accepts non-UTF-8 bytes.
- **Study notes:** Benchmarks emphasize zero allocations and ASCII/mixed-text speed; docs imply this package is optimized for terminal/text UI workloads.

## `sources/virtualization-containers/buildah/vendor/github.com/clipperhouse/uax29/v2/graphemes/ansi.go`
- **Purpose:** Parse **7-bit ESC-based** ANSI/ECMA-48 sequences at buffer start and return consumed byte length.
- **Important symbols/config:** `ansiEscapeLength`, `csiBodyLength`, `oscLength`, `stSequenceLength`; constants referenced: `esc`, `bel`, `can`, `sub`.
- **Dependencies:** Internal constants from `iterator.go`; ECMA-48 syntax (CSI, OSC, DCS/SOS/PM/APC, Fe/Fs/Fp/nF forms).
- **Integration role:** Called from iterator fast path when `AnsiEscapeSequences` is enabled; converts control sequences into one grapheme-like token.
- **Risks:** Unterminated OSC/ST strings return 0 (not recognized), so partial streams may split differently until more bytes arrive. Strict byte-class checks may reject malformed but commonly tolerated terminal variants.
- **Study notes:** Cancellation via `CAN`/`SUB` intentionally excludes canceller byte from sequence length, matching comments.

## `sources/virtualization-containers/buildah/vendor/github.com/clipperhouse/uax29/v2/graphemes/ansi8.go`
- **Purpose:** Parse **8-bit C1** ANSI control sequences and controls at buffer start.
- **Important symbols/config:** `ansiEscapeLength8Bit`, `oscLengthC1`, `stSequenceLengthC1`; C1 initiators (`0x9B`, `0x9D`, `0x90/0x98/0x9E/0x9F`) and `st=0x9C`.
- **Dependencies:** Shared constants (`bel`, `can`, `sub`, `st`) and `csiBodyLength` from `ansi.go`.
- **Integration role:** Optional iterator path under `AnsiEscapeSequences8Bit`; lets terminal byte streams with non-UTF-8 C1 bytes be treated atomically.
- **Risks:** Enables interpretation of bytes invalid in UTF-8; can conflict with systems assuming strict UTF-8. Unterminated control strings are ignored (length 0).
- **Study notes:** Any unrecognized C1 in `0x80..0x9F` is treated as standalone 1-byte control token.

## `sources/virtualization-containers/buildah/vendor/github.com/clipperhouse/uax29/v2/graphemes/iterator.go`
- **Purpose:** Generic grapheme iterator for `string` and `[]byte`, with ASCII and ANSI-aware fast paths.
- **Important symbols/config:** `Iterator[T]`, `FromString`, `FromBytes`, `Next`, `Value`, `Start`, `End`, `Reset`, `SetText`, `First`; toggles `AnsiEscapeSequences`, `AnsiEscapeSequences8Bit`.
- **Dependencies:** `unicode/utf8` (`RuneSelf`), internal `splitFunc`, ANSI parsers (`ansiEscapeLength`, `ansiEscapeLength8Bit`).
- **Integration role:** Primary non-stream API; delegates complex segmentation to `splitFunc` while short-circuiting common ASCII and optional ANSI cases.
- **Risks:** `Next` panics if `splitFunc` errors or returns invalid advance; invalid UTF-8 behavior is not hardened for semantic correctness. `First()` copies iterator state (safe but subtle).
- **Study notes:** Carriage return (`CR`) is excluded from ASCII 1-byte shortcut to preserve GB3 (`CR × LF`) behavior.

## `sources/virtualization-containers/buildah/vendor/github.com/clipperhouse/uax29/v2/graphemes/reader.go`
- **Purpose:** Streaming API wrapper around `bufio.Scanner` configured for grapheme tokenization.
- **Important symbols/config:** `Scanner` struct embedding `*bufio.Scanner`; `FromReader(r io.Reader)` sets `sc.Split(SplitFunc)`.
- **Dependencies:** Go stdlib `bufio`, `io`; package-global `SplitFunc`.
- **Integration role:** Reader-oriented entry point for files/network streams where token-by-token scanning is needed.
- **Risks:** Inherits `bufio.Scanner` token-size limits unless caller reconfigures buffer; split behavior for partial UTF-8 depends on scanner chunking and `atEOF`.
- **Study notes:** Minimal adapter; behavior is mostly defined by `splitfunc.go` and scanner semantics.

## `sources/virtualization-containers/buildah/vendor/github.com/clipperhouse/uax29/v2/graphemes/splitfunc.go`
- **Purpose:** Core implementation of Unicode grapheme boundary rules (UAX #29) as a `bufio.SplitFunc`.
- **Important symbols/config:** `SplitFunc`, generic `splitFunc[T]`, property helper `is`, `incbState` (`incbNone/incbConsonant/incbLinker`) for GB9c, `_Ignore = _Extend`.
- **Dependencies:** `lookup` from trie, rule-property bitmasks from generated tables, `bufio`.
- **Integration role:** Central segmentation engine used by both iterator fallback path and reader scanner path.
- **Risks:** Logic-heavy state machine; regressions likely around GB9c, GB11, and regional-indicator pairing (GB12/13). Invalid UTF-8 may pass through with fallback behavior rather than strict errors.
- **Study notes:** Implementation explicitly tracks “last excluding ignored categories” and “last last excluding ignored” to implement ZWJ/emoji chaining without extra lookbacks; includes atEOF-aware partial-rune handling.

## `sources/virtualization-containers/buildah/vendor/github.com/clipperhouse/uax29/v2/graphemes/trie.go`
- **Purpose:** Generated Unicode property lookup tables and UTF-8 trie traversal used by grapheme segmentation.
- **Important symbols/config:** `type property uint32`; bit flags (`_CR`, `_Control`, `_Extend`, `_ExtendedPictographic`, `_InCB*`, Hangul classes, `_RegionalIndicator`, `_ZWJ`, etc.); `lookup`, `lookupValue`; huge `graphemesValues` + `graphemesIndex`.
- **Dependencies:** Generated from Unicode 17 `GraphemeBreakProperty.txt`; consumed by `splitfunc.go`.
- **Integration role:** Performance-critical data layer translating input bytes/runes to grapheme break properties with minimal branching/allocations.
- **Risks:** Auto-generated bulk data is hard to review manually; any generator/version mismatch can silently alter segmentation semantics. Invalid UTF-8 starter/continuation handling returns partial widths that higher layers must interpret correctly.
- **Study notes:** File comments include memory footprint/checksum, useful for integrity checks during regeneration; this file should be treated as generated artifact, not hand-edited.

