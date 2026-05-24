# Research: sources/desktop/plasma-desktop/po/ta/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012327-86e00561e249`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/ta/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Tamil localization for the Plasma keyboard layout applet config UI.
- **Important symbols/config:** `msgctxt` used heavily for UI disambiguation (`@title`, `@label`, `@action`); includes short placeholder constraint (`"No flag available"`).
- **Dependencies:** Strings map to `qml/config.qml` and `qml/configGeneral.qml`; standard GNU gettext PO metadata and plural rule `nplurals=2`.
- **Integration role:** Provides Tamil text for keyboard layout display-style and layout-config actions in Plasma panel widget settings.
- **Risks:** Obsolete `#~` entries indicate UI evolution; if source removed/renamed contexts again, stale translations can accumulate.
- **Study notes:** Small file, mostly configuration labels; good anchor for understanding KDE context-tag conventions.

## `sources/desktop/plasma-desktop/po/ta/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Tamil localization for the Kicker application launcher applet (menu/dashboard representation).
- **Important symbols/config:** Extensive config vocabulary (favorites, categories, sorting, search expansion, dark-mode preference); accessibility-specific contexts for badges/tooltips.
- **Dependencies:** `code/tools.js`, multiple QML views/delegates (`ConfigGeneral.qml`, `DashboardRepresentation.qml`, `MenuRepresentation.qml`).
- **Integration role:** Localizes both runtime menu actions and settings panel options for launcher behavior/appearance.
- **Risks:** One untranslated entry appears present: `msgid "Reset to default icon"` has empty `msgstr`; may surface English in Tamil UI.
- **Study notes:** Strong overlap with Kickoff terminology; useful for consistency checks across launchers.

## `sources/desktop/plasma-desktop/po/ta/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Tamil localization for Kickoff launcher (full-screen/sidebar launcher variant).
- **Important symbols/config:** Rich settings coverage: icon/menu label management, sidebar position, favorites/app display mode, power/session button grouping, search plugins.
- **Dependencies:** `code/tools.js` and many QML components (`ConfigGeneral.qml`, delegates, header/footer, leave buttons, places page).
- **Integration role:** Drives Tamil text for both launcher operation and customization UI.
- **Risks:** `POT-Creation-Date` (2026-05-20) is newer than `PO-Revision-Date` (2026-04-12), so recently added strings may be missing outside shown excerpt.
- **Study notes:** Includes many accessibility strings; should be reviewed whenever UI logic changes in list/grid delegates.

## `sources/desktop/plasma-desktop/po/ta/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Tamil localization for input method panel applet.
- **Important symbols/config:** Appearance options (IM list orientation, custom font, panel icon sizing), context menu actions (show/hide, configure, reload, exit IM).
- **Dependencies:** `qml/ConfigAppearance.qml`, `ActionMenu.qml`, `ContextMenu.qml`, `main.qml`.
- **Integration role:** Supplies text for IME control surface and configuration in Plasma panel.
- **Risks:** Older removed emoji/search-related `#~` strings suggest past feature scope changes; potential for semantic drift in reused terms.
- **Study notes:** Good reference for translator handling of technical IME terms and font-selection UI.

## `sources/desktop/plasma-desktop/po/ta/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Tamil localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Layout modes, text display modes (activity vs desktop name/number), wrap navigation, current-selection behavior.
- **Dependencies:** `qml/configGeneral.qml`, `qml/main.qml`; pluralized tooltip strings for window counts.
- **Integration role:** Localizes pager config and runtime tooltips/context menu actions (add/remove desktop, configure activities).
- **Risks:** Minor apparent typo in translation (`"uசாளரங்களின்..."`) may show malformed Tamil text.
- **Study notes:** Contains both activity and virtual-desktop wording; important for consistency with other activity-related PO files.

## `sources/desktop/plasma-desktop/po/ta/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Tamil localization for the “Show Activity Manager” applet.
- **Important symbols/config:** Appearance toggles for icon mode (current vs generic) and title visibility; tooltip/action strings.
- **Dependencies:** `qml/ConfigAppearance.qml`, `qml/main.qml`.
- **Integration role:** Provides minimal but critical text for activity manager launcher widget.
- **Risks:** Small file; any new UI additions can easily remain untranslated if not monitored.
- **Study notes:** Clean, focused terminology for activity concepts; good baseline glossary source.

## `sources/desktop/plasma-desktop/po/ta/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Tamil localization for show-desktop/minimize-all applet behavior.
- **Important symbols/config:** Distinguishes two modes: minimize/restore all vs “peek at desktop”; includes accessible indicator label.
- **Dependencies:** `main.qml`, `MinimizeAllController.qml`, `PeekController.qml`.
- **Integration role:** Localizes tooltips/actions for quick desktop reveal workflows.
- **Risks:** Semantics between “peek” and “minimize all” are subtle; mistranslation can mislead users on temporary vs persistent behavior.
- **Study notes:** Useful for studying verb choices in action toggles (`Start/Stop`, `Restore/Minimize`).

