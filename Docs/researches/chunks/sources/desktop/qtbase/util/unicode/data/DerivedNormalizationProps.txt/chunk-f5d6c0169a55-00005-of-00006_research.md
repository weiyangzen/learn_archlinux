## CHUNK: `sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt` (chunk-f5d6c0169a55-00005-of-00006)

- **Purpose:** This chunk is Unicode derived-property data used for normalization/casefold behavior, primarily the tail of `NFKC_SCF` mappings and the start of `Changes_When_NFKC_Casefolded (CWKCF)`.
- **What this part contains:**  
  - Large explicit `NFKC_SCF` mappings from compatibility/presentation characters to normalized lowercase-compatible sequences.  
  - A transition marker (`# Total code points: 10545`) ending that derived set.  
  - Beginning of CWKCF listing characters where `cp != NFKC_Casefold(cp)`.

- **Important symbols/config structure:**  
  - Record shape: `codepoint_or_range ; Property ; mapping # category name`.  
  - **`NFKC_SCF`**: normalized compatibility + simple casefold target sequence (can be empty or multi-codepoint).  
  - **`Changes_When_NFKC_Casefolded`**: boolean-like derived membership list.  
  - Range notation (`A..B`) and category tags (`L&`, `Lo`, `Cf`, `Mn`, etc.) are key for parsers/generators.

- **Notable data themes in this chunk:**  
  - Arabic presentation forms/ligatures (`FE70..FEFC`, `FDF*`, `1EE**`) map to base Arabic sequences.  
  - Fullwidth/halfwidth compatibility forms (`FF**`) map to ASCII/Katakana/Hangul base forms.  
  - Mathematical alphanumeric symbols (`1D400+`) collapse to plain Latin/Greek/digits.  
  - CJK compatibility ideographs (`2F800..2FA1D`) map to unified ideographs.  
  - Variation selectors/tags/reserved blocks appear with empty mappings, relevant for stability checks.
  - CWKCF starts with major uppercase/case-sensitive and compatibility-sensitive ranges (Latin/Greek/Cyrillic/Armenian/etc.).

- **Dependencies:**  
  - Depends on Unicode Character Database derivation conventions and versioned Unicode property definitions.  
  - Consumed by Qt Unicode tooling/runtime normalization/casefold logic (via generated tables).

- **Integration role:**  
  - Provides canonical source data that drives generated normalization/casefold tables, ensuring text equivalence, search/matching behavior, and identifier/string comparison consistency across scripts.

- **Risks:**  
  - Version drift with Unicode upstream can silently change normalization outcomes.  
  - Compatibility folding can collapse visually distinct symbols (security/spoofing and semantic-loss risk).  
  - Multi-codepoint expansions increase complexity for indexing, cursoring, and length assumptions.  
  - Mishandling `Cf/Mn` and selector/tag code points can break round-tripping or filtering.

- **Study notes:**  
  - Treat this as **data authority**, not hand-edited logic.  
  - Verify parser handles empty mappings, long expansions, and large ranges correctly.  
  - When auditing behavior changes, diff by Unicode version and focus on high-impact blocks here (`FF**`, `1D***`, `2F8**`, `1EE**`, CWKCF capitals).
