# Research: sources/desktop/plasma-desktop/po/ast/plasma_toolbox_org.kde.paneltoolbox.po

Source group: `group-011945-9d06a44abb96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-desktop/po/ast/plasma_shell_org.kde.plasma.desktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ast/plasma_shell_org.kde.plasma.desktop.po)
- **Purpose**: Asturian localization catalog for the main Plasma desktop shell QML surfaces (activities UI, applet errors/config, panel settings, widget explorer, lock screen, desktop edit mode).
- **Important symbols/configuration**: Standard GNU gettext/KDE PO header fields (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: ast`, `Plural-Forms: nplurals=2; plural=n != 1;`), many `msgctxt`-scoped UI strings, pluralized entries (`msgid_plural`), and `#, fuzzy` flags.
- **Dependencies**: KDE i18n pipeline (gettext + `kde-format` extraction), QML source string IDs/contexts under `contents/.../*.qml`, runtime locale loading in Plasma shell.
- **Integration role**: Supplies translated UI text and accessibility labels/tooltips for core desktop interactions; missing translations fall back to source language strings.
- **Risks**: Very high untranslated volume (`msgstr ""`), several fuzzy entries, and stale translation revision date relative to POT date indicate likely partial localization and QA debt; accessibility-facing strings (whatsthis/tooltips/accessible labels) being untranslated can reduce UX quality for Asturian users.
- **Study notes**: Prioritize completion of high-frequency/critical paths first (panel config, lockscreen actions, widget explorer controls), then clear fuzzy flags with source verification; pay attention to context collisions (`Top/Left/Right/Bottom` appear in multiple contexts).

### [sources/desktop/plasma-desktop/po/ast/plasma_toolbox_org.kde.paneltoolbox.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ast/plasma_toolbox_org.kde.paneltoolbox.po)
- **Purpose**: Small Asturian catalog for panel toolbox UI text.
- **Important symbols/configuration**: Same gettext header pattern; contains two strings from `contents/ui/main.qml` with accessibility-focused contexts (`accessible name`, `accessible description`).
- **Dependencies**: Panel toolbox QML module and KDE translation loader.
- **Integration role**: Localizes “Configure Panel…” entry and its accessible description in panel toolbox.
- **Risks**: Both entries currently untranslated, directly impacting accessibility text and consistency in panel-edit workflows.
- **Study notes**: Low-volume, high-impact file; easy win for localization completeness and a11y parity.

### [sources/desktop/plasma-desktop/po/ast/plasmaactivitymanager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ast/plasmaactivitymanager.po)
- **Purpose**: Asturian translations for Plasma Activity Manager backend/status text (activity recency grouping and activity-switch actions).
- **Important symbols/configuration**: Header includes `Plural-Forms: nplurals=2; plural=n != 1;`; plural-sensitive time phrases use `msgid_plural` with `%1` substitution and explicit contexts like `"amount in months/days/hours/minutes"`.
- **Dependencies**: C++ sources (`sortedactivitiesmodel.cpp`, `switcherbackend.cpp`), KDE i18n formatting and plural rules at runtime.
- **Integration role**: Provides user-facing recency labels and action names in activity switchers/models.
- **Risks**: All shown entries untranslated; plural/time-expression strings are linguistically sensitive and error-prone if translated without validating plural forms and placeholder ordering.
- **Study notes**: Validate `%1` handling and Asturian grammar across singular/plural branches; verify consistency among “a day/hour/minute ago” variants to avoid mixed style in activity timelines.

