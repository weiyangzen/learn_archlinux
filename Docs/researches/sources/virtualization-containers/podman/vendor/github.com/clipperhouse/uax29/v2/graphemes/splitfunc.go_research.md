# Research: sources/virtualization-containers/podman/vendor/github.com/clipperhouse/uax29/v2/graphemes/splitfunc.go

Source group: `group-035133-a28c81a33dcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/clipperhouse/uax29/v2/graphemes/README.md`
- **Purpose:** Usage and behavior guide for the vendored `graphemes` package implementing UAX #29 grapheme boundaries (Unicode 17).
- **Important symbols/configuration:** `FromString`, `FromBytes`, `FromReader`; iterator/scanner methods (`Next`, `Value`, `Scan`, `Text`, `Err`); opt-ins `AnsiEscapeSequences` and `AnsiEscapeSequences8Bit`.
- **Dependencies:** Documents reliance on UAX #29 spec, Unicode conformance tests, Go stdlib (`bufio.Scanner`, `utf8.Valid` recommendation).
- **Integration role:** Defines expected API/contract for downstream callers in Podman’s vendored tree (cluster iteration, streaming split behavior).
- **Risks:** Invalid UTF-8 is explicitly “undefined behavior”; ANSI parsing is opt-in and 8-bit mode intentionally handles non-UTF-8 bytes.
- **Study notes:** README claims strong perf and conformance; treat as behavior reference when interpreting tokenizer edge cases.

## `sources/virtualization-containers/podman/vendor/github.com/clipperhouse/uax29/v2/graphemes/ansi.go`
- **Purpose:** Detect and size 7-bit ECMA-48 escape/control sequences so they can be treated as one grapheme token when enabled.
- **Important symbols/configuration:** `ansiEscapeLength`, `csiBodyLength`, `oscLength`, `stSequenceLength`; recognizes CSI/OSC/DCS/SOS/PM/APC, two-byte Fe/Fs/Fp/nF forms.
- **Dependencies:** Uses package constants (`esc`, `bel`, `can`, `sub`) and generic `T ~string|~[]byte`.
- **Integration role:** Called from iterator fast-path before UAX rule splitting.
- **Risks:** Unterminated OSC/ST sequences return “not recognized” (length 0 at caller), so bytes fall back to normal segmentation; strict byte-class validation may reject malformed-but-common terminal output variants.
- **Study notes:** Cancellation bytes `CAN`/`SUB` terminate control strings without being counted into sequence length.

## `sources/virtualization-containers/podman/vendor/github.com/clipperhouse/uax29/v2/graphemes/ansi8.go`
- **Purpose:** 8-bit C1 counterpart of ANSI parsing (non-UTF-8 control bytes).
- **Important symbols/configuration:** `ansiEscapeLength8Bit`, `oscLengthC1`, `stSequenceLengthC1`; handles C1 CSI/OSC/DCS/SOS/PM/APC and standalone C1 controls.
- **Dependencies:** Same generic type pattern; uses constants `bel`, `st`, `can`, `sub`.
- **Integration role:** Optional pre-split tokenizer path when `AnsiEscapeSequences8Bit` is enabled.
- **Risks:** Interprets bytes `0x80..0x9F` as controls; unsafe for pipelines expecting strict UTF-8 semantics.
- **Study notes:** C1 ST (`0x9C`) is the explicit terminator for C1 control strings.

## `sources/virtualization-containers/podman/vendor/github.com/clipperhouse/uax29/v2/graphemes/iterator.go`
- **Purpose:** Primary iterator API for grapheme traversal over `string`/`[]byte`.
- **Important symbols/configuration:** `Iterator[T]` fields (`split`, `data`, `pos`, `start`, ANSI flags); constructors `FromString`/`FromBytes`; methods `Next`, `Value`, `Start`, `End`, `Reset`, `SetText`, `First`.
- **Dependencies:** `unicode/utf8` for ASCII hot path; package split function and ANSI parsers.
- **Integration role:** High-level entry point most callers use; orchestrates ANSI grouping + fast ASCII + full UAX splitting.
- **Risks:** `Next` panics on split errors/invalid advances (assumes internal invariants); behavior with invalid UTF-8 depends on lower-level split/lookup handling.
- **Study notes:** ASCII optimization intentionally bypasses full rule engine for common single-byte runs (except CR handling).

## `sources/virtualization-containers/podman/vendor/github.com/clipperhouse/uax29/v2/graphemes/reader.go`
- **Purpose:** Reader-based API wrapper around `bufio.Scanner` using grapheme split function.
- **Important symbols/configuration:** `Scanner` embeds `*bufio.Scanner`; `FromReader` sets `sc.Split(SplitFunc)`.
- **Dependencies:** Go stdlib `bufio`, `io`; package-level `SplitFunc`.
- **Integration role:** Streaming/IO use case (files, pipes, network) complementing in-memory iterator APIs.
- **Risks:** Inherits `bufio.Scanner` token size limits unless caller adjusts buffer; long grapheme-like sequences in streams can hit scanner limits.
- **Study notes:** Error handling must follow scanner pattern (`Scan()` loop + `Err()` check).

## `sources/virtualization-containers/podman/vendor/github.com/clipperhouse/uax29/v2/graphemes/splitfunc.go`
- **Purpose:** Core UAX #29 grapheme boundary engine used by both iterator and scanner APIs.
- **Important symbols/configuration:** `property.is`, `_Ignore`, `incbState` (GB9c Indic conjunct tracking), `SplitFunc`, generic `splitFunc[T]`.
- **Dependencies:** `bufio` for exported `SplitFunc` type; `lookup` from generated trie; Unicode GB rules GB1..GB13 logic encoded directly.
- **Integration role:** Canonical segmentation logic for all non-ANSI, non-fast-path parsing.
- **Risks:** Stateful rule logic is subtle (especially GB9c/GB11/GB12-13); regressions likely if reordered; partial UTF-8 at chunk boundaries depends on correct `atEOF` handling.
- **Study notes:** Tracks `lastExIgnore`/`lastLastExIgnore` for GB11 and `regionalIndicatorCount` for flag pairing; falls back safely by advancing raw bytes on undecodable tails at EOF.

## `sources/virtualization-containers/podman/vendor/github.com/clipperhouse/uax29/v2/graphemes/trie.go`
- **Purpose:** Generated Unicode property lookup tables and UTF-8 trie traversal backing grapheme rule evaluation.
- **Important symbols/configuration:** `type property uint32`; bit flags (`_CR`, `_Control`, `_Extend`, `_ExtendedPictographic`, `_InCB*`, Hangul classes, `_ZWJ`, etc.); `lookup`, `lookupValue`; large `graphemesValues`/`graphemesIndex` tables.
- **Dependencies:** No external deps; generated from Unicode 17 `GraphemeBreakProperty.txt` (per header).
- **Integration role:** Low-level hot-path classifier invoked for each rune during segmentation.
- **Risks:** Generated artifact is large and fragile for manual edits; invalid UTF-8 starters/continuations produce neutral property with partial-width advance, so callers get progress but potentially degraded segmentation.
- **Study notes:** Treat as generated source-of-truth data; review generator/version bumps rather than hand-maintaining table contents.

