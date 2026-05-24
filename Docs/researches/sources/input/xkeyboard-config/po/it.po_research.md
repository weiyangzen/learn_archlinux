# Research: sources/input/xkeyboard-config/po/it.po

Source group: `group-022829-ba1aeeedb0f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/po/it.po`

**Purpose**
- Italian localization catalog for `xkeyboard-config` keyboard model/layout/option labels.
- Translates strings originating from `rules/base.xml` and `rules/base.extras.xml` into UI-facing Italian.

**Important symbols/configuration**
- Standard gettext PO header metadata: `Project-Id-Version: 2.30.99`, `POT-Creation-Date: 2020-09-24`, `Language: it`, `Plural-Forms: nplurals=2; plural=(n != 1)`.
- Extensive translator guidance comments explain the XML structure (`modelList`, `layoutList`, `optionList`) and glossary choices (e.g., “dead keys”, “legacy”).
- Contains active entries (`msgid`/`msgstr`) plus obsolete history entries (`#~ msgid`).

**Dependencies**
- Depends on upstream xkeyboard rule string IDs from `rules/base.xml` and `rules/base.extras.xml`.
- Consumed through gettext in desktop/system keyboard selection UIs.

**Integration role**
- Provides localized names for:
  - Keyboard hardware models.
  - National/variant layouts.
  - Advanced behavior options (layout switching, modifier remapping, Compose, keypad/currency/non-breaking-space behavior).

**Risks / quality flags visible in this snapshot**
- Some untranslated entries remain empty (e.g., `Indic IPA (IIPA)`, `मराठी इन्स्क्रिप्ट`, `ⲕⲏⲙⲉ`).
- Several likely semantic mismatches/typos:
  - `Truly Ergonomic ... Model 229` translated as `modello 227`.
  - `Kabylian (azerty layout, no dead keys)` translated as `Rumena ...`.
  - `Spanish (Macintosh)` translated as `Inglese (Macintosh )`.
  - Minor truncation/punctuation issues in some strings (missing `)` in a few Arabic option translations).
- Inconsistencies can surface directly in keyboard settings UIs.

**Study notes**
- Prioritize QA on entries with empty `msgstr`, obvious model-number mismatches, and option text with broken punctuation.
- Run gettext checks and compare against current POT to detect drift and stale translations.

---

## `sources/input/xkeyboard-config/po/ja.po`

**Purpose**
- Japanese localization catalog for `xkeyboard-config` keyboard model/layout/option labels.

**Important symbols/configuration**
- Header indicates an older catalog baseline: `Project-Id-Version: 2.7.99`, `POT-Creation-Date: 2013-01-15`, `Language: ja`, `Plural-Forms: nplurals=1; plural=0`.
- Source references are older generated headers (`../rules/base.xml.in.h`, `../rules/base.extras.xml.in.h`) rather than direct XML line refs.
- Includes many `#, fuzzy` entries and some empty translations.

**Dependencies**
- Depends on gettext and on the generated xkeyboard string templates from `base.xml(.in.h)` / `base.extras.xml(.in.h)`.

**Integration role**
- Supplies Japanese labels for keyboard models, locales, and advanced XKB option groups used by keyboard configuration tools.

**Risks / quality flags visible in this snapshot**
- Multiple unfinished/problematic entries:
  - Fuzzy or incorrect mapping examples (e.g., `msgid "by"` has unrelated `msgstr` content).
  - Empty translations (e.g., `Indian`, several Berber/Saisiyat/Avatime-related labels).
- Some terminology appears inconsistent or awkward in Japanese UI context (mixed transliteration/style, partially untranslated English phrases).
- Catalog age (2013) suggests likely divergence from modern xkeyboard rule sets and missing newer strings.

**Study notes**
- First-pass cleanup should target: all `fuzzy` entries, empty `msgstr`, and obvious accidental strings.
- Then rebase with `msgmerge` against current POT to recover new/changed keys and reduce stale terminology.

