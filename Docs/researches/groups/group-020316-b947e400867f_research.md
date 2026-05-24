### `sources/gaming/wine/nls/c_28591.nls`
- **Purpose**: Binary NLS table for Windows code page **28591** (by naming, ISO-8859-1 / Latin-1) used by Wine for byte↔Unicode conversion and locale-sensitive character operations.
- **Important symbols/configuration**: No source-level symbols (data-only blob). The dump shows:
  - ASCII identity region (`0x20-0x7E` visible as normal ASCII run).
  - Large extended-byte mapping/case/collation data blocks.
  - Repeated `Aa`, `Cc`, `Ee`, etc. patterns consistent with case-fold/normalization helper tables.
- **Dependencies**: Loaded by Wine NLS/locale runtime (not self-executing). Indirectly used by Win32 text APIs (e.g., multibyte conversion, case mapping, string compare/sort).
- **Integration role**: Provides legacy Western-European text compatibility for Windows games/apps expecting CP28591 behavior.
- **Risks**:
  - Silent mojibake if any byte mapping entry is wrong.
  - Case/compare mismatches can affect filename matching, config key lookup, and gameplay/chat text behavior.
  - Binary format is hard to review; accidental corruption is easy.
- **Study notes**:
  - Treat as generated/reference data, not hand-edited logic.
  - Verify with round-trip tests (`byte -> Unicode -> byte`) and API parity tests against Windows for CP28591.

### `sources/gaming/wine/nls/c_28592.nls`
- **Purpose**: Binary NLS table for code page **28592** (by naming, ISO-8859-2 / Latin-2), mainly Central/Eastern European character handling.
- **Important symbols/configuration**:
  - Data-only `.nls` payload with header + mapping tables.
  - Visible non-ASCII mapping region differs from `c_28591.nls`, indicating different upper-half byte assignments.
  - Contains case/collation-like pattern blocks similar to other Wine NLS files.
- **Dependencies**: Same Wine NLS loader/path as other code pages; consumed by locale/encoding APIs at runtime.
- **Integration role**: Enables correct rendering/conversion/case behavior for languages using Latin-2 characters in legacy-encoded resources or network text.
- **Risks**:
  - Incorrect diacritic mappings cause broken UI/chat text for CEE locales.
  - Subtle case-fold differences can break search/sort/equality in app logic.
  - Hard to diff semantically without decoder tooling.
- **Study notes**:
  - Compare against canonical CP28592 mapping tables and Windows API outputs.
  - Focus regression tests on upper-half bytes (`0x80-0xFF`) and case conversions.

### `sources/gaming/wine/nls/c_28593.nls`
- **Purpose**: Binary NLS table for code page **28593** (by naming, ISO-8859-3 / Latin-3) for legacy locale compatibility.
- **Important symbols/configuration**:
  - No callable code; structured binary tables only.
  - Distinct high-byte mapping/case data from 28591/28592, as expected for a different ISO-8859 variant.
  - ASCII baseline and extended lookup/case/collation blocks are present.
- **Dependencies**: Same Wine NLS infrastructure and Win32-compatible text API path.
- **Integration role**: Supports applications/assets expecting CP28593-specific byte semantics.
- **Risks**:
  - Mapping drift from Windows behavior can cause interoperability bugs in old game assets/localized text.
  - Case/sort deviations may produce locale-specific edge-case failures.
  - Binary edits are opaque and high-risk without regeneration workflow.
- **Study notes**:
  - Prefer provenance/generation validation over manual byte editing.
  - Add targeted compatibility checks for conversion, casing, and compare operations under CP28593.
