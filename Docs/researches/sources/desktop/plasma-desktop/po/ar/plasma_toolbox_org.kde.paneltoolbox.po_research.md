# Research: sources/desktop/plasma-desktop/po/ar/plasma_toolbox_org.kde.paneltoolbox.po

Source group: `group-011942-eed3b6f8f254`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/ar/plasma_shell_org.kde.plasma.desktop.po`

- **Purpose**: Arabic localization catalog for `plasma_shell_org.kde.plasma.desktop` (Plasma shell UI), covering activity manager, widget explorer, panel configuration, lock screen, and edit mode strings.
- **Important symbols/configuration**:
  - PO header defines `Language: ar`, UTF-8, and Arabic plural rule: `nplurals=6`.
  - Rich use of `msgctxt` to disambiguate identical English strings by UI role (`@action:button`, `@info:tooltip`, accessibility labels, etc.).
  - Source mapping spans many QML files (for example `contents/configuration/PanelConfiguration.qml`, `contents/lockscreen/*.qml`), indicating wide UI coverage.
  - Contains active entries plus many obsolete entries prefixed with `#~` (historical strings kept for translator context).
- **Dependencies**:
  - GNU gettext PO pipeline and KDE i18n tooling (`kde-format`, Lokalize metadata).
  - Runtime consumers are Plasma QML components and C++ i18n calls that reference matching `msgid`/`msgctxt`.
- **Integration role**:
  - Supplies end-user Arabic text for core desktop shell interactions, including accessibility text and pluralized status messages.
  - Directly affects usability/clarity of panel editing, widget management, and lockscreen flows for Arabic locale users.
- **Risks**:
  - Terminology inconsistency is visible in places (for example mixed wording for widgets/applets/panel terms), which can reduce UX consistency.
  - Several translations appear linguistically awkward/possibly typo-prone; without source QA, risk of UI confusion.
  - Obsolete blocks can hide drift between old and current UX concepts if translators reuse outdated phrasing.
- **Study notes**:
  - High-value QA targets: pluralized uninstall/remove-instance messages and accessibility-only strings.
  - Compare repeated concepts across files (`Panel`, `Widget`, `Unlock`) for glossary consistency.
  - Review lockscreen/security-adjacent strings carefully since misunderstandings there are user-impactful.

## `sources/desktop/plasma-desktop/po/ar/plasma_toolbox_org.kde.paneltoolbox.po`

- **Purpose**: Arabic localization for panel toolbox UI (`plasma_toolbox_org.kde.paneltoolbox`), currently a very small catalog.
- **Important symbols/configuration**:
  - Standard Arabic PO header with `nplurals=6`.
  - Two key strings from `contents/ui/main.qml`: accessible name and description for opening panel configuration.
- **Dependencies**:
  - Same KDE gettext/Lokalize pipeline as other Plasma PO files.
  - Bound to panel toolbox QML component string lookups.
- **Integration role**:
  - Accessibility-facing text for panel configuration entry point; small scope but important for screen-reader clarity.
- **Risks**:
  - Minimal catalog means any wording issue has outsized effect on a critical action (“Configure Panel…”).
  - Uses `"..."` instead of typographic ellipsis in translation, which may create style inconsistency with other catalogs.
- **Study notes**:
  - Cross-check terminology with main shell PO (`اضبط اللوحة`) to keep panel-related wording uniform.
  - Verify accessible description phrasing remains action-oriented and concise in Arabic.

## `sources/desktop/plasma-desktop/po/ar/plasmaactivitymanager.po`

- **Purpose**: Arabic localization for `plasmaactivitymanager` backend/user-visible activity recency and activity-switching strings.
- **Important symbols/configuration**:
  - Older PO metadata (`PO-Revision-Date: 2017-02-10`) versus newer template creation date (`2025-11-17`), suggesting potential staleness.
  - Core strings come from C++ sources (`sortedactivitiesmodel.cpp`, `switcherbackend.cpp`).
  - Heavy plural handling for time units (months/days/hours/minutes) using Arabic six-form plural rules.
- **Dependencies**:
  - KDE i18n for C++ (`i18n`, plural forms).
  - Activity manager models/backend that generate relative-time labels and action names.
- **Integration role**:
  - Provides localized “last used” recency labels and activity switcher action titles used in activity UI/workflows.
- **Risks**:
  - Age mismatch between translation revision and POT date suggests untranslated or outdated strings may exist outside this excerpt.
  - Relative-time language correctness is sensitive; plural edge cases (`0`, `2`, `3-10`, `11+`) must remain exact.
- **Study notes**:
  - Prioritize regression checks on plural branches and consistency of tense/style across all “Used … ago” variants.
  - Audit for missing/fuzzy entries in the full file, given likely maintenance gap since 2017.

