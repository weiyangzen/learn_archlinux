# Research: sources/desktop/systemsettings/po/oc/systemsettings.po

Source group: `group-017616-2619fa2ae0d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/systemsettings/po/oc/systemsettings.po`

**Purpose**
- Occitan (`oc`) gettext translation catalog for KDE System Settings / Info Center UI strings.
- Maps source `msgid` strings (from C++/QML/UI files) to localized `msgstr` values used at runtime.

**Important symbols / configuration**
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25 00:47+0000` (template is recent)
  - `PO-Revision-Date: 2008-08-06` (translation content is very old)
  - `Language: oc`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Translator identity fields use KDE conventions via context keys:
  - `msgctxt "NAME OF TRANSLATORS"`
  - `msgctxt "EMAIL OF TRANSLATORS"`
- Many entries are empty (`msgstr ""`) and several are marked `#, fuzzy`, signaling uncertain/outdated mappings.
- Includes obsolete entries prefixed with `#~`, retained for history and not active in current runtime catalogs.

**Dependencies**
- GNU gettext PO tooling and KDE i18n extraction/merge pipeline.
- Source string producers referenced in comments, e.g.:
  - `app/main.cpp`, `app/ModuleView.cpp`, `app/SettingsBase.cpp`
  - `app/qml/*.qml`
  - `runner/systemsettingsrunner.cpp`
- `kde-format` flags indicate KDE formatting expectations for placeholders and context.

**Integration role**
- Loaded by KDE localization infrastructure when locale is Occitan.
- Affects visible UI text in System Settings and Info Center, including action labels, warnings, search/runner descriptions, and navigation text.
- Context-specific translations (`msgctxt`) help disambiguate identical English strings across UI surfaces.

**Risks**
- Large untranslated surface: many English strings will fall back to source language, creating mixed-language UI.
- Very old revision date vs recent POT date implies translation drift and missing coverage for modern features.
- `fuzzy` entries may be semantically wrong if accepted without review.
- Placeholder-bearing strings (e.g., `%1`) require strict preservation to avoid runtime formatting issues.

**Study notes**
- Prioritize completion/review of high-visibility and high-risk strings:
  - Unsaved-changes prompt, apply/reset actions, navigation buttons, module launch messages.
- Audit fuzzy + empty entries first; then prune/refresh obsolete `#~` history as part of maintenance.
- Validate plural behavior against Occitan grammar and test runtime rendering in both System Settings and KRunner integration paths.

