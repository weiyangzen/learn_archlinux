# Research: sources/desktop/plasma-desktop/po/km/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012139-9f6a950c2801`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/km/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Khmer localization for Plasma Desktop Containment / Folder View widget UI (desktop icons, location/filter/icon behavior, context actions, overlay/tooltips, folder model actions).
- **Important symbols/config:** High coverage of `msgctxt`-qualified strings from `ConfigLocation.qml`, `ConfigIcons.qml`, `ConfigFilter.qml`, `FolderView.qml`, `foldermodel.cpp`, `viewpropertiesmenu.cpp`; includes pluralized/status strings and many action labels.
- **Dependencies:** KDE i18n pipeline (`kde-format`, `kde-kuit-format`), QML UI layers, C++ folder plugin backend (`plugins/folder/*`), and PO header plural rule (`nplurals=1` for Khmer).
- **Integration role:** Supplies runtime translations for desktop containment menus, dialogs, and notifications; directly affects usability of desktop file operations and configuration in Khmer locale.
- **Risks:** Very old `PO-Revision-Date` (2012) vs `POT-Creation-Date` (2026) plus many `#, fuzzy` and empty `msgstr` entries imply partial/outdated translation; can cause mixed Khmer/English UI and semantic drift for newer options.
- **Study notes:** Prioritize unfuzzy/complete strings tied to destructive or stateful actions (`Empty Trash`, `Remove`, `Restore`, filtering/sorting semantics) and notification text (`Link Target Not Found`) to reduce UX and safety ambiguity.

### `sources/desktop/plasma-desktop/po/km/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Khmer localization for KIMPanel applet (input method panel) appearance/config/context menu.
- **Important symbols/config:** `ConfigAppearance.qml` options for IM list orientation, custom font, panel icon sizing; context menu actions (`Configure Input Method`, `Reload Config`, `Exit Input Method`).
- **Dependencies:** QML components for panel UI and font dialog; KDE translation context metadata.
- **Integration role:** Localizes control surface for IME interaction in panel, impacting multilingual input workflow.
- **Risks:** 2012 translation baseline with many empty/fuzzy entries; newer UI labels likely untranslated, especially appearance/font and placeholder strings.
- **Study notes:** Validate wording consistency around “Input method” and action verbs (show/hide/configure/exit), since these are frequent operational commands.

### `sources/desktop/plasma-desktop/po/km/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Khmer localization for Pager widget (virtual desktops/activities overview and switching).
- **Important symbols/config:** `configGeneral.qml` toggles (`Show window outlines`, `Show only current screen`, wrap navigation), layout modes, text display modes, and selection behavior for current activity/desktop.
- **Dependencies:** Pager QML runtime and virtual desktop/activity infrastructure; plural handling for tooltip window counts.
- **Integration role:** Translates configuration and tooltips used for workspace navigation and desktop/activity management.
- **Risks:** Old revision date and multiple fuzzy/untranslated new strings; ambiguity possible in “Activity” vs “Desktop” distinction and selection behavior text.
- **Study notes:** Review pluralized window tooltip strings and context-menu entries (`Add/Remove Virtual Desktop`, `Configure Activities…`) for precise terminology alignment.

### `sources/desktop/plasma-desktop/po/km/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Khmer localization for “Show Activity Manager” applet.
- **Important symbols/config:** Appearance config for icon mode (current activity vs generic icon) and title visibility; main tooltip strings and context action `&Configure Activities…`.
- **Dependencies:** QML applet UI and KDE Activities system.
- **Integration role:** Provides localized affordance to open/manage Activities from panel/desktop.
- **Risks:** Sparse file but still has fuzzy/empty modern strings; tooltip clarity is critical because this applet is mostly icon+tooltip driven.
- **Study notes:** Ensure consistent Khmer term for “Activity Manager” across this file and pager/task manager files.

