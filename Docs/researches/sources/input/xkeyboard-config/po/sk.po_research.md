# Research: sources/input/xkeyboard-config/po/sk.po

Source group: `group-022839-b5ff16c22925`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/xkeyboard-config/po/sk.po`

- **Purpose:** Slovak gettext catalog for `xkeyboard-config` UI labels (keyboard models, layouts, options, indicators) used by tools that surface XKB names.
- **Important symbols/configuration:** Standard PO header (`Language: sk`, UTF-8, `Plural-Forms: nplurals=3...`), many `msgid`/`msgstr` pairs, frequent `#, fuzzy`, and many obsolete entries marked `#~`.
- **Dependencies:** Generated source strings come from `../rules/base.xml.in.h` and `../rules/base.extras.xml.in.h`; consumed by gettext/libintl tooling in the xkeyboard-config build/install chain.
- **Integration role:** Provides Slovak display text for layout/model selectors and option descriptions in desktop keyboard settings and related XKB frontends.
- **Risks:** File is dated to 2017 (`Project-Id-Version: 2.21.99`) and shows substantial fuzzy/untranslated content, implying stale coverage vs newer upstream strings; potential mislabeled UI items where fuzzy mappings were not reviewed.
- **Study notes:** Prioritize triage of `fuzzy` and empty `msgstr`, then remove/refresh legacy `#~` history during sync to current POT; run gettext validation (`msgfmt --check`) and diff against current `rules/base*.xml` catalogs.

### FILE: `sources/input/xkeyboard-config/po/sl.po`

- **Purpose:** Slovenian gettext catalog for the same XKB labels/options, with broad and modern string coverage.
- **Important symbols/configuration:** Header shows current vintage (`Project-Id-Version: 2.46.99`, `POT-Creation-Date: 2026-02-04`), UTF-8, Slovenian plural rule (`nplurals=4...`), and direct references to `rules/base.xml` and `rules/base.extras.xml`.
- **Dependencies:** Tied to current upstream XML rule files; parsed by gettext tooling and packaged into locale data consumed by XKB-aware UI components.
- **Integration role:** Primary Slovenian localization layer for keyboard model/layout naming and advanced option descriptions (switching, modifiers, compose, numeric keypad behavior, etc.).
- **Risks:** Functional risk is low (mostly labels), but translation-quality drift exists: visible inconsistencies/likely mistranslations in some entries (e.g., wrong language adjective in a few strings), plus terminology/style inconsistency across large option text.
- **Study notes:** Use targeted QA rather than full rewrite: check suspicious entries against `msgid`, enforce glossary consistency (`Alt/Ctrl/Win`, “dead keys”, layout terminology), and run `msgfmt --check` + reviewer pass on long option descriptions where copy/paste errors are easiest.

