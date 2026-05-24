# Research: sources/desktop/plasma-desktop/po/ca/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-011960-ac06cbb37c85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/ca/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Catalan localization for the Kickoff Application Launcher applet (favorites, categories, search, power/session actions, and launcher configuration UI).
- **Important symbols/config:** Strong use of `msgctxt` for UI semantics (`@option:check`, `@action:button`, accessibility labels); plural handling in header (`nplurals=2`); strings map to `ConfigGeneral.qml`, `main.qml`, delegates, header/footer components.
- **Dependencies:** Depends on stable source keys from QML/JS (`code/tools.js`, `ConfigGeneral.qml`, `Kickoff*`, `LeaveButtons.qml`); uses KDE i18n extraction (`kde-format`).
- **Integration role:** Provides end-user visible text and accessibility copy for one of Plasma’s primary launchers; affects config dialogs and runtime context menus.
- **Risks:** High churn surface (many config/options strings); stale/fuzzy risk when upstream renames contexts; consistency risk between similar labels (“New!” badge, activities wording).
- **Study notes:** Track `msgctxt` changes first during updates; verify Catalan wording consistency across “favorites”, “activity”, and panel-orientation constraints.

### FILE: `sources/desktop/plasma-desktop/po/ca/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Catalan strings for the input method panel widget (`kimpanel`) appearance/config/context menu.
- **Important symbols/config:** Covers orientation (vertical/horizontal), custom font workflow, panel icon sizing modes, runtime actions (show/hide/configure/reload/exit input method).
- **Dependencies:** Bound to QML files under `qml/` (`ConfigAppearance.qml`, `ContextMenu.qml`, `main.qml`).
- **Integration role:** Localizes IME panel controls shown in panel and its menus.
- **Risks:** PO revision lags POT date; potential untranslated/new strings if source changed after last sync.
- **Study notes:** Validate terminology for “input method” and font-selection labels with broader KDE Catalan conventions.

### FILE: `sources/desktop/plasma-desktop/po/ca/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager widget settings and runtime tooltips/menu items.
- **Important symbols/config:** Options for outlines/icons, current screen filtering, wrap navigation, layout modes, text display mode, selection behavior; plural tooltips for window counts.
- **Dependencies:** `qml/configGeneral.qml`, `qml/main.qml`; integration with virtual desktop/activity subsystems.
- **Integration role:** User-facing copy for desktop navigation component and context actions (add/remove desktop, configure activities).
- **Risks:** Ambiguity risk between “activity” vs “virtual desktop” labels; plural tooltip correctness is important in compact UI.
- **Study notes:** Regression-check paired alternatives in same source line (activity/desktop variants sharing IDs).

### FILE: `sources/desktop/plasma-desktop/po/ca/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for the “Show Activity Manager” applet and appearance settings.
- **Important symbols/config:** Icon mode toggles (current vs generic activity icon), title visibility toggle, tooltip/help text, configure activities action.
- **Dependencies:** `qml/ConfigAppearance.qml`, `qml/main.qml`; activity manager KCM/action hooks.
- **Integration role:** Small launcher applet into activity management UI.
- **Risks:** Limited string set but high visibility; wording must stay consistent with activity-related widgets.
- **Study notes:** Keep tooltip/action phrasing aligned with pager/taskmanager activity menu terminology.

### FILE: `sources/desktop/plasma-desktop/po/ca/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Catalan strings for Show Desktop applet behaviors (minimize-all and peek modes).
- **Important symbols/config:** Distinguishes persistent minimize (`Minimize All Windows` / restore) vs temporary peek (`Peek at Desktop` / stop peeking) with subtitle tooltips.
- **Dependencies:** `main.qml`, `MinimizeAllController.qml`, `PeekController.qml`.
- **Integration role:** Localizes core desktop exposure control in panel.
- **Risks:** Semantic confusion if translations blur minimize vs peek; accessibility label wording is long and should remain clear.
- **Study notes:** Test both modes in UI to ensure action/tooltip pairing reads naturally in Catalan.

### FILE: `sources/desktop/plasma-desktop/po/ca/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Large localization surface for Task Manager applet: appearance, behavior, context menu window actions, media controls, recents, and tooltips.
- **Important symbols/config:** Extensive `msgctxt` usage for menu/action disambiguation; many behavioral options (grouping/sorting/filtering/scrolling/click actions); backend “Recent *” labels and forget actions; audio mute/unmute controls.
- **Dependencies:** C++ backend (`backend.cpp`) plus many QML files (`ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`).
- **Integration role:** Critical shell component bridging windows, activities, virtual desktops, media sessions, and places/recent files.
- **Risks:** Highest regression risk in this group due to breadth and dense context-sensitive strings; inconsistent capitalization or accelerator markers can degrade UX.
- **Study notes:** Prioritize checks around grouped-task behavior strings and context menu action pairs (`pin/unpin`, `move`, `close all`), then tooltip accessibility strings.

