# Research: sources/desktop/plasma-desktop/po/ug/plasma_shell_org.kde.plasma.desktop.po

Source group: `group-012356-beb93df5fb7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/plasma-desktop/po/ug/plasma_shell_org.kde.plasma.desktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ug/plasma_shell_org.kde.plasma.desktop.po)

- **Purpose:** Uyghur (`ug`) localization catalog for `plasma_shell_org` UI text used across Plasma Desktop QML surfaces (activity manager, widget explorer, panel settings, lock screen, desktop edit mode).
- **Important symbols/configuration:** Standard GNU gettext PO header fields are present (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language`, `X-Generator`). `Plural-Forms: nplurals=1; plural=0;` is critical for Uyghur plural handling. Extensive `msgctxt` usage disambiguates identical source strings by UI role/accessibility context.
- **Dependencies:** Depends on KDE i18n/gettext toolchain and source message extraction from QML files (e.g., `contents/configuration/PanelConfiguration.qml`, `contents/lockscreen/*.qml`). Runtime integration relies on Plasma/KF localization lookup by domain/context.
- **Integration role:** This file is the locale-specific binding layer between upstream English msgids and rendered Uyghur UI in Plasma Shell components, including accessibility labels/tooltips and configuration dialogs.
- **Risks/quality flags:** At least two untranslated entries have empty `msgstr` (`"Margins Separator"`, opacity-style tooltip), so fallback English may appear. One entry is marked `#, fuzzy` (`"New!"`), indicating potentially unverified translation. Obsolete `#~` entries remain, which are normal history but can add maintenance noise.
- **Study notes:** Validate with `msgfmt --check` and translation QA for context-sensitive terms (panel/layout/edit-mode actions). Prioritize filling empty `msgstr` and clearing fuzzy status after review against current UI behavior.

