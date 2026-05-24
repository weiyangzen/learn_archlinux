# Research: sources/desktop/powerdevil/po/kn/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013280-20b4d502f121`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/kn/plasma_applet_org.kde.plasma.battery.po`

- **Purpose**: Kannada (`kn`) localization catalog for the Plasma battery/power applet UI (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`).
- **Important symbols/configuration**:
  - PO header metadata: `POT-Creation-Date: 2026-05-22`, but very old `PO-Revision-Date: 2010-01-05`.
  - Uses gettext primitives: `msgid`, `msgstr`, `msgctxt`, plural forms (`msgid_plural`, `msgstr[0/1]`), and `#, fuzzy`.
  - Many current entries are empty `msgstr ""`; many legacy entries are marked obsolete with `#~`.
  - Locale rule: `Plural-Forms: nplurals=2; plural=n != 1;`.
- **Dependencies**:
  - KDE i18n/gettext tooling and runtime loading of compiled `.mo`/catalog data.
  - Source string keys are tied to QML files/line refs shown in comments.
- **Integration role**:
  - Provides translated UI text for battery state, charging/health, sleep/screen-lock inhibition, and power profile controls in Plasma PowerDevil applet.
  - Accessibility and regulatory-facing strings are present (e.g., explicit energy-consumption warning text).
- **Risks**:
  - High staleness risk: decade-old revision date vs 2026 template date.
  - Large untranslated surface and fuzzy markers can cause English fallback/inconsistent UX.
  - Placeholder/context-sensitive strings (`%1`, context-specific messages) are error-prone if mistranslated.
- **Study notes**:
  - Prioritize reviewing untranslated/fuzzy entries in active sections (`InhibitionItem`, `PowerProfileItem`, `main.qml`).
  - Validate placeholder preservation and context-specific phrasing.
  - Compare obsolete `#~` history only as reference; do not revive blindly.

## `sources/desktop/powerdevil/po/kn/plasma_runner_powerdevil.po`

- **Purpose**: Kannada localization for the PowerDevil KRunner plugin text (`PowerDevilRunner.cpp`) covering suspend/hibernate and brightness command keywords/actions.
- **Important symbols/configuration**:
  - Header shows `POT-Creation-Date: 2025-11-17` with old `PO-Revision-Date: 2009-01-07`.
  - Keyword strings use `msgctxt` notes indicating command semantics and formatting constraints (e.g., should end with space, placeholder position).
  - Includes command/action phrases (`"screen brightness <percent value>"`, `"dim screen"`, `"Set Brightness to %1%"`) and suspend mode labels.
  - Contains fuzzy and obsolete (`#~`) historical commands (older power profile/governor/scheme terms).
- **Dependencies**:
  - KRunner matching logic depends on localized keywords being precise and syntax-safe.
  - KDE i18n/gettext catalog consumption at runtime.
- **Integration role**:
  - Directly affects discoverability and execution of power commands from KRunner in Kannada.
  - Bridges localized search terms to runner actions (sleep/hibernate/hybrid/brightness).
- **Risks**:
  - Incomplete translations for keywords can break or reduce command matching quality.
  - Formatting-sensitive entries (trailing space, `%1` placeholder, `<...>` placeholder placement) are fragile.
  - Obsolete command strings may confuse maintenance if mistaken for active behavior.
- **Study notes**:
  - Verify active keyword coverage first, especially entries with parser constraints.
  - Test localized trigger phrases in KRunner behavior after translation updates.
  - Keep deprecated `#~` terms separated from active catalog decisions.

