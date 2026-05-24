### `sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt` (chunk `chunk-f5d6c0169a55-00001-of-00006`)

- **Purpose**: Machine-readable Unicode 17.0.0 derived normalization/casefold property data, used to drive normalization and loose-matching behavior (not algorithm code itself).

- **Key symbols and structure**:
  - `FC_NFKC_Closure` (deprecated): closure mappings after repeated `NFKC(CaseFold(...))`.
  - `Full_Composition_Exclusion`: code points excluded from canonical composition (NFC).
  - `NFD_QC`, `NFC_QC`, `NFKD_QC`, `NFKC_QC`: quick-check properties with values `Y` (implicit via `@missing`), `N`, `M`.
  - `Expands_On_NFD/NFC/NFKD/NFKC` (deprecated): characters whose normalized form length differs from 1.
  - `NFKC_CF`: explicit compatibility+casefold mappings; supports 1:1, 1:many, and deletion (empty mapping, e.g., `00AD`).
  - File grammar is stable UCD style: `range_or_cp ; property ; value # metadata`, with totals and `@missing` defaults.

- **Dependencies indicated in-file**:
  - Unicode Character Database derivations, especially `CaseFolding.txt`, decomposition/composition data.
  - Normative references: UAX #15 (Normalization) and UAX #44/TR44 (UCD format/semantics).

- **Integration role (repo context)**:
  - Located under Qt’s Unicode data path; likely an input artifact for table/code generation in Qt text/Unicode tooling.
  - This chunk is declarative data only; behavior depends on downstream generators/parsers.

- **Risks / caveats**:
  - Deprecated properties are present; consumers should avoid building new logic on them.
  - Quick-check `M` (“Maybe”) must not be treated as normalized.
  - In-file warnings note per-character expansion is insufficient for full string normalization correctness.
  - Unicode version pinning (`17.0.0`) can cause behavior drift vs older/newer runtime expectations.
  - This is a partial chunk; `NFKC_CF` mapping is cut mid-table, so no completeness assumptions should be made yet.

- **Study notes**:
  - `Full_Composition_Exclusion` and `NFC_QC=No` sections align conceptually; both gate NFC fast/compose behavior.
  - `NFKD/NFKC_QC=No` are much larger than canonical forms due to compatibility characters (presentation forms, enclosed alnum, fullwidth/halfwidth, math alphabets, etc.).
  - `NFKC_CF` is especially security/identifier-relevant because it folds case + compatibility + default-ignorables, and can delete/expand code points.
