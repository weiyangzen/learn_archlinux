## CHUNK Research: `sources/gaming/wine/nls/icudtl.dat` (bytes `4980736-5242880`)

**Purpose**
- This chunk is binary ICU data, not source code.
- It appears to contain locale/collation resources (sorting and text comparison behavior), likely part of a bundled ICU data file used at runtime.

**Important symbols/configuration detected**
- Repeated resource/container markers: `ResB`, `UCol`, `%%ALIAS`, `%%CollationBin`.
- Collation metadata strings: `collations`, `standard`, `phonetic`, `Sequence`, `Version`.
- Locale aliases visible: `ckb`, `ckb_IQ`, `ckb_IR`.
- Rule-like text fragments include script reorder/normalization references (e.g., Devanagari/Bengali/Gurmukhi/Gujarati/Oriya/Tamil/Telugu/Kannada/Malayalam/Sinhala names appear in encoded text).

**Dependencies**
- Consumed by ICU runtime components (especially collation APIs).
- Upstream consumers in this repo path likely include Wine/Chromium text handling layers that rely on ICU data lookup by locale and collation type.

**Integration role**
- Provides data tables for locale-sensitive string operations (sort order, comparisons, possibly search behavior).
- Not executable logic; behavior changes only when this data blob version/content changes.

**Risks**
- Manual edits are high-risk and effectively unsupported: binary offsets/tables would desynchronize.
- Corruption here would cause subtle or severe i18n regressions (wrong sort order, locale fallback issues, startup/runtime failures in components expecting valid ICU bundle format).
- Partial chunk view prevents validating whether entries are complete or internally consistent.

**Study notes**
- Treat as generated/vendor artifact; trace behavior via ICU tooling/docs rather than direct editing.
- For deeper analysis, inspect adjacent chunk boundaries or parse the full `icudtl.dat` with ICU data tools to list actual resource keys and locale mappings.

