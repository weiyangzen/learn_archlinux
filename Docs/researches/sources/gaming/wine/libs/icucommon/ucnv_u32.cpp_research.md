# Research: sources/gaming/wine/libs/icucommon/ucnv_u32.cpp

Source group: `group-020073-e96e86e0a35b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icucommon/ucnv_u16.cpp`

- **Purpose**: Implements ICU UTF-16 converters for `UTF-16BE`, `UTF-16LE`, and BOM-sensitive `UTF-16` (plus Java-specific `version=1` and ICU `version=2` variants).
- **Important symbols/config**:
  - State flags: `UCNV_NEED_TO_WRITE_BOM`, `cnv->mode` (BOM-detection state machine `0..9`), `fromUnicodeStatus`, `toUnicodeStatus`, `toULength`, `fromUChar32`.
  - Core entry points: `_UTF16BE/LE(To|From)UnicodeWithOffsets`, `_UTF16ToUnicodeWithOffsets`, `_UTF16GetNextUChar`.
  - Static shared data objects: `_UTF16BEData`, `_UTF16LEData`, `_UTF16Data`, `_UTF16v2Data`.
- **Dependencies**: ICU converter framework (`ucnv_bld.h`, `ucnv_cnv.h`), Unicode macros (`U16_IS_*`, `U_IS_SURROGATE`), memory helper (`uprv_memcpy`).
- **Integration role**:
  - Registers converter impl/static metadata (`UConverterImpl`, `UConverterStaticData`).
  - Handles stream-safe incremental conversion with partial code units/surrogate pairs across buffers.
  - BOM auto-detection dispatches to BE/LE implementations and adjusts offsets when BOM bytes are consumed.
- **Risks / edge cases**:
  - Complex state transitions around BOM detection, reverse BOM handling, and Java `version=1` strictness.
  - Surrogate error behavior depends on flush/buffer boundaries; easy area for regressions.
  - Offset accounting is subtle (`offsetDelta` after BOM stripping, `-1` offsets for replayed partials).
- **Study notes**:
  - Compare behavior matrix for `UTF-16` vs `UTF-16,version=1` vs `UTF-16,version=2`.
  - Trace one incremental decode scenario with split surrogate and split BOM to verify persisted state use.

---

## `sources/gaming/wine/libs/icucommon/ucnv_u32.cpp`

- **Purpose**: Implements UTF-32 converters for `UTF-32BE`, `UTF-32LE`, and BOM-sensitive `UTF-32`.
- **Important symbols/config**:
  - Constants: `MAXIMUM_UTF`, surrogate math constants, `UCNV_NEED_TO_WRITE_BOM`.
  - Core routines: `T_UConverter_toUnicode_UTF32_(BE|LE)`, `..._OFFSET_LOGIC`, `..._fromUnicode...`, `..._getNextUChar...`, `_UTF32ToUnicodeWithOffsets`.
  - BOM detection state machine in `_UTF32ToUnicodeWithOffsets` with states `0..9`.
- **Dependencies**: ICU UTF/UTF-16 macros, `ucnv_*` framework utilities, `uprv_memcpy`.
- **Integration role**:
  - Provides endian-specific conversion plus a wrapper that auto-selects endian from BOM.
  - Uses converter state (`toUnicodeStatus`, `toULength`, `mode`) to continue partial 4-byte code points across buffers.
  - Emits BOM on from-Unicode when required (`fromUnicodeStatus`).
- **Risks / edge cases**:
  - Replay logic for bytes split across buffers during BOM detection is non-trivial.
  - Rejects surrogate code points in UTF-32 input; malformed inputs must preserve precise `toUBytes/toULength`.
  - Offset tracking increments by consumed byte counts; easy to desync if modified.
- **Study notes**:
  - Validate flush-time behavior for states `1..7` (incomplete BOM candidates).
  - Compare BE/LE offset logic symmetry and ensure equivalent error semantics.

---

## `sources/gaming/wine/libs/icucommon/ucnv_u7.cpp`

