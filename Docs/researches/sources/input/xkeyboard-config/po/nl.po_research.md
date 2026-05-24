# Research: sources/input/xkeyboard-config/po/nl.po

Source group: `group-022833-ae244845151f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/po/nb.po`

- **Purpose**: Norwegian Bokmål gettext catalog for `xkeyboard-config`, translating keyboard model/layout/option labels exposed from XKB rules.
- **Key structure/symbols**:
  - Standard PO header with old metadata (`Project-Id-Version: 1.5`, `POT-Creation-Date: 2009-01-13`).
  - Entries reference `../rules/base.xml.in.h` and `../rules/evdev.xml.in.h`, showing extraction from generated C-header-style templates used at that time.
  - Contains many untranslated `msgstr ""` items and several `#, fuzzy` entries (e.g., EuroSign, Nativo, Programmer Dvorak, Urdu alt phonetic).
- **Dependencies**:
  - GNU gettext PO workflow (`msgid`/`msgstr`, fuzzy flags).
  - Upstream rule sources `base.xml.in.h` / `evdev.xml.in.h`.
- **Integration role**:
  - Supplies localized labels for keyboard configuration UIs/tools that read XKB rule descriptions; Norwegian users get localized names where translations exist.
- **Risks / quality issues**:
  - **Coverage gap**: large untranslated surface means mixed English/Norwegian UI.
  - **Staleness**: very old template/version likely missing newer layouts/options.
  - **Fuzzy entries** may ship imprecise wording if not reviewed.
  - Minor apparent typo risk in translated proper names (e.g., “Irsrael”).
- **Study notes**:
  - Good example of legacy xkeyboard-config i18n era (`*.xml.in.h`) before newer direct XML references.
  - Useful for tracking localization debt and evolution from historical catalogs to modern ones.

## `sources/input/xkeyboard-config/po/nl.po`

- **Purpose**: Dutch translation catalog for modern `xkeyboard-config`, covering keyboard models, languages, layout variants, and option descriptions.
- **Key structure/symbols**:
  - Modern header (`xkeyboard-config-2.39.99`, 2023 dates, plural forms).
  - Rich translator guidance block (“Vocabulair”) defines terminology conventions (e.g., dead keys, Compose, layout, levels).
  - Source refs point directly to `rules/base.xml` and `rules/base.extras.xml` line numbers.
  - Includes many translator comments explaining linguistic/technical choices, plus obsolete entries marked `#~`.
- **Dependencies**:
  - GNU gettext toolchain and PO metadata conventions.
  - Upstream rule XML files (`base.xml`, `base.extras.xml`) as extraction sources.
- **Integration role**:
  - Acts as a high-coverage Dutch localization layer for XKB rule labels/options used by desktop keyboard-settings interfaces.
- **Risks / quality issues**:
  - Very large file: maintenance burden when upstream strings shift.
  - Some entries include open translator uncertainty (`FIXME` comments), signaling potential ambiguity.
  - Risk of terminology drift if glossary conventions are not kept aligned with future translators.
- **Study notes**:
  - Strong reference implementation for translation consistency: glossary, rationale comments, and consistent handling of technical terms.
  - Shows transition from legacy string sets to current, broader option space (including extras and specialized layouts).

