# Research: sources/input/xkeyboard-config/po/kab.po

Source group: `group-022831-d86ec0912b39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/po/kab.po`

- **Purpose:** Kabyle (`kab`) gettext catalog for `xkeyboard-config`; localizes keyboard model names, layout names, and XKB option descriptions referenced from `rules/base.xml` and `rules/base.extras.xml`.
- **Important symbols/configuration:** Standard PO header fields are present (`Project-Id-Version: 2.45.99`, `POT-Creation-Date: 2025-09-20`, `PO-Revision-Date: 2025-09-21`, `Plural-Forms: nplurals=2; plural=n > 1;`). Entries use `#: rules/...` source references and `msgid`/`msgstr` pairs. Many entries are still empty (`msgstr ""`), while some are translated (notably many Kabyle/Berber/French/Arabic-related labels and many hardware names left unchanged).
- **Dependencies:** Depends on upstream message keys extracted from XKB XML rule files; compiled/used via gettext tooling in the xkeyboard-config localization pipeline.
- **Integration role:** Supplies Kabyle UI labels in keyboard-layout selectors (desktop/system tools consuming xkeyboard-config metadata), improving discoverability of models/options for Kabyle users.
- **Risks:** High untranslated coverage in the shown content means mixed-language UI. A few translations appear inconsistent/typo-prone (for example variant wording/spelling drift), which can reduce searchability or user trust. Empty strings also increase regression risk when upstream msgids change.
- **Study notes:** Prioritize completion of high-frequency sections first (generic PC models, language names, switching/options blocks). Run PO QA (`msgfmt --check`, fuzzy/untranslated reports) and terminology normalization for repeated tokens (`dead keys`, layout-switch verbs, regional names).

## `sources/input/xkeyboard-config/po/ko.po`

- **Purpose:** Korean (`ko`) gettext catalog for `xkeyboard-config`; translates the same keyboard metadata surface (models/layouts/options) for Korean UI consumers.
- **Important symbols/configuration:** Header shows active maintenance (`Project-Id-Version: 2.46.99`, `POT-Creation-Date: 2026-02-04`, `PO-Revision-Date: 2026-02-07`). The top translator notes define explicit style policy (brand spellings, key-name conventions, transliteration rules, handling of `US/UK/intl/alt./dead key`). File includes normal entries plus obsolete `#~` historical entries; many comments document linguistic decisions.
- **Dependencies:** Same gettext/XKB rules dependency chain as other `po/*.po` catalogs; relies on stable msgids from `rules/base.xml` and `rules/base.extras.xml`.
- **Integration role:** Acts as a near-complete Korean localization layer for keyboard configuration UIs, including advanced XKB options (Caps/Alt/Compose behaviors, numeric keypad modes, compatibility flags).
- **Risks:** Despite broad coverage, there are visible correctness issues in the excerpt: some likely semantic swaps/mistranslations (for example left/right one-handed Dvorak labels, several language-name mappings, occasional terminology inconsistencies). These can mislead users when selecting layouts/options.
- **Study notes:** Treat this file as mature but QA-sensitive. Recommended pass: validate directional terms (`left/right`), language-vs-country naming consistency, and suspicious lexical choices; then run automated PO checks and a targeted review of recently added msgids around newer options.