### `sources/desktop/plasma-desktop/po/km/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Khmer localization for Show Desktop / Minimize All applet, including peek mode.
- **Important symbols/config:** `MinimizeAllController.qml` and `PeekController.qml` action and tooltip text pairs (`Minimize All Windows` vs `Restore Windows`, `Peek` vs `Stop Peeking`).
- **Dependencies:** QML controllers managing window state transitions.
- **Integration role:** Localizes high-frequency window-management actions exposed from panel.
- **Risks:** Most new strings are untranslated; incorrect or missing oppositional action labels can confuse toggled state behavior.
- **Study notes:** Verify action/tooltip pair symmetry to avoid mistranslation of inverse states.

### `sources/desktop/plasma-desktop/po/km/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Khmer localization for Task Manager applet (tasks, grouping/sorting, media controls, context menu, tooltips, places/recent files integration).
- **Important symbols/config:** Extensive config surfaces in `ConfigAppearance.qml` and `ConfigBehavior.qml`; contextual actions in `ContextMenu.qml`; task/tooltip semantics in `Task.qml` and `ToolTipInstance.qml`; backend recents/place labels in `backend.cpp`.
- **Dependencies:** QML UI, backend C++ (`backend.cpp`), virtual desktops, activities, media control integration, audio stream controls.
- **Integration role:** Core localization for one of Plasma’s most-used widgets; impacts task switching, window control, recents access, media interactions.
- **Risks:** Very broad untranslated surface (many empty `msgstr`), plus old revision date; high chance of mixed-language UX and misunderstood window-management actions (move/resize/fullscreen/grouping).
- **Study notes:** Triage by risk: destructive/window-state actions, grouping/sorting semantics, activity/desktop movement verbs, and audio mute/unmute controls. Keep terminology synchronized with pager/windowlist/showdesktop files.

### `sources/desktop/plasma-desktop/po/km/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Khmer localization for Trash widget status and context menu.
- **Important symbols/config:** Status texts (`Emptying…`, item count plural, `Empty`), actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** QML widget state updates and trash backend state/count reporting.
- **Integration role:** Localizes quick trash status/action UI in panel/desktop.
- **Risks:** Old Khmer catalog with new context-rich strings; potential ambiguity between noun/adjective/verb forms of “Empty”.
- **Study notes:** Confirm grammatical distinction for trash state vs action command, especially where identical English source words differ by context.

### `sources/desktop/plasma-desktop/po/km/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Khmer localization for Window List applet (open windows list and filtering/sorting behavior).
- **Important symbols/config:** `ConfigGeneral.qml` options for active app display mode, hover-open delay, filtering by desktop/activity/screen/minimized state, sorting strategies.
- **Dependencies:** QML list model of windows and panel orientation/placement logic.
- **Integration role:** Translates list-style alternative to task manager for window switching and discovery.
- **Risks:** Missing translations in newer accessibility/usagetip strings and config labels; misinterpretation risk in timing (`ms`) and sort mode semantics.
- **Study notes:** Validate consistency of “current desktop/activity/screen” phrasing with taskmanager/pager to reduce cross-widget cognitive friction.

### `sources/desktop/plasma-desktop/po/km/plasma_runner_plasma-desktop.po`
- **Purpose:** Khmer localization for KRunner plugin that opens Plasma/KWin interactive consoles.
- **Important symbols/config:** Trigger keywords (`desktop console`, `wm console`, variants with `:q:`), action titles (`Open Plasma desktop interactive console`, `Open KWin interactive console`), explanatory descriptions.
- **Dependencies:** C++ runner implementation (`plasma-desktop-runner.cpp`) and KRunner keyword matching.
- **Integration role:** Enables localized discovery/execution of developer-oriented console commands from KRunner.
- **Risks:** Keywords likely should remain recognizable for command matching; over-localization could reduce discoverability if matching expects English tokens.
- **Study notes:** Distinguish translatable descriptions from practical command keywords; verify behavior expectations in runner matching rules before changing keyword strings.

