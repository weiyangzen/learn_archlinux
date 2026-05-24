# Research: sources/desktop/systemsettings/po/ne/systemsettings.po

Source group: `group-017612-837bff44dd2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/ne/systemsettings.po`

**Purpose**
- Nepali (`ne`) gettext catalog for KDE System Settings / Info Center UI strings.
- Maps English `msgid` text from C++/QML sources to Nepali `msgstr` translations.

**Important symbols and configuration**
- Header metadata shows domain and lifecycle:
  - `Project-Id-Version: systemsettings`
  - `Report-Msgid-Bugs-To: https://bugs.kde.org`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2007-10-31` (very old vs POT)
  - `Language: ne`
  - `Plural-Forms: nplurals=2; plural=n !=1`
- Uses KDE i18n markers:
  - `#, kde-format`
  - `msgctxt` for disambiguation (translator/email placeholders, UI context labels, button/action context).
- Contains active entries, `#, fuzzy` entries, and many obsolete historical entries prefixed with `#~`.

**Dependencies**
- Consumed by KDE localization toolchain (gettext + KDE i18n extraction/merge flow).
- Source references point to runtime UI callsites in:
  - `app/*.cpp` (CLI metadata, dialogs, module actions)
  - `app/qml/*.qml` (QML UI labels/buttons)
  - `runner/systemsettingsrunner.cpp` (KRunner integration text)

**Integration role**
- Provides user-visible Nepali text for System Settings and Info Center surfaces.
- Keeps translation alignment with upstream source keys across C++ and QML modules.
- Acts as a locale pack component; quality directly affects UX language consistency.

**Risks**
- Large untranslated surface (`msgstr ""` on many current strings) likely causes English fallback in Nepali UI.
- `fuzzy` markers indicate uncertain/outdated mappings that may be incorrect if shipped unreviewed.
- `PO-Revision-Date` (2007) vs recent POT date suggests catalog drift and potential semantic mismatch.
- Obsolete (`#~`) entries may add maintenance noise if not periodically pruned.

**Study notes**
- Prioritize auditing untranslated and fuzzy entries tied to high-visibility UI actions (`Apply`, navigation, menu labels, module launch text).
- Validate context-sensitive strings (`msgctxt`) before bulk translation to avoid wrong wording in action/button contexts.
- Regression-check pluralized strings and search-related runner text after updates.
- Compare with newer locale catalogs in sibling `po/` languages to accelerate consistent terminology.

