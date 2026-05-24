# Research: sources/input/xkeyboard-config/po/hu.po

Source group: `group-022828-66fa015d7e3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/po/hu.po`

**Purpose**
- Hungarian (`hu`) gettext catalog for `xkeyboard-config`, translating keyboard model names, layout names, and XKB option labels from `rules/base.xml` and `rules/base.extras.xml`.

**Important symbols/configuration**
- PO header shows an older sync point: `Project-Id-Version: 2.30.99`, `POT-Creation-Date: 2020-09-24`, `PO-Revision-Date: 2021-01-10`.
- Plural rule: `nplurals=2; plural=(n != 1);`.
- Core structure is standard PO: `msgid`/`msgstr`, source refs (`#:`), translator metadata, and many keyboard indicator tokens (`en`, `ru`, `de`, etc.).
- Contains `#~` obsolete entries at the end (historical removed strings).

**Dependencies**
- Depends on stable msgid keys generated from `rules/base.xml` + `rules/base.extras.xml`.
- Processed by gettext tooling (`msgfmt`, `msgmerge`) during localization/build packaging.

**Integration role**
- Supplies Hungarian UI text in desktop/input-selector surfaces that expose XKB layouts/options.
- Acts as a data file; no runtime logic, but high coupling to exact msgid text.

**Risks**
- Staleness risk: header dates indicate it likely lags newer upstream strings/options.
- Quality inconsistencies/mistakes visible in-file (example: `Danish (no dead keys)` translated as Spanish; `English (UK, Dvorak)` rendered as USA).
- Terminology drift across similar entries (brands, “dead keys”, locale naming style) may confuse users.

**Study notes**
- Preserve technical tokens verbatim (`AltGr`, `Compose`, `&lt; &gt;`, key combos).
- Prioritize diffing against current POT and triaging obsolete/fuzzy coverage.
- Add automated checks: `msgfmt --check` + glossary/style consistency pass.

---

## `sources/input/xkeyboard-config/po/id.po`

**Purpose**
- Indonesian (`id`) gettext catalog for `xkeyboard-config`, covering keyboard hardware names, layouts, variants, and advanced option descriptions.

**Important symbols/configuration**
- Much newer sync point: `Project-Id-Version: 2.45.99`, `POT-Creation-Date: 2025-09-20`, `PO-Revision-Date: 2025-10-01`.
- Plural rule: `nplurals=1; plural=0;` (Indonesian).
- Broad coverage includes newer option families (e.g., Colemak-DH variants, function-key options, custom layout/type options, newer compatibility toggles).
- Same PO mechanics: source refs, indicator codes, and `base` + `base.extras` mapping.

**Dependencies**
- Same gettext/XKB pipeline dependency on exact upstream msgids from XML rule files.
- Translation quality depends on consistent terminology for key actions and levels (2nd/3rd/5th level semantics).

**Integration role**
- Primary Indonesian localization layer for keyboard chooser/settings strings.
- High user-facing impact in installation/setup/input method UI despite being non-executable data.

**Risks**
- Despite freshness, there are apparent string-quality issues:
  - Typo-like model text (`BTC 91116U` vs expected `9116U`).
  - Formatting glitches (missing parenthesis in `Kurdi (Suriah, Latin Q`).
  - Inconsistent wording/transliteration (`Hungaria`/`Hongaria`, mixed English/Indonesian terms).
- Large catalog size raises regression risk when upstream renumbers/rephrases msgids.

**Study notes**
- Run consistency QA for country/language naming and keyboard terminology (“dead keys”, “legacy”, “phonetic”).
- Validate punctuation/placeholders and paired symbols (`()`, `&lt; &gt;`, `+` combos).
- Keep this file as the likely reference for current upstream structure; compare older locales (like `hu.po`) against it for gap analysis.

