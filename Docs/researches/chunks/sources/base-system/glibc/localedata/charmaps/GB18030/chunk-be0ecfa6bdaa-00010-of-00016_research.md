### CHUNK `chunk-be0ecfa6bdaa-00010-of-00016` (`sources/base-system/glibc/localedata/charmaps/GB18030`)

- **Purpose**
  - This chunk is a raw charmap segment mapping Unicode code points (`<U....>`) to GB18030 byte sequences (`/x..`).
  - It mainly covers late Hangul blocks and then a very large Private Use Area (PUA) mapping region.

- **Important symbols/configuration in this chunk**
  - Standard charmap entries like: `<UD495> /x83/x35/xee/x34 HANGUL SYLLABLE ...`
  - Explicit `<UNASSIGNED>` markers in parts of the `U+D7A4..U+D7FF` neighborhood.
  - Massive `<Private Use>` mappings beginning at `UE000` and continuing through `UF3..` in this excerpt.
  - Both 4-byte and 2-byte-style mappings appear (for example `0x83 0x.. 0x.. 0x..` and `0xAA 0xA1` patterns).

- **Dependencies**
  - Depends on glibc charmap parser expectations (syntax/order/uniqueness).
  - Depends on Unicode code point identity and GB18030 encoding-space rules.
  - Used by locale/iconv build/runtime paths that consume the GB18030 charmap definition.

- **Integration role**
  - Provides conversion table data for GB18030 handling in glibc localedata.
  - Preserves compatibility coverage for Hangul syllables/jamo extensions and vendor/private-use byte space mappings.
  - Helps ensure round-trip behavior for known mapped points, including non-standard private mappings.

- **Risks**
  - High risk of subtle regression if any byte sequence is duplicated, reordered incorrectly, or remapped.
  - PUA mappings are interoperability-sensitive: behavior can diverge across systems/vendors.
  - `<UNASSIGNED>` slots are intentional; accidental assignment could break standards conformance.
  - Chunk is partial (starts/ends mid-stream), so local edits without full-file validation are unsafe.

- **Study notes**
  - Strong sequential patterning: many 4-byte runs increment the last byte `0x30..0x39` then carry into the previous byte.
  - Transition is visible from named Hangul syllables/jamo to large anonymous `<Private Use>` bulk ranges.
  - This region is data-heavy, not logic-heavy; correctness depends on table integrity and exact byte/codepoint pairing.
