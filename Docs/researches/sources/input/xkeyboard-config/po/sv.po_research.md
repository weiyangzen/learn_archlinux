# Research: sources/input/xkeyboard-config/po/sv.po

Source group: `group-022842-66024f82d580`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/po/sv.po`

- **Purpose**
  - Swedish gettext catalog for `xkeyboard-config`, translating keyboard model names, layout names, language names, and XKB option labels shown in UI tools.

- **Important symbols / configuration**
  - Standard PO header metadata (`Project-Id-Version: 2.46.99`, `POT-Creation-Date: 2026-02-04`, `PO-Revision-Date: 2026-02-05`, `Language: sv`).
  - `msgid`/`msgstr` pairs map strings extracted from `rules/base.xml` and `rules/base.extras.xml`.
  - Many short layout indicators (`"sv"`, `"ru"`, `"ar"`, etc.) are intentionally unchanged.
  - Contains `#~` obsolete entries at end (historical removed strings).

- **Dependencies**
  - GNU gettext PO toolchain (`msgfmt`, `msgmerge`, etc.).
  - Upstream `xkeyboard-config` XML rule files as source of extracted strings.
  - Translator tooling noted (`Poedit 3.8`).

- **Integration role**
  - Loaded by desktop/XKB consumers (display managers, DE keyboard settings, installer UIs) to present Swedish-localized keyboard choices and option descriptions.

- **Risks**
  - Terminology/quality drift across thousands of entries is likely over time.
  - Obsolete entries can distract maintainers if not periodically cleaned.
  - Some visible inconsistencies/possible typos (example: `Tifinagh-aternativ`) suggest need for targeted QA.
  - HTML entities (`&lt; &gt;`) and technical key names must remain exact to avoid confusing option labels.

- **Study notes**
  - Validate catalog syntax/completeness with `msgfmt --check`.
  - Run diff-based review against POT updates to catch untranslated/new option strings early.
  - Spot-check repeated technical phrases (dead keys, level chooser, modifier mapping) for consistency.

---

## FILE: `sources/input/xkeyboard-config/po/tr.po`

- **Purpose**
  - Turkish gettext catalog for `xkeyboard-config`, localizing the same keyboard models/layouts/options for Turkish-speaking users.

- **Important symbols / configuration**
  - Header includes `Plural-Forms: nplurals=1; plural=0` (Turkish plural rule), `Language: tr`, and 2026 revision metadata.
  - Maps `msgid` text from `rules/base.xml` and `rules/base.extras.xml` into Turkish `msgstr`.
  - Uses untranslated layout codes (`"tr"`, `"en"`, `"ru"`, etc.) as identifiers.
  - Tooling marker: `X-Generator: Gtranslator 42.0`.

- **Dependencies**
  - Same gettext pipeline and upstream XML extraction sources as other locale files.
  - Consumed by XKB-aware UI stacks that use locale catalogs.

- **Integration role**
  - Provides Turkish UI text for selecting keyboard hardware/layout and advanced behaviors (Compose, Caps Lock modes, Alt/Win remaps, keypad behavior).

- **Risks**
  - Very large catalog increases chance of copy/paste translation mistakes.
  - Apparent inconsistencies are visible (example: `English (Mali, US, intl.)` translated with “Macintosh”; right-handed Dvorak line appears duplicated as “solak”).
  - Minor wording/typo issues can reduce clarity in settings UIs.
  - Technical tokens and key names must stay precise; mistranslating those can mislead users configuring shortcuts/modifiers.

- **Study notes**
  - Prioritize QA on high-impact option groups (layout switching, modifier behavior, Caps Lock behavior).
  - Use automated checks (`msgfmt --check`) plus targeted semantic review for near-duplicate strings.
  - Compare against adjacent locales or upstream English for suspiciously repeated/contradictory translations.

