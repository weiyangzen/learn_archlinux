### `sources/gaming/wine/nls/icudtl.dat` (chunk `5fc9afa21dd6-00023-of-00119`, bytes `5767168-6029312`)

- **Purpose**: This chunk is binary ICU data, not source code. It mainly appears to store **Unicode collation resources** (locale-specific sort/search behavior), plus locale alias metadata.
- **Important symbols/configuration seen in plaintext**:
  - Resource/container markers: `ResB`, `UCol`, `%%CollationBin`, `Sequence`, `Version`, `collations`.
  - Collation variants: `standard`, `search`, `traditional`, `dictionary`.
  - Locale/alias strings: examples include `sr_Latn`, `sr_Latn_BA`, `sr_Latn_RS`, `sr_Cyrl_RS`, `sr_Cyrl_ME`.
  - Rule fragments indicating ICU tailoring syntax: `normalization on`, `reorder ...`, `before 1`, script names like `Deva`, `Beng`, `Guru`, `Gujr`, `Orya`, `Taml`, `Telu`, `Knda`, `Mlym`, `Sinh`, and Thai-related tailoring.
- **Dependencies**: Intended for ICU consumers (collation/search/normalization engines). Correct behavior depends on compatibility between this data bundle and the ICU runtime expecting this format/version.
- **Integration role**: Provides runtime locale behavior (sorting, search collation, script reorder priorities, contractions/expansions) for components in the Wine stack that rely on ICU-style locale handling.
- **Risks**:
  - Opaque binary: hard to review/diff; behavior changes are difficult to spot in PRs.
  - Version skew risk: mismatched ICU runtime/data can cause subtle locale bugs or load failures.
  - High regression sensitivity: small data changes can alter user-visible ordering/search for many languages.
- **Study notes**:
  - Treat as generated/vendor artifact; do not hand-edit.
  - For analysis, decode with ICU tooling (`icupkg`, `derb`, `icuinfo`) and compare extracted resources by locale/collation type.
  - Prioritize tests around locales visible here (notably Serbian Latin/Cyrillic and Indic-script reorder-heavy tailorings).