## `sources/desktop/plasma-desktop/po/ta/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Tamil localization for Plasma Task Manager (one of the most complex applets here).
- **Important symbols/config:** Broad coverage: grouping/sorting policies, hover previews, audio controls, activity/desktop filtering, scroll/middle-click behavior, window management context menu.
- **Dependencies:** C++ backend (`backend.cpp`) plus many QML modules (`ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`).
- **Integration role:** Provides text across backend-generated dynamic labels and deep interactive UI configuration.
- **Risks:** High churn surface; many options and contexts increase risk of inconsistent terminology. Obsolete entries show ongoing behavior refactors.
- **Study notes:** Key file for cross-component consistency (activities, desktops, pinning, media actions). Prioritize regression checks here during i18n updates.

## `sources/desktop/plasma-desktop/po/ta/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Tamil localization for Trash applet status/menu.
- **Important symbols/config:** Core status strings (`Emptying…`, singular/plural item counts, `Empty`), context menu actions (`Open`, `Empty`, settings).
- **Dependencies:** `main.qml`; plural handling for item count.
- **Integration role:** User-facing trash state/action text in panel widget.
- **Risks:** `PO-Revision-Date` predates POT by months; new strings since 2025-11-27 may be untranslated.
- **Study notes:** Simple file; good candidate for quick completeness audits.

## `sources/desktop/plasma-desktop/po/ta/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Tamil localization for Window List applet and its filters/sorting controls.
- **Important symbols/config:** Active-app display mode, hover-open delay in ms, window filtering by desktop/activity/screen/minimized, sorting strategies.
- **Dependencies:** `ConfigGeneral.qml`, `main.qml`.
- **Integration role:** Localizes compact window switcher/list behavior configuration.
- **Risks:** Typo in one translation (`"சேயல்பாட்டிற்கேற்ப"` likely misspelling) may reduce polish.
- **Study notes:** Useful for comparing filter/sort language with Task Manager equivalents.

## `sources/desktop/plasma-desktop/po/ta/plasma_runner_kwin.po`
- **Purpose:** Tamil localization for KRunner plugin that opens KWin debug console.
- **Important symbols/config:** Two key strings from `kwin-runner.cpp`: command label and description.
- **Dependencies:** C++ runner plugin (`kwin-runner.cpp`), KRunner/Plasma runner infrastructure.
- **Integration role:** Exposes localized command/action in runner query results.
- **Risks:** Description string has empty `msgstr`; Tamil users may see English for explanatory text.
- **Study notes:** `PO-Revision-Date` is very old (2022) vs POT 2025, suggesting this file likely needs full refresh.

## `sources/desktop/plasma-desktop/po/ta/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Large Tamil localization file for Plasma shell desktop UI, panel/desktop edit mode, widget explorer, lock screen, and configuration dialogs.
- **Important symbols/config:** High-density contexts for accessibility, panel geometry/visibility/opacity/floating, widget management, activity manager, lockscreen controls, and configuration workflows.
- **Dependencies:** Many QML paths under `contents/` (activitymanager, applet, configuration, explorer, lockscreen, views).
- **Integration role:** Central Tamil text layer for shell-level UX; impacts many primary interaction surfaces.
- **Risks:** Large scope means high regression risk from upstream UI churn; heavy reliance on context makes msgctxt mismatches costly.
- **Study notes:** Primary glossary source for Plasma shell Tamil terminology; should be the first target for consistency linting.

## `sources/desktop/plasma-desktop/po/ta/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Tamil localization for panel toolbox entry point.
- **Important symbols/config:** Accessible name/description for “Configure Panel…” action.
- **Dependencies:** `contents/ui/main.qml`.
- **Integration role:** Localizes a key affordance that opens panel configuration UI.
- **Risks:** Very small file; missing entries would directly hurt discoverability/accessibility.
- **Study notes:** Accessibility wording is explicit and action-oriented; good microcopy reference.

## `sources/desktop/plasma-desktop/po/ta/plasmaactivitymanager.po`
- **Purpose:** Tamil localization for activity manager backend strings (relative last-used times, activity switching actions).
- **Important symbols/config:** Pluralized temporal strings (`months/days/hours/minutes ago`) from `sortedactivitiesmodel.cpp`; switch commands from `switcherbackend.cpp`.
- **Dependencies:** C++ backend components (`sortedactivitiesmodel.cpp`, `switcherbackend.cpp`).
- **Integration role:** Feeds activity-related recency labels and switcher action text likely consumed by UI layers.
- **Risks:** Very old PO revision (2021) against newer POT (2025) indicates probable untranslated additions not shown.
- **Study notes:** Important for time-phrase correctness and plural accuracy; good target for modernization pass.

