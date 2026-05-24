# Research: sources/desktop/plasma-workspace/po/is/plasmashellprivateplugin.po

Source group: `group-012854-fe4c0b3aeea9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/is/plasmashell.po`
- **Purpose:** Icelandic (`is`) localization catalog for `plasmashell` user-facing UI text across desktop shell, OSD, panel, shell actions, startup errors, and user-feedback labels.
- **Important symbols/config:** PO header metadata (`POT-Creation-Date: 2026-05-19`, plural rule `nplurals=2; plural=n != 1`), extensive `msgctxt` usage, and KUIT markup in one critical confirmation dialog (`<nl/>`, `<icode>ShowDesktopPreviewBanner</icode>`, `<filename>kdeglobals</filename>`).
- **Dependencies:** Strings are sourced from multiple C++/QML units (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, `qml/OsdItem.qml`, etc.) and require KDE i18n/gettext runtime handling.
- **Integration role:** Provides localized text for core shell workflows: edit mode, preview banner controls, crash/OpenGL startup errors, OSD state notifications, and panel configuration actions.
- **Risks:** Placeholder/markup fidelity is high-impact (`%1`, `%2`, KUIT tags); mistranslation can break semantics. Hardcoded preview-version strings (6.0 Dev/Alpha/Beta/RC) may age quickly but are source-driven.
- **Study notes:** Obsolete (`#~`) entries show removed functionality history; useful for tracing feature churn (activity controls/test-mode CLI text).

### `sources/desktop/plasma-workspace/po/is/plasmashellprivateplugin.po`
- **Purpose:** Icelandic localization for `plasmashellprivateplugin` internals: battery/calendar UI, widget explorer, session settings labels, and timezone selector.
- **Important symbols/config:** Pluralized calendar event count (`msgid_plural`), kcfg-derived setting strings (`kscreenlockersettings.kcfg`), and many categorized widget labels (`applet category` contexts).
- **Dependencies:** Mixed C++ and QML sources (`batterycontrol`, `calendar/qml`, `shellprivate/widgetexplorer.cpp`, `timezoneselector/TimezoneSelector.qml`) plus KDE config schema (`.kcfg`).
- **Integration role:** Supplies text for embedded shell components not exposed as separate apps, especially widget discovery/install UX and calendar/timezone interactions.
- **Risks:** Many formatted placeholders and compatibility warnings (`%1`, `%2`) are easy to damage if ordering changes. UI action labels with ellipsis and short tooltips are sensitive to consistency.
- **Study notes:** This file is a good map of private-shell feature surface; category/filter strings indicate how widget explorer taxonomy is presented to users.

### `sources/desktop/plasma-workspace/po/is/plasmawindowed.po`
- **Purpose:** Icelandic localization for `plasmawindowed` (running plasmoids in standalone windows).
- **Important symbols/config:** CLI/help strings from `main.cpp` and `plasmawindowedcorona.cpp`, including debugger flag, shell plugin forcing, applet target, and passthrough arguments.
- **Dependencies:** Bound to `plasmawindowed` C++ entrypoints and window view (`plasmawindowedview.cpp`).
- **Integration role:** Localizes command-line and minimal runtime UI (e.g., window close action `%1`) for the windowed plasmoid runner.
- **Risks:** PO revision is older (`2024-04-16`) than POT creation (`2026-02-05`), suggesting potential untranslated newer strings outside this excerpt.
- **Study notes:** Small, focused catalog; primarily operational text rather than broad desktop UX.

### `sources/desktop/plasma-workspace/po/is/session-shortcuts-kded.po`
- **Purpose:** Icelandic localization for session-management shortcut daemon actions.
- **Important symbols/config:** Action labels for logout/shutdown/reboot with and without confirmation, plus “Show Logout Screen”.
- **Dependencies:** Single source focus (`main.cpp`) in the `session-shortcuts-kded` component.
- **Integration role:** Provides localized names for global/session shortcut actions exposed by KDE daemon infrastructure.
- **Risks:** Safety-critical wording clarity matters (“without confirmation” variants must remain unambiguous).
- **Study notes:** Compact catalog; good candidate for regression checks when session action semantics change.

### `sources/desktop/plasma-workspace/po/is/soliduiserver.po`
- **Purpose:** Icelandic localization for `soliduiserver` device-access prompt text.
- **Important symbols/config:** One active translatable string with `%1` device label and password prompt semantics.
- **Dependencies:** `soliduiserver.cpp` runtime path (likely hardware/storage access UI via Solid stack).
- **Integration role:** Localizes authentication prompt shown when protected devices/resources require a password.
- **Risks:** Minimal string set means each translation has high visibility; placeholder and security wording must stay precise.
- **Study notes:** Several obsolete strings indicate older interactive device-action UI was removed or refactored out of current flow.