- **Purpose**: Implements RFC 2152 UTF-7 and IMAP modified UTF-7 (`IMAP-mailbox-name`) converters.
- **Important symbols/config**:
  - Character-class macros (`inSetD`, `inSetO`, legality checks), base64 maps (`toBase64`, `fromBase64`).
  - State packing in `toUnicodeStatus/fromUnicodeStatus`:
    - direct/unicode mode bit, base64 counter, carry bits, plus UTF-7 `version` nibble for set O policy.
  - Core routines: `_UTF7(To|From)UnicodeWithOffsets`, `_IMAP(To|From)UnicodeWithOffsets`, `_UTF7Open/_UTF7Reset`.
- **Dependencies**: ICU converter framework, assertions, memory helpers.
- **Integration role**:
  - Stateful streaming encoder/decoder with mode switches (`+...-` for UTF-7, `&...-` for IMAP).
  - Enforces different direct-encoding rules: UTF-7 optional set O behavior vs IMAP “printable ASCII direct except `&`”.
- **Risks / edge cases**:
  - Many illegal/truncated conditions: incomplete base64 sextets, illegal direct chars, non-minimal padding (IMAP).
  - Offset mapping in Unicode-mode is delicate because one UTF-16 unit can span overlapping base64 bytes.
  - Security-sensitive parsing surface due to legacy/deprecated encoding complexity.
- **Study notes**:
  - Build test vectors for `+-`, `&-`, illegal termination, and flush at Unicode-mode boundaries.
  - Verify round-trip differences between UTF-7 default and `version=1` restricted set O.

---

## `sources/gaming/wine/libs/icucommon/ucnv_u8.cpp`

- **Purpose**: Implements UTF-8 conversion, CESU-8 compatibility paths, and UTF-8→UTF-8 validate/copy fast path.
- **Important symbols/config**:
  - `offsetsFromUTF8` decode correction table.
  - CESU-8 branch via `hasCESU8Data(cnv)` (shared routines, different supplementary handling).
  - Key routines: `ucnv_toUnicode_UTF8`, `ucnv_fromUnicode_UTF8`, offset variants, `ucnv_getNextUChar_UTF8`, `ucnv_UTF8FromUTF8`.
  - Shared data definitions for `_UTF8Data` and `_CESU8Data`.
- **Dependencies**: ICU UTF-8/UTF-16 helper macros, `icu::UTF8::isValidTrail`, converter framework.
- **Integration role**:
  - Main Unicode conversion path likely used pervasively.
  - Maintains streaming state across partial multibyte sequences (`toULength`, `mode`, `toUnicodeStatus`, `fromUChar32`).
  - Specialized UTF-8-from-UTF-8 path avoids pivoting for validation/copy efficiency.
- **Risks / edge cases**:
  - CESU-8 vs UTF-8 surrogate policy divergence can introduce subtle behavior differences.
  - Error reporting depends on preserving exact consumed prefix in `toUBytes`; regressions can break callbacks.
  - Overflow handling uses error buffers for both byte and UChar spill; must remain symmetric.
- **Study notes**:
  - Test malformed sequences (overlong, invalid trails, truncated 2/3/4-byte forms) against expected ICU errors.
  - Confirm CESU-8 accepts encoded surrogate code units while UTF-8 rejects unpaired surrogates in decode logic.

---

## `sources/gaming/wine/libs/icucommon/ucnvbocu.cpp`

- **Purpose**: Implements BOCU-1 (Binary Ordered Compression for Unicode), preserving sort order while compressing script-local runs.
- **Important symbols/config**:
  - Extensive BOCU-1 constants/macros for diff ranges, lead/trail mapping, reset behavior.
  - Core algorithms: `packDiff`, `decodeBocu1LeadByte`, `decodeBocu1TrailByte`, `bocu1Prev/BOCU1_PREV`.
  - Converter state usage:
    - `fromUnicodeStatus`/`toUnicodeStatus` as previous-code-point anchor.
    - `mode` packs partial decode `(diff<<2)|count`, `toUBytes` stores partial bytes.
