# Research: sources/desktop/systemsettings/po/ru/systemsettings.po

Source group: `group-017625-b60dee9d4b6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### File: `sources/desktop/systemsettings/po/ru/systemsettings.po`

- **Purpose:** Russian GNU gettext catalog for KDE `systemsettings`/`Info Center` UI strings, mapping `msgid` source text to `msgstr` Russian translations used at runtime.
- **Important symbols/config:**
  - Header metadata: `Project-Id-Version`, `POT-Creation-Date: 2026-04-25`, `PO-Revision-Date: 2026-01-29`, translator/team fields.
  - Locale/plural logic: `Language: ru`, `Plural-Forms: nplurals=4; ...` (critical for correct Russian plural selection).
  - KDE-specific flags: `#, kde-format`, `msgctxt` usage, accelerator marker `&`, markup hint `X-Text-Markup: kde4`.
  - Obsolete history entries prefixed with `#~` retained for translator context but not active in build output.
- **Dependencies:** Depends on gettext/KDE i18n toolchain and source string extraction from referenced code paths (`app/*.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`, `.ui` files). Placeholder tokens like `%1` must match source formatting rules.
- **Integration role:** Provides localized UI text for module launch dialogs, navigation, search/no-results states, apply/discard flows, and app metadata; loaded by KDE translation runtime based on `ru` locale.
- **Risks/quality concerns:**
  - Source/translation drift likely (`POT` newer than `PO` revision date), so some new/changed upstream strings may be untranslated or fuzzy elsewhere.
  - Placeholder or markup mismatch (`%1`, accelerators, context) can cause runtime formatting/UI issues.
  - Terminology consistency risk across “System Settings” vs “Info Center” strings if updated independently.
- **Study notes:** Focus review on pluralized/parameterized strings, `msgctxt`-sensitive duplicates, and strings tied to critical actions (“Apply”, unsaved changes, bug report). Obsolete `#~` blocks are useful for migration history but should not be treated as active coverage.

