# Research: sources/base-system/glibc/localedata/locales/iso14651_t1

Source group: `group-002388-32a1f0c2d5dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/localedata/locales/i18n_ctype`
- **Purpose:** Core Unicode `LC_CTYPE` data source used as the common base (`copy "i18n"`) for many locales.
- **Key symbols/config:** Massive definitions for character classes (`upper`, `lower`, `alpha`, `digit`, `space`, `punct`, `graph`, `print`, etc.), case maps (`toupper`, `tolower`, `map "totitle"`), and custom classes (`combining`, `combining_level3`).
- **Dependencies:** Auto-generated from Unicode data (`UnicodeData.txt`, `DerivedCoreProperties.txt`) via `gen_unicode_ctype.py`; consumed by locale files through `copy`.
- **Integration role:** Central classification/case-fold behavior across glibc locale processing, regex character classes, and casing routines.
- **Risks:** Header metadata says generated for Unicode 14.0.0 while comments mention Unicode 17.0.0 coverage; this version skew can confuse audits. File size makes manual edits error-prone.
- **Study notes:** Treat as generated artifact; validate by generator + upstream Unicode inputs, not hand-edit review.

### `sources/base-system/glibc/localedata/locales/ia_FR`
- **Purpose:** Interlingua locale for France.
- **Key symbols/config:** Inherits most behavior from `fr_FR`; custom `LC_TIME` day/month names, `LC_MESSAGES` yes/no strings, and country/language fields in `LC_ADDRESS`.
- **Dependencies:** `copy "fr_FR"` for `LC_CTYPE`, `LC_COLLATE`, numeric/monetary/measurement/paper/name/telephone.
- **Integration role:** Lightweight language overlay on French regional conventions.
- **Risks:** Old metadata (2013); mixed inheritance/custom fields may drift from upstream French locale changes.
- **Study notes:** Good example of “minimal delta locale” pattern.

### `sources/base-system/glibc/localedata/locales/id_ID`
- **Purpose:** Indonesian locale for Indonesia.
- **Key symbols/config:** `LC_CTYPE` from `i18n` plus `translit_combining`; collation from `iso14651_t1`; localized monetary, numeric, time, messages, telephone, address.
- **Dependencies:** `copy "i18n"`, `include "translit_combining"`, `copy "iso14651_t1"`, and `copy "i18n"` for some categories.
- **Integration role:** Full regional defaults for Indonesian formatting.
- **Risks:** Very old base data; several format strings use escaped slashes (`//`) which are easy to misread; may hide legacy choices.
- **Study notes:** Check `d_fmt` and message regexes when testing shell/tool prompts.

### `sources/base-system/glibc/localedata/locales/ig_NG`
- **Purpose:** Igbo locale for Nigeria with tailored collation.
- **Key symbols/config:** Complex `LC_COLLATE` adds Igbo digraphs (`ch`, `gb`, `gh`, `gw`, `kp`, `kw`, `nw`, `ny`, `sh`) and dotted letters via precomposed + combining variants.
- **Dependencies:** Starts from `iso14651_t1`, then `reorder-after` rules; many other categories copied from `en_NG`.
- **Integration role:** Language-specific lexical ordering layered over English-Nigeria defaults.
- **Risks:** Multiple `FIXME` markers; address comments reference South Africa; potential cultural/data inaccuracies if unmaintained.
- **Study notes:** Collation section is the main high-value part; verify canonical equivalence behavior for combining forms.

### `sources/base-system/glibc/localedata/locales/ik_CA`
- **Purpose:** Inupiaq locale for Canada with custom alphabet ordering.
- **Key symbols/config:** Custom `LC_COLLATE` for digraphs (`ch`, `sr`) and special letters (`ġ`, `ḷ`, `ł`, `ŋ`, `ñ`, composed `ł̣` handling).
- **Dependencies:** Base `iso14651_t1` + explicit reordering; most non-collation categories copied from `en_CA`.
- **Integration role:** Adds Inupiaq sorting while reusing Canadian defaults.
- **Risks:** No CLDR collation source; comments note uncertainty; several `FIXME` areas.
- **Study notes:** Useful case of locale-specific collation without strong upstream standardization.

