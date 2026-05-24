# Research: sources/desktop/systemsettings/po/sr@ijekavian/systemsettings.po

Source group: `group-017635-a17f030cd396`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/systemsettings/po/sr@ijekavian/systemsettings.po`

**Purpose**
- Serbian Ijekavian (`sr@ijekavian`) localization catalog for KDE System Settings / Info Center UI strings.
- Maps source `msgid` entries (from C++/QML/runtime text) to translated `msgstr` values.

**Important Symbols / Configuration**
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2017-10-30` (translation content is much older than template date).
  - `Language: sr@ijekavian`
  - `Plural-Forms: nplurals=4; ...` (Serbian plural logic; critical for `%1 item(s)`-type strings).
- KDE/Gettext-specific markers:
  - `#, kde-format` indicates KDE i18n formatting/parsing rules.
  - `msgctxt` disambiguates identical source strings by UI meaning.
  - Some entries are marked `#, fuzzy` (tentative/outdated translations).
  - Obsolete strings retained as commented `#~ msgid`/`#~ msgstr` history.

**Dependencies**
- Consumed by KDE i18n toolchain (gettext `.po` workflow + KDE localization runtime).
- Tied to source callsites referenced in comments (`app/main.cpp`, `ModuleView.cpp`, QML files, runner, etc.).
- Relies on placeholder and grammar handling (`%1`, Serbian grammatical adaptation like `|/|` forms).

**Integration Role**
- Provides runtime UI language for Serbian Ijekavian users in System Settings and related runner/info-center surfaces.
- Impacts core UX text: app identity, module actions, unsaved-changes prompts, search-empty states, sidebar labels, bug-report action.

**Risks / Quality Concerns**
- Version skew risk: template updated in 2026 but translations last revised in 2017; likely missing or stale strings.
- Multiple untranslated `msgstr ""` entries visible (English fallback likely at runtime).
- `fuzzy` entries may be semantically outdated after source text changes.
- High sensitivity around placeholders and grammar transforms; incorrect handling can break meaning or runtime formatting.

**Study Notes**
- Prioritize audit of:
  - empty translations,
  - `fuzzy` entries,
  - strings recently changed in source (notably Info Center/System Information wording).
- Validate plural behavior and placeholder substitutions with Serbian QA.
- Obsolete block (`#~`) is useful for migration context but not active at runtime.

