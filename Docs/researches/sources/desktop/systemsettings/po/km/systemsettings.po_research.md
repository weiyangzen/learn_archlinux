# Research: sources/desktop/systemsettings/po/km/systemsettings.po

Source group: `group-017599-4423cd551e10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/systemsettings/po/km/systemsettings.po`

- **Purpose**
  - Khmer (`km`) localization catalog for KDE System Settings / Info Center UI text.
  - Maps English source strings (`msgid`) to Khmer translations (`msgstr`) for app, QML pages, runner text, and dialogs.

- **Important symbols / configuration**
  - PO header metadata:
    - `Project-Id-Version: systemsettings`
    - `POT-Creation-Date: 2026-04-25`
    - `PO-Revision-Date: 2009-12-22` (very old compared to POT)
    - `Language: km`
    - `Plural-Forms: nplurals=1; plural=0;` (Khmer single plural form rule)
  - Context usage via `msgctxt` (disambiguates identical strings in different UI contexts).
  - `#, kde-format` indicates KDE i18n formatting expectations.
  - `#, fuzzy` marks uncertain/outdated translations needing review.
  - `#~` entries are obsolete/deleted source strings retained for translator history.

- **Dependencies**
  - Consumed by KDE i18n/gettext tooling at build/runtime.
  - Tied to source references in comments (e.g., `app/main.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`).
  - Depends on stable placeholder semantics (e.g., `%1`) and context keys matching source.

- **Integration role**
  - Provides Khmer UI strings across:
    - App identity and descriptions (“System Settings”, “Info Center”)
    - Settings workflow prompts (apply/discard/reset)
    - Navigation/search labels in QML views
    - KRunner/System Settings runner descriptions
  - Acts as locale-specific resource loaded when user language is Khmer.

- **Risks**
  - Large freshness gap: 2009 revision date vs 2026 template date implies likely incomplete coverage.
  - Multiple untranslated current strings (`msgstr ""`) reduce Khmer UX quality.
  - `fuzzy` translations may be semantically stale after source text changes.
  - Placeholder safety risk if `%1` handling diverges in edited translations.
  - Legacy obsolete (`#~`) content can distract maintenance if not periodically pruned.

- **Study notes**
  - Prioritize audit of empty + fuzzy entries for current active strings.
  - Verify terminology consistency between “System Settings” and “Info Center” branding in Khmer.
  - Check context-sensitive strings (`msgctxt`) first; wrong context often causes subtle UI mistranslations.
  - Confirm plural handling remains correct for Khmer (`nplurals=1`) in any newly added pluralized messages.

