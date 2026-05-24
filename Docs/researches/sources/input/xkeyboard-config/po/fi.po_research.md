# Research: sources/input/xkeyboard-config/po/fi.po

Source group: `group-022822-a632daef3781`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/xkeyboard-config/po/fi.po`

**Purpose**
- Finnish (`fi`) gettext catalog for `xkeyboard-config`, translating keyboard model/layout/option labels shown to users.
- Maps upstream `msgid` strings (from `rules/base.xml` and `rules/base.extras.xml`) to Finnish `msgstr` text.

**Important symbols/configuration**
- Standard PO header is populated: `Project-Id-Version: xkeyboard-config 2.46.99`, UTF-8 encoding, `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Locale identity fields are present (`Language: fi`, translators, revision timestamps).
- Entries are source-referenced (`#: rules/base.xml:<line>`), so each translation is tied to a specific XML rule label.
- Contains active entries plus many obsolete historical entries (`#~ msgid`/`#~ msgstr`) for removed/renamed upstream strings.

**Dependencies**
- Depends on gettext PO tooling (`msgfmt`, merge/update workflows) and upstream XKB rule strings generated from `rules/base.xml` / `rules/base.extras.xml`.
- Depends on exact `msgid` stability: changed upstream text creates new untranslated entries until merged.

**Integration role**
- Provides Finnish UI text for keyboard selection and option panels (models, language layouts, switching keys, compose/caps/level behavior, keypad behavior, compatibility toggles).
- Acts as a localization layer only; does not define keyboard behavior itself.

**Risks / quality concerns**
- Semantic mistranslations are visible in sample entries and can mislead users configuring key behavior.
- Likely copy/paste/key-name drift in some options (example pattern: wrong modifier key named in translation).
- Some entries appear to invert meaning (example pattern: “chooses level” vs “never chooses level”), which is high-impact for settings text.
- Minor typographic/orthographic issues exist (quote mismatches, occasional typos), lowering trust/readability.
- Large obsolete tail increases maintenance noise and review difficulty.

**Study notes**
- Run validation passes focused on semantics, not just syntax: `msgfmt --check` plus targeted review of modifier/level-option strings.
- Prioritize auditing high-impact option groups: layout switching, 3rd/5th-level chooser keys, Caps/Alt/Win behavior.
- Compare suspect translations against nearby sibling entries to catch copy drift quickly.
- Keep obsolete entries but separate review focus on active (non-`#~`) catalog for current runtime impact.

