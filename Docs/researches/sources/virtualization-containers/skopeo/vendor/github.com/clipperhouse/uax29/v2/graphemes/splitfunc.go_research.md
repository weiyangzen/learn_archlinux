# Research: sources/virtualization-containers/skopeo/vendor/github.com/clipperhouse/uax29/v2/graphemes/splitfunc.go

Source group: `group-037246-b6b69ce698f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/clipperhouse/uax29/v2/graphemes/README.md`
- **Purpose:** Documents a Go grapheme-cluster segmenter implementing UAX #29 (Unicode 17), including string/bytes/reader APIs and ANSI-sequence handling.
- **Important symbols/configuration:** `FromString`, `FromBytes`, `FromReader`; iterator `Next()/Value()`; scanner `Scan()/Text()/Err()`; toggles `AnsiEscapeSequences` and `AnsiEscapeSequences8Bit`.
- **Dependencies:** Go stdlib (`bufio.Scanner`, `io.Reader`, `unicode/utf8` checks recommended); Unicode conformance test suite references.
- **Integration role:** Consumer-facing contract for this vendored library; defines expected behavior and caveats for callers in the larger repo.
- **Risks:** Invalid UTF-8 is explicitly “garbage-in, garbage-out”; enabling 8-bit ANSI parsing means accepting non-UTF-8 bytes; misuse could cause display/tokenization mismatches.
- **Study notes:** Treat README as behavioral spec: especially ANSI termination semantics and EOF/error behavior of `FromReader`.

## `sources/virtualization-containers/skopeo/vendor/github.com/clipperhouse/uax29/v2/graphemes/ansi.go`
- **Purpose:** Parses 7-bit ESC-based ECMA-48 control sequences at buffer start and returns byte length to treat them as single grapheme units.
- **Important symbols/configuration:** `ansiEscapeLength`, `csiBodyLength`, `oscLength`, `stSequenceLength`; constants `esc`, `bel`, `can`, `sub`; supports CSI/OSC/DCS/SOS/PM/APC and two-byte forms.
- **Dependencies:** Internal constants from package; generic over `string`/`[]byte`; no external libs.
- **Integration role:** Used by iterator fast path when `AnsiEscapeSequences=true`; bypasses normal grapheme rules for control sequences.
- **Risks:** Unterminated OSC/ST returns “no sequence” (0), so caller falls back to regular parsing; malformed-but-prefix-like data can change token boundaries depending on termination.
- **Study notes:** `oscLength`/`stSequenceLength` treat `CAN`/`SUB` as cancellation and do not include them in sequence length.

## `sources/virtualization-containers/skopeo/vendor/github.com/clipperhouse/uax29/v2/graphemes/ansi8.go`
- **Purpose:** Parses 8-bit C1 control-sequence forms and standalone C1 controls.
- **Important symbols/configuration:** `ansiEscapeLength8Bit`, `oscLengthC1`, `stSequenceLengthC1`; key bytes: CSI `0x9B`, OSC `0x9D`, ST `0x9C`, DCS/SOS/PM/APC `0x90/0x98/0x9E/0x9F`.
- **Dependencies:** Reuses shared CSI parser (`csiBodyLength`) and constants (`bel`, `can`, `sub`, `st`).
- **Integration role:** Activated only when iterator flag `AnsiEscapeSequences8Bit=true`; supports non-UTF-8 control-heavy streams.
- **Risks:** Accepts bytes invalid under UTF-8 by design; may conflict with systems expecting strict UTF-8 validation upstream.
- **Study notes:** C1 ST is the only ST terminator here; behavior differs intentionally from 7-bit ESC `\` path.

## `sources/virtualization-containers/skopeo/vendor/github.com/clipperhouse/uax29/v2/graphemes/iterator.go`
- **Purpose:** Core public iterator for grapheme traversal over `string` or `[]byte`.
- **Important symbols/configuration:** `FromString`, `FromBytes`, generic `Iterator[T]`; fields `pos/start`, `AnsiEscapeSequences`, `AnsiEscapeSequences8Bit`; methods `Next`, `Value`, `Start`, `End`, `Reset`, `SetText`, `First`.
- **Dependencies:** `unicode/utf8` for ASCII hot path; internal `splitFunc`, `ansiEscapeLength`, `ansiEscapeLength8Bit`.
- **Integration role:** Main runtime API for non-stream inputs; combines performance shortcuts with full UAX29 segmentation fallback.
- **Risks:** `Next()` panics on split-function contract violations (`err`, non-positive advance, or over-advance); upstream invalid data handling is permissive.
- **Study notes:** ASCII optimization skips full segmentation when adjacent bytes are ASCII and current byte is not CR.

## `sources/virtualization-containers/skopeo/vendor/github.com/clipperhouse/uax29/v2/graphemes/reader.go`
- **Purpose:** Streaming API wrapper around `bufio.Scanner` configured with grapheme split function.
- **Important symbols/configuration:** `Scanner` struct embedding `*bufio.Scanner`; `FromReader(r io.Reader)` sets `sc.Split(SplitFunc)`.
- **Dependencies:** Go `bufio`, `io`; package-level `SplitFunc`.
- **Integration role:** Enables grapheme tokenization on IO streams while preserving scanner ergonomics.
- **Risks:** Inherits `bufio.Scanner` token-size limits and scanner semantics; long grapheme-containing chunks may need scanner buffer tuning by caller.
- **Study notes:** Operationally different from iterator: scanner returns false on EOF/error and requires `Err()` check.

## `sources/virtualization-containers/skopeo/vendor/github.com/clipperhouse/uax29/v2/graphemes/splitfunc.go`
- **Purpose:** Implements Unicode grapheme boundary rules (GB1..GB13, including GB9c Indic conjunct handling).
- **Important symbols/configuration:** `SplitFunc`; generic `splitFunc[T]`; property helper `is`; `_Ignore = _Extend`; `incbState` (`incbNone`, `incbConsonant`, `incbLinker`); `regionalIndicatorCount`.
- **Dependencies:** Go `bufio`; internal `lookup` trie and property bit flags from `trie.go`.
- **Integration role:** Canonical segmentation engine used by both scanner and iterator fallback path.
- **Risks:** Correctness tightly coupled to property tables and rule ordering; subtle regressions possible around GB9c and RI pairing if state logic changes.
- **Study notes:** Handles partial UTF-8 at buffer boundaries via `w==0`/`atEOF` contract; returns `(0,nil,nil)` to request more bytes.

## `sources/virtualization-containers/skopeo/vendor/github.com/clipperhouse/uax29/v2/graphemes/trie.go`
- **Purpose:** Generated Unicode property trie (from Unicode 17 GraphemeBreakProperty data) and UTF-8 decoder/lookup for segmentation properties.
- **Important symbols/configuration:** `type property uint32`; flags like `_CR`, `_Control`, `_Extend`, `_ExtendedPictographic`, `_RegionalIndicator`, `_ZWJ`, `_InCB*`; `lookup`, `lookupValue`; large generated arrays `graphemesValues`, `graphemesIndex`.
- **Dependencies:** No external package dependencies; consumed by `splitfunc.go`.
- **Integration role:** Data backbone for fast per-rune property classification driving all grapheme boundary rules.
- **Risks:** Generated file size and complexity reduce maintainability; manual edits are unsafe; any Unicode-version mismatch with rule logic can break conformance.
- **Study notes:** `lookup` tolerates illegal UTF-8 by returning zero-property with small advances, which aligns with library’s non-strict invalid-input stance.