### `sources/base-system/glibc/localedata/locales/is_IS`
- **Purpose:** Icelandic locale for Iceland.
- **Key symbols/config:** Icelandic-tailored collation (`á`, `ð`, `é`, `í`, `ó`, `ú`, `ý`, `þ`, `æ`, `ö`, etc.) over `iso14651_t1`; `LC_CTYPE` from `i18n` + transliteration.
- **Dependencies:** `copy "iso14651_t1"`, `copy "i18n"`, `include "translit_combining"`.
- **Integration role:** Full Icelandic regional behavior (time, numeric, monetary, address).
- **Risks:** Some metadata/content appears legacy (e.g., unusual `country_isbn` value format); requires verification against modern standards.
- **Study notes:** Good example of CLDR-aligned reorder tailoring plus explicit Icelandic `þ` placement.

### `sources/base-system/glibc/localedata/locales/iso14651_t1`
- **Purpose:** Base collation template entry point for many locales.
- **Key symbols/config:** Copies `iso14651_t1_common`; adds `<HAN>` script block with CJK range ordering scaffold.
- **Dependencies:** Strongly depends on `iso14651_t1_common` for primary weight tables.
- **Integration role:** Default collation baseline that locale files extend/reorder.
- **Risks:** Han block range (`U4E00..U9FA5`) is narrow versus full modern CJK space; likely intentional legacy strategy but worth auditing.
- **Study notes:** Most logic is upstream in `iso14651_t1_common`, not this wrapper.

### `sources/base-system/glibc/localedata/locales/it_CH`
- **Purpose:** Italian locale for Switzerland.
- **Key symbols/config:** `LC_CTYPE` from `it_IT`; collation from `iso14651_t1`; messages in Italian; monetary/numeric from `de_CH`; Italian time names.
- **Dependencies:** `copy "it_IT"`, `copy "de_CH"`, `copy "iso14651_t1"`, `copy "i18n"` for paper/measurement.
- **Integration role:** Hybrid locale matching Swiss numeric/currency conventions with Italian language text.
- **Risks:** Cross-locale inheritance can introduce subtle inconsistencies (e.g., punctuation/date/time expectations across tools).
- **Study notes:** Good model for region-language hybridization.

### `sources/base-system/glibc/localedata/locales/it_IT`
- **Purpose:** Core Italian locale for Italy.
- **Key symbols/config:** `LC_COLLATE` from `iso14651_t1`; `LC_CTYPE` from `i18n` + transliteration; euro monetary defaults; Italian time/messages/address metadata.
- **Dependencies:** `copy "iso14651_t1"`, `copy "i18n"`, `include "translit_combining"`.
- **Integration role:** Base Italian locale reused by variants (e.g., `it_IT@euro`, `it_CH` partial).
- **Risks:** Legacy formatting patterns and old metadata; escaped slash date format may surprise consumers expecting `-` or `/` directly.
- **Study notes:** Acts as inheritance anchor for Italian-family locales.

### `sources/base-system/glibc/localedata/locales/it_IT@euro`
- **Purpose:** Euro variant of Italian Italy locale (historical compatibility flavor).
- **Key symbols/config:** Nearly all categories copied directly from `it_IT`; own `LC_IDENTIFICATION`.
- **Dependencies:** `copy "it_IT"` for most categories, `copy "iso14651_t1"` for collation.
- **Integration role:** Backward-compatible alias-style locale while preserving explicit `@euro` name.
- **Risks:** Redundant maintenance surface if base locale changes and variant expectations diverge.
- **Study notes:** Primarily packaging/compatibility, not behavioral innovation.

### `sources/base-system/glibc/localedata/locales/iu_CA`
- **Purpose:** Inuktitut locale for Canada (Nunavut-focused), partially localized.
- **Key symbols/config:** Inuktitut `LC_ADDRESS` and much of `LC_TIME` in syllabics; many categories copied from `en_CA`; explicit TODO/FIXME for collation/messages/time completeness.
- **Dependencies:** Heavy inheritance from `en_CA`.
- **Integration role:** Provides basic locale availability with partial language localization.
- **Risks:** Incomplete localization (`TODO`, `FIXME`), uncertain collation correctness, and sparse `LC_MESSAGES` (regexes only).
- **Study notes:** Treat as work-in-progress locale; validate UX-critical fields before relying in production.

