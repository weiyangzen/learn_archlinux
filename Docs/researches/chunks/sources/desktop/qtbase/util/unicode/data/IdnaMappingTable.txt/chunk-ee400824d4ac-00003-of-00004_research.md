## `sources/desktop/qtbase/util/unicode/data/IdnaMappingTable.txt` (chunk `00003/00004`)

- **Purpose (from this chunk):** Defines IDNA disposition/mapping rules for a large span of supplementary-plane code points (roughly `10B60` through `E0001` in this excerpt), including script letters, symbols, emoji, CJK extensions, compatibility ideographs, and noncharacters.

- **Important symbols/configuration in the data format:**
  - `range/status` form: `XXXX..YYYY ; <status> [; mapping] [; ; NV8]`.
  - **Statuses seen:** `valid`, `mapped`, `disallowed`, `ignored`.
  - **`mapped` entries** normalize characters to canonical targets (often lowercase/base forms or compatibility decompositions), including multi-code-point outputs.
  - **`NV8` marker** appears on many symbol/emoji/punctuation blocks.
  - Comments carry Unicode version provenance (`# 5.2`, `# 17.0`, etc.) and block names.

- **Notable content patterns in this chunk:**
  - Many newly encoded or historic scripts are explicitly partitioned into `valid` vs reserved `disallowed` ranges.
  - Strong case-folding style mappings for non-Latin scripts (examples include Old Hungarian, Garay, Warang Citi, Medefaidrin, Beria Erfe, Adlam).
  - Very large compatibility mappings for:
    - Mathematical alphanumeric symbols to ASCII/Greek base letters and digits.
    - Arabic mathematical alphabetic symbols to base Arabic letters.
    - Enclosed/ornamental letters/digits and squared/circled forms to plain text equivalents.
    - CJK compatibility ideographs (`2F800+`) to unified ideographs.
  - Emoji/symbol blocks (`1F300+`, `1FA00+`, etc.) are predominantly `valid` (many tagged `NV8`), with reserved gaps `disallowed`.
  - Plane-edge noncharacters (`...FFFE`, `...FFFF`) are consistently `disallowed`.

- **Dependencies and integration role:**
  - This file is a **data source** for Unicode/IDNA processing in Qt’s unicode tooling (`qtbase/util/unicode` path context).
  - Downstream parsers/generators must consume range rules, statuses, and mappings exactly; outputs likely feed runtime IDNA acceptance/normalization behavior.

- **Risks / things to watch:**
  - **Parser correctness risk:** mixed record shapes (`mapped` with 1+ target code points, `ignored`, optional `NV8` field).
  - **Security/behavior risk:** broad compatibility mappings (math/enclosed forms → plain letters/digits) can affect spoof/confusable handling if upstream logic assumes visual distinctness.
  - **Version-skew risk:** entries span old to very new Unicode versions (up to `17.0` in this chunk); generator/runtime mismatch can cause inconsistent IDNA results.
  - **Chunk boundary risk:** excerpt ends mid-stream (`E0001 ; disallowed ...`), so final file-level conclusions need remaining chunk context.

- **Study notes for follow-up:**
  - Confirm how Qt’s parser interprets `NV8` and `ignored` versus `valid/disallowed/mapped`.
  - Trace where generated tables are consumed in IDNA/URL code paths.
  - Validate handling of multi-code-point mappings and reserved-range defaults at boundaries.