### FILE: `sources/desktop/plasma-desktop/po/ca/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget status and menu actions.
- **Important symbols/config:** Status states (`Emptying…`, plural item count, `Empty`), actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** `main.qml`; KDE trash backend behavior reflected through status strings.
- **Integration role:** User-facing filesystem trash indicator/control on desktop/panel.
- **Risks:** Plural correctness and short-status clarity are key due to compact widget display.
- **Study notes:** Verify consistency between noun/adjective forms of “empty” in status vs action context.

### FILE: `sources/desktop/plasma-desktop/po/ca/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet configuration and placeholder/window title strings.
- **Important symbols/config:** Display mode for active app (icon/name combos), hover-open delay with ms units, filtering by desktop/activity/screen/minimized, sort modes.
- **Dependencies:** `ConfigGeneral.qml`, `main.qml`; ties into window/task model.
- **Integration role:** Alternative window switch/list presentation separate from task manager.
- **Risks:** Orientation-specific constraints (“only icons in vertical panel”) must remain precise; unit labels (`ms`) should stay consistent with accessibility text.
- **Study notes:** Review edge-case wording for desktop widget placement (“Not applicable when widget is on the Desktop.”).

### FILE: `sources/desktop/plasma-desktop/po/ca/plasma_runner_keys.po`
- **Purpose:** Localization for KRunner “keys” runner (shortcut discovery).
- **Important symbols/config:** Usage tip explains query placeholder `:q:` behavior; action label format `%1 - %2`.
- **Dependencies:** `keysrunner.cpp`; KRunner plugin infrastructure.
- **Integration role:** Enables localized discovery/display of keyboard shortcut entries in KRunner.
- **Risks:** Placeholder semantics must not be altered; format string ordering matters.
- **Study notes:** Confirm whether `:q:` token is intentionally untranslated (it should remain literal).

### FILE: `sources/desktop/plasma-desktop/po/ca/plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner command that opens KWin debug console.
- **Important symbols/config:** Two strings: action title and descriptive text.
- **Dependencies:** `kwin-runner.cpp`; KWin debug console availability.
- **Integration role:** Provides discoverable command text in KRunner for window-manager diagnostics.
- **Risks:** Very old PO revision relative to POT suggests potential untranslated additions if upstream expands runner.
- **Study notes:** Recheck runner keywords/metadata in source, since this PO is minimally maintained.

### FILE: `sources/desktop/plasma-desktop/po/ca/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for KRunner entries opening Plasma/KWin interactive consoles with optional script path.
- **Important symbols/config:** Keyword strings (`desktop console`, `wm console`, `... :q:`), descriptive messages for script-path invocation.
- **Dependencies:** `plasma-desktop-runner.cpp`; interactive console tooling.
- **Integration role:** Developer/advanced-user command surface inside KRunner.
- **Risks:** Keywords are functional triggers; translating them may affect discoverability/expected command syntax.
- **Study notes:** Audit whether keyword localization policy prefers keeping English command phrases for compatibility.

### FILE: `sources/desktop/plasma-desktop/po/ca/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Major shell-level localization file for Plasma Desktop: activity manager UI, applet config/about, panel settings, widget explorer, lock screen, edit mode, containment/screen management.
- **Important symbols/config:** Very broad set of `msgctxt` domains (`@title`, `@info`, `@action`, accessibility labels); many configuration pages (`PanelConfiguration.qml`, `ConfigurationContainment*`, `WidgetExplorer.qml`, lockscreen files).
- **Dependencies:** Extensive QML tree under `contents/`; integrates with KCMs, plugin installation, panel/edit mode, lock screen auth UI, activity system.
- **Integration role:** Core translation backbone for Plasma shell interaction model across desktop, panel, and lock screen flows.
- **Risks:** Large blast radius for terminology inconsistency; accessibility text regressions can impact screen-reader usability; frequent upstream churn likely.
- **Study notes:** Treat as high-priority QA target; verify consistency of recurring terms (panel, widget, activity, desktop, configure) and accelerator usage.

### FILE: `sources/desktop/plasma-desktop/po/ca/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entry point (“Configure Panel…”).
- **Important symbols/config:** Accessible name and description for opening panel configuration UI.
- **Dependencies:** `contents/ui/main.qml`; panel toolbox component.
- **Integration role:** Minimal but key affordance for entering panel settings.
- **Risks:** PO is old; wording may drift from newer panel configuration terminology used elsewhere.
- **Study notes:** Align phrase with current `Panel Settings`/`Configure Panel` strings in shell PO for consistency.

### FILE: `sources/desktop/plasma-desktop/po/ca/plasmaactivitymanager.po`
- **Purpose:** Localization for activity manager backend labels, especially “last used” relative-time categories and activity switching actions.
- **Important symbols/config:** Time-bucket strings with plural forms (minutes/hours/days/months/year), plus “Walk through activities” actions.
- **Dependencies:** `sortedactivitiesmodel.cpp`, `switcherbackend.cpp`; activity model/switcher logic.
- **Integration role:** Supplies human-readable recency metadata in activity UIs and switcher commands.
- **Risks:** Relative-time grammar and pluralization correctness are essential; outdated PO revision suggests potential divergence from current source.
- **Study notes:** Validate consistency with other KDE relative-time phrasing and ensure singular/plural forms remain natural in Catalan.