- **Dependencies**: ICU converter framework, UTF-16 macros, callback headers.
- **Integration role**:
  - Provides both offset and non-offset versions for to/from Unicode paths.
  - Uses ASCII/C0 direct encoding and differential coding otherwise; resets state on controls and explicit reset byte.
- **Risks / edge cases**:
  - Arithmetic-heavy signed division/modulo paths (`NEGDIVMOD`) are fragile.
  - Decoder must reject illegal trail/control combinations precisely; bad handling can desync state badly.
  - Manual duplicated functions (with/without offsets) increase maintenance drift risk.
- **Study notes**:
  - Focus on state evolution around `prev` for script transitions (ASCII/Hiragana/CJK/Hangul).
  - Differential range boundary tests (`REACH_*`) are critical for regression coverage.

---

## `sources/gaming/wine/libs/icucommon/ucnvdisp.cpp`

- **Purpose**: Implements `ucnv_getDisplayName()` to fetch localized converter names from ICU resources with fallback to internal name.
- **Important symbols/config**:
  - API: `ucnv_getDisplayName(const UConverter*, const char* locale, UChar* out, int32_t cap, UErrorCode*)`.
  - Uses converter key `cnv->sharedData->staticData->name` for resource lookup.
- **Dependencies**: ICU resource bundles (`ures_*`), Unicode string helpers (`u_memcpy`, `u_charsToUChars`, `u_terminateUChars`), internal utility headers.
- **Integration role**:
  - UI/diagnostic-facing metadata path; not core byte conversion.
  - Resource lookup first, then deterministic ASCII-name fallback.
- **Risks / edge cases**:
  - Handles argument validation and capacity semantics; caller misuse can still surface via error codes.
  - Resource absence relies on fallback path; localization completeness depends on bundle content.
- **Study notes**:
  - Verify length/termination behavior for zero-capacity and exact-fit buffers.
  - Confirm locale fallback behavior through `ures_open` chain.

---

## `sources/gaming/wine/libs/icucommon/ucnvhz.cpp`

- **Purpose**: Implements HZ encoding (`RFC 1842`) via stateful ASCII/GB mode switching, using GBK sub-converter internals.
- **Important symbols/config**:
  - Escape constants/sequences: `~{` (DBCS in), `~}` (ASCII out), `~~` literal tilde, `~\n` continuation.
  - Per-converter extra state struct `UConverterDataHZ` (`gbConverter`, mode flags, segment emptiness tracking).
  - Core hooks: `_HZOpen/_HZClose/_HZReset`, `UConverter_toUnicode_HZ_OFFSETS_LOGIC`, `UConverter_fromUnicode_HZ_OFFSETS_LOGIC`, `_HZ_WriteSub`, `_HZ_SafeClone`, `_HZ_GetUnicodeSet`.
- **Dependencies**:
  - Runtime-created sub-converter `"GBK"` and MBCS helpers (`ucnv_MBCSSimpleGetNextUChar`, `ucnv_MBCSFromUChar32`, filtered Unicode set APIs).
  - ICU callback/write helpers.
- **Integration role**:
  - Wraps GBK mapping inside HZ escape protocol and stream states.
  - Supports cloning with deep-copy of subordinate GB converter.
  - Provides custom substitution behavior to emit `~}` when needed before subchar.
- **Risks / edge cases**:
  - Stateful escape parsing has many irregular/illegal branches; `isEmptySegment` logic is subtle.
  - Uses GBK backend while enforcing HZ byte-range constraints; mapping mismatches can cause unexpected invalids.
  - Error byte-sequence reporting/backtracking behavior is intricate (notably after `~` and DBCS lead/trail checks).
- **Study notes**:
  - Trace transitions for edge sequences: `~{~}`, `~~`, `~\n`, empty escaped segments, and invalid DBCS pair handling.
  - Confirm safe-clone correctness because HZ relies on heap `extraInfo` + nested converter ownership.

