# Research: sources/base-system/glibc/localedata/charmaps/GBK

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/localedata/charmaps/GBK`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/GBK/chunk-fd1df0de86c4-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/GBK/chunk-fd1df0de86c4-00002-of-00003_research.md` |
| 3 | 524288-700650 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/GBK/chunk-fd1df0de86c4-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fd1df0de86c4-00001-of-00003`

## `sources/base-system/glibc/localedata/charmaps/GBK` (chunk 1/3, bytes 0-262144)

**Purpose**
- Defines the GBK character map used by glibc locale tooling: mapping Unicode code points (`<U....>`) to GBK byte sequences (`/xHH` or `/xHH/xHH`).
- Establishes GBK as a mixed-width encoding (`<mb_cur_min> 1`, `<mb_cur_max> 2`).

**Important symbols/configuration**
- Header directives:
  - `<code_set_name> GBK`
  - `<mb_cur_max> 2`, `<mb_cur_min> 1`
  - `<comment_char> %`, `<escape_char> /`
- Alias/context comments indicate CP936/MS936/Windows-936 compatibility intent.
- Notable explicit compatibility note: `<U20AC> /x80` marked as Microsoft-added (not GBK 1.0 core).
- `CHARMAP` section format is consistent: Unicode scalar -> encoded bytes -> human-readable name/CJK marker.

**What this chunk contains**
- Full ASCII/control area mappings (`U+0000..U+007F`), plus Euro at `0x80`.
- Large double-byte CJK mapping ranges beginning at lead byte `0x81...`.
- Non-CJK symbol blocks in GBK extension space, including:
  - Fullwidth forms (`U+FFxx`)
  - Punctuation/math operators/arrows/box drawing
  - Hiragana/Katakana
  - Greek/Cyrillic
  - Bopomofo
  - Vertical presentation forms/small forms
- Beginning of GB2312-style Chinese character area (`0xB0A1...`) with mapped Han characters.
- Chunk ends mid-entry (`/xb0/x...`), so this is an incomplete structural view.

**Dependencies and integration role**
- Consumed by glibc `localedef`/localedata build flow when compiling locale definitions that reference GBK charmap.
- Depends on consistent Unicode code point notation and strict charmap syntax so locale compilation/parsing succeeds.
- Works as a core data source for byte<->character interpretation in GBK-based locale contexts (not standalone executable logic).

**Risks / correctness concerns**
- Any mapping error, duplicate byte mapping, or malformed line can break locale generation or produce incorrect conversions.
- CP936/GBK compatibility nuances (e.g., Euro at `0x80`) can create round-trip differences across systems.
- Because this chunk is partial, no conclusion can be made yet about end-of-file integrity (`END CHARMAP`, trailing validity, later ranges).

**Study notes**
- Mapping order is mostly by byte-sequence progression, useful for spotting gaps/collisions.
- Comments embed provenance hints (IBM/Unicode/Microsoft references), valuable for validating contentious mappings.
- For full review, continue with chunks 2/3 and 3/3 to verify completion, terminal markers, and any private-use/commented exceptions.

### Chunk 2: `chunk-fd1df0de86c4-00002-of-00003`

## CHUNK Notes: `sources/base-system/glibc/localedata/charmaps/GBK` (bytes 262144–524288)

### Purpose
This chunk is a large mid-section of the GBK charmap table, mapping Unicode code points to GBK byte sequences for CJK characters. It is data, not executable logic.

### Important symbols / configuration
- Repeating record format: `<UXXXX> /xHH/xHH <CJK>`
  - `<UXXXX>`: Unicode code point.
  - `/xHH/xHH`: GBK encoded byte pair.
  - `<CJK>`: character class tag used in the charmap.
- The chunk begins mid-stream (`f7 <CJK>` then `<U508D> /xb0/xf8 ...`), confirming this is a partial view, not a self-contained block.
- Byte ranges shown are mostly GBK double-byte zones (`0xB0..0xDD` lead-byte regions in this slice), with dense sequential mappings.

### Dependencies
- Consumed by glibc locale/charmap tooling (notably `localedef` path) that parses charmap syntax.
- Semantically depends on GBK standard mapping decisions and surrounding file sections (`CHARMAP` headers/terminators not visible in this chunk).

### Integration role
- Provides canonical Unicode↔GBK mapping data used during locale generation and encoding conversion behavior in GBK-based locales.
- Any downstream iconv/locale behavior for these code points relies on this table’s correctness.

### Risks
- Single-line mapping errors (wrong Unicode or wrong byte pair) can silently cause mojibake or conversion mismatches.
- Because this is a middle chunk, local integrity checks (duplicates/conflicts across full file, header/terminator correctness) cannot be validated here.
- Dense sequential regions are high-risk for off-by-one edits during manual maintenance.

### Study notes
- Treat this as authoritative mapping data; review should be automated (diff/validator), not manual spot edits.
- For future verification, check:
  1. uniqueness of byte-pair keys across full file,
  2. expected monotonic ordering within lead-byte blocks,
  3. round-trip conversion tests for sampled code points from this chunk.

### Chunk 3: `chunk-fd1df0de86c4-00003-of-00003`

### `sources/base-system/glibc/localedata/charmaps/GBK` (chunk `00003-of-00003`)

- **Purpose**: Final segment of the GBK charmap, defining byte-to-Unicode mappings for the high extension region and ending the file with `END CHARMAP` plus display-width rules.
- **Key structure**: Repeated entries like `<UXXXX> /xHH/xHH <CJK>` map a Unicode code point to a 2-byte GBK code.
- **Important symbols/config**:
  - `END CHARMAP` closes mapping definitions.
  - `WIDTH` block sets `"<U4E02>...<UFA29> 2"`, making this large CJK range double-width for locale character width logic.
  - `% <UE815> ...` commented lines indicate reserved/disabled mappings (not active).
- **Coverage in this chunk**:
  - Dense mapping pages in upper byte ranges (`0xDD` through `0xFE` second-byte grids).
  - Includes CJK unified ideographs, compatibility ideographs (e.g., `U+F9xx`, `U+FAxx`), and many extension blocks.
  - Ends with explicit rare mappings and disabled private-use candidates.
- **Dependencies**:
  - Parsed by glibc `localedef` charmap parser (syntax-sensitive).
  - Consumed by locale/ctype generation and conversion paths that rely on GBK mapping tables and width data.
- **Integration role**:
  - Provides the tail of authoritative GBK mapping data used to build runtime locale artifacts.
  - WIDTH rule directly affects terminal/text UI alignment (`wcwidth`-like behavior under this locale data).
- **Risks**:
  - Any manual edit can break round-trip conversion or introduce duplicate/conflicting byte mappings.
  - Off-by-one/range mistakes near `END CHARMAP`/`WIDTH` can corrupt generated locale data.
  - The broad `WIDTH` range is coarse; if upstream Unicode width expectations evolve, display behavior mismatches can appear.
- **Study notes**:
  - Treat this as a declarative table, not algorithmic code.
  - Verify changes with charmap validation/localedef build, uniqueness checks, and round-trip tests for touched code points.
  - Pay special attention to commented private-use lines: uncommenting would change visible charset semantics.
