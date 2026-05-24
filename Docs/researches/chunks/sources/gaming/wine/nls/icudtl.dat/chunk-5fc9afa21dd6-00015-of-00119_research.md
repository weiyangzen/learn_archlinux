## CHUNK Notes — `sources/gaming/wine/nls/icudtl.dat` (bytes `3670016-3932160`)

**Purpose**
- This chunk is clearly part of a packaged ICU data blob (`icudtl.dat`), not source code.
- It stores runtime Unicode/locale resources used for text processing (segmentation, date/time formats, locale strings, conversion tables).

**Important symbols/config visible in this chunk**
- ICU resource section markers: `Brk`, `ResB`, `cnvt`.
- Break-iterator dependency metadata: `boundaries`, `%%DEPENDENCY`, `line`, `line_loose`, `line_normal`, `line_strict`, plus `line_cj.brk`, `line_loose_cj.brk`, `line_normal_cj.brk`.
- Embedded UAX-style rule text for casing and word boundaries:
  - variables like `$CaseIgnorable`, `$ALetter`, `$Numeric`, `$MidNumLet`, `$Extended_Pict`, `$Regional_Indicator`, `$ZWJ`, etc.
- Repeated Unicode license header string from ICU/Unicode data payload.
- Locale/resource identifiers and localized strings (examples seen: `bs_Latn_BA`, `ca`, `ceb`, `chr`, month/day text payloads).

**Dependencies**
- Depends on Unicode property tables and ICU BreakIterator engines.
- Depends on CLDR/ICU locale resource schemas for date/time/calendar formatting.
- Includes charset conversion payload (`cnvt`, e.g. `cns-11643-1992` appears in this region).

**Integration role**
- Loaded by ICU at runtime to provide language-aware behavior without separate text rule files.
- Critical for line/word/grapheme boundary decisions, locale formatting output, and some conversions.

**Risks**
- Binary-level edits are high risk; small corruption can break multiple locales/features.
- Version skew risk: engine/rules mismatch if `icudtl.dat` and ICU consumer version diverge.
- Hard to review with normal diffs; regressions may appear only in specific scripts/locales.

**Study notes**
- Treat as generated/vendor artifact.
- For investigation, unpack/list with ICU tooling (`icupkg`) and validate hashes rather than manual edits.
- If behavior changes are needed, change upstream ICU data/rules and regenerate the bundle.
