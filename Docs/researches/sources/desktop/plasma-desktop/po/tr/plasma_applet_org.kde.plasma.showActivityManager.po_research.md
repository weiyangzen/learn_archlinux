# Research: sources/desktop/plasma-desktop/po/tr/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012334-945167a59fa2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/tr/kcmqtquicksettings.po`
- **Purpose:** Turkish localization for Plasma’s QtQuick rendering settings KCM (dangerous low-level graphics options).
- **Important symbols/config:** `kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`; options like Automatic/OpenGL/Software/Vulkan.
- **Dependencies:** Strings map to `kcmqtquicksettingswidget.ui` (Qt Widgets + KConfigXT bindings).
- **Integration role:** Supplies UI labels/warnings in System Settings module for rendering backend tuning.
- **Risks:** Safety warning text must stay precise; mistranslation can cause risky user actions.
- **Study notes:** Obsolete entries (`#~`) show renamed/removed UI and useful history.

### `sources/desktop/plasma-desktop/po/tr/knetattach.po`
- **Purpose:** Turkish strings for KNetAttach network-folder wizard.
- **Important symbols/config:** Protocol-specific guidance (WebDAV/SSH/FTP/SMB), wizard actions (`Save & Connect`), error text.
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, `main.cpp`; KDE I/O stack and wizard UI flow.
- **Integration role:** Localizes network mount onboarding and connection feedback.
- **Risks:** Terminology consistency for server/port/folder/protocol is critical; action mnemonics (`&`) must remain unique.
- **Study notes:** Good protocol coverage; verify Turkish phrasing consistency between “kapı/port”.

### `sources/desktop/plasma-desktop/po/tr/org.kde.plasma.emojier.po`
- **Purpose:** Turkish localization for Emoji Selector applet/app UI.
- **Important symbols/config:** Skin-tone variant labels, history controls, copy actions, category names, `%1`-based variant/copy feedback.
- **Dependencies:** QML pages (`CategoryPage.qml`, `Emojier.qml`) + C++ category mapping (`emojicategory.cpp`).
- **Integration role:** Enables searchable/categorized emoji UX in Turkish.
- **Risks:** Emoji+text labels and title-case consistency; `%1` placeholders must remain intact.
- **Study notes:** Contains accessibility/action contexts; keep them semantically distinct during updates.

### `sources/desktop/plasma-desktop/po/tr/plasma-desktop-sddm-theme.po`
- **Purpose:** Turkish localization for Plasma SDDM login theme.
- **Important symbols/config:** Login placeholders/buttons, power/session actions, virtual keyboard, caps-lock/login-failed status.
- **Dependencies:** QML theme files (`Login.qml`, `Main.qml`, `KeyboardButton.qml`, `SessionButton.qml`).
- **Integration role:** Provides localized greeter text at login screen level.
- **Risks:** Authentication/power strings are high-impact; ambiguity can cause wrong shutdown/sleep actions.
- **Study notes:** Uses two similar “Log in/Log In” contexts; keep both mapped correctly.

### `sources/desktop/plasma-desktop/po/tr/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Turkish localization for desktop containment/folder view configuration and actions.
- **Important symbols/config:** Major config groups (`Location`, `Icons`, `Filter`), sorting/arrangement options, folder model actions (`Refresh`, `Empty Trash`, `Restore`, `Show Target`).
- **Dependencies:** Extensive QML config UI + C++ folder plugin (`foldermodel.cpp`, `viewpropertiesmenu.cpp`, `directorypicker.cpp`).
- **Integration role:** Core desktop-icon/folder behavior localization for right-click menus and settings panes.
- **Risks:** Very large surface area; regressions likely in sorting/alignment terms and duplicated labels across contexts.
- **Study notes:** Many legacy `#~` strings document UX evolution; useful when reconciling upstream renames.

### `sources/desktop/plasma-desktop/po/tr/plasma_applet_org.kde.panel.po`
- **Purpose:** Turkish strings for panel containment editing overlay.
- **Important symbols/config:** Widget actions (`Remove`, `Configure…`, `Show Alternatives…`), spacer controls (`Spacer width`, `Flexible size`), panel config entry point.
- **Dependencies:** `ConfigOverlay.qml`, `main.qml`.
- **Integration role:** Localizes panel edit-mode contextual operations.
- **Risks:** Accessibility descriptions (“Open Panel configuration ui”) should remain natural and consistent with toolbox equivalents.
- **Study notes:** Small file; likely synchronized with panel toolbox and shell strings.

### `sources/desktop/plasma-desktop/po/tr/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Turkish localization for keyboard layout widget configuration.
- **Important symbols/config:** Display style options, “No flag available”, shortcut to open `kcm_keyboard`.
- **Dependencies:** `qml/config.qml`, `qml/configGeneral.qml`.
- **Integration role:** Localizes panel indicator setup for keyboard layouts.
- **Risks:** “No flag available” should stay short (placeholder usage constraint).
- **Study notes:** Minimal string set; easy to keep fully current.

### `sources/desktop/plasma-desktop/po/tr/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Turkish localization for Kicker application launcher.
- **Important symbols/config:** Favorites/actions in `code/tools.js`, extensive `ConfigGeneral.qml` behavior/search/appearance options, “New!” badges.
- **Dependencies:** QML representations (`DashboardRepresentation`, `MenuRepresentation`, delegates) + JS helpers.
- **Integration role:** Localizes classic launcher behavior and configuration.
- **Risks:** Similar terms reused across Kickoff/Task Manager; inconsistency risk is high.
- **Study notes:** Dark mode explanatory tooltip is context-sensitive; keep technical meaning intact.

### `sources/desktop/plasma-desktop/po/tr/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Turkish localization for Kickoff launcher.
- **Important symbols/config:** Icon/label controls, category hover behavior, sidebar/favorites layout, power/session button modes, accessibility hints.
- **Dependencies:** `ConfigGeneral.qml`, view delegates, header/footer/places pages, tools.js.
- **Integration role:** Localizes default modern launcher and its config UX.
- **Risks:** Many sentence-fragment contexts (“In a grid/list”, “Right/Left”); mistranslation can break readability.
- **Study notes:** Strong overlap with Kicker; maintain shared terminology baseline.

### `sources/desktop/plasma-desktop/po/tr/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Turkish localization for input method panel widget.
- **Important symbols/config:** IM list orientation, custom font selection, panel icon scaling, context menu for show/hide/config/reload/exit IM.
- **Dependencies:** QML files under `qml/` (`ConfigAppearance.qml`, `ContextMenu.qml`, `ActionMenu.qml`, `main.qml`).
- **Integration role:** Localizes IME panel controls in Plasma panel.
- **Risks:** Operational actions like “Exit Input Method” must be unambiguous.
- **Study notes:** Old project id hints legacy lineage; verify terminology against current IM framework docs.

### `sources/desktop/plasma-desktop/po/tr/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Turkish localization for virtual desktop/activity pager widget.
- **Important symbols/config:** Layout mode, text display mode, current desktop/activity behavior, tooltip plurals.
- **Dependencies:** `qml/configGeneral.qml`, `qml/main.qml`.
- **Integration role:** Localizes desktop switching UI and context menu actions.
- **Risks:** Plural forms and activity-vs-desktop term clarity are essential.
- **Study notes:** Contains dual-context strings switching by mode; translators must keep both interpretations valid.

### `sources/desktop/plasma-desktop/po/tr/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Turkish localization for “Show Activity Manager” widget.
- **Important symbols/config:** Icon/title display options, tooltip text, configure activities action.
- **Dependencies:** `qml/config.qml`, `qml/ConfigAppearance.qml`, `qml/main.qml`.
- **Integration role:** Localizes quick access widget for activity management.
- **Risks:** Short strings reused in tooltips and menus; context sensitivity matters.
- **Study notes:** Compact file, easy candidate for periodic audit.

### `sources/desktop/plasma-desktop/po/tr/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Turkish localization for “Show Desktop” (minimize/peek) widget.
- **Important symbols/config:** Toggle actions for minimize-all vs restore and peek mode with explanatory subtitles.
- **Dependencies:** `main.qml`, `MinimizeAllController.qml`, `PeekController.qml`.
- **Integration role:** Localizes window-state global action widget.
- **Risks:** Behavioral opposites (“Peek” vs “Stop Peeking”) must remain clearly contrasted.
- **Study notes:** Accessibility label is long; verify readability in assistive UI.

### `sources/desktop/plasma-desktop/po/tr/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Turkish localization for Task Manager applet (appearance, behavior, context menu, tooltips, audio controls).
- **Important symbols/config:** Grouping/sorting options, scrolling behavior, activity/desktop filters, media actions, tooltip metadata, unread badge text (`9,999+`).
- **Dependencies:** `backend.cpp` + many QML files (`ConfigAppearance`, `ConfigBehavior`, `ContextMenu`, `Task`, `ToolTipInstance`).
- **Integration role:** Core localization for one of Plasma’s highest-frequency UI components.
- **Risks:** Extremely high context density; same words used across menu, checkbox, and sentence fragments can drift.
- **Study notes:** Review apostrophe/typographic consistency around Turkish possessives and accessibility phrasing.

### `sources/desktop/plasma-desktop/po/tr/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Turkish localization for Trash widget.
- **Important symbols/config:** Item count pluralization, emptying state, context menu actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** `main.qml`.
- **Integration role:** Localized status/action surface for trash operations.
- **Risks:** Verb vs adjective distinction for “Empty” needs contextual correctness.
- **Study notes:** Contains older obsolete variants showing prior multiline compact text format.

### `sources/desktop/plasma-desktop/po/tr/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Turkish localization for Window List widget.
- **Important symbols/config:** Active app display mode, open-on-hover delay (`%1 ms`), task filtering and sorting strategies.
- **Dependencies:** `ConfigGeneral.qml`, `main.qml`.
- **Integration role:** Localizes alternative window-switcher/list widget behavior.
- **Risks:** Several options mirror Task Manager; inconsistent terminology can confuse users switching widgets.
- **Study notes:** Includes accessibility-oriented usage tips for panel orientation constraints.

### `sources/desktop/plasma-desktop/po/tr/plasma_runner_keys.po`
- **Purpose:** Turkish localization for KRunner “keys” runner.
- **Important symbols/config:** Usage tip with `:q:` query token; action label format `%1 - %2`.
- **Dependencies:** `keysrunner.cpp`.
- **Integration role:** Localizes search/help text for shortcut discovery in KRunner.
- **Risks:** Query token semantics (`:q:`) must not be altered.
- **Study notes:** Very small file; translation freshness appears closer to POT than some other runner files.

### `sources/desktop/plasma-desktop/po/tr/plasma_runner_kwin.po`
- **Purpose:** Turkish localization for KRunner command opening KWin debug console.
- **Important symbols/config:** Two core strings: action title + description.
- **Dependencies:** `kwin-runner.cpp`.
- **Integration role:** Localizes developer-facing runner entry for window manager debugging.
- **Risks:** `PO-Revision-Date` is much older than POT; likely missing newer strings if upstream expanded.
- **Study notes:** Candidate for update sweep due age gap.

### `sources/desktop/plasma-desktop/po/tr/plasma_runner_plasma-desktop.po`
- **Purpose:** Turkish localization for Plasma desktop/KWin interactive console runner keywords and descriptions.
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, `:q:` variants), action labels.
- **Dependencies:** `plasma-desktop-runner.cpp`.
- **Integration role:** Localizes script-console launch pathways from KRunner.
- **Risks:** Keyword strings are functional triggers; translation strategy must preserve discoverability and expected command patterns.
- **Study notes:** One source sentence appears duplicated awkwardly in Turkish (“KWin etkileşimli konsolunu”); worth linguistic cleanup.

### `sources/desktop/plasma-desktop/po/tr/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Large Turkish localization for Plasma shell desktop, panel config UI, widget explorer, lock screen, activity manager, error surfaces.
- **Important symbols/config:** Panel geometry/visibility/opacity/floating controls, widget install/uninstall flows, lock-screen controls, activity operations, containment actions and shortcuts.
- **Dependencies:** Broad QML tree across `contents/` (configuration, explorer, lockscreen, views, activitymanager).
- **Integration role:** Central translation bundle for Plasma Desktop shell UX.
- **Risks:** Highest blast radius; inconsistencies directly affect core desktop administration and lockscreen interactions.
- **Study notes:** Many obsolete strings provide migration history; useful when tracking UI redesigns and renamed controls.

### `sources/desktop/plasma-desktop/po/tr/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Turkish localization for panel toolbox entry point text.
- **Important symbols/config:** “Configure Panel…” label + accessible description.
- **Dependencies:** `contents/ui/main.qml`.
- **Integration role:** Localizes quick access affordance to panel settings.
- **Risks:** Accessibility sentence style differs slightly from other panel config entries; consistency audit recommended.
- **Study notes:** Tiny, recently revised file; easy to keep in sync.

### `sources/desktop/plasma-desktop/po/tr/plasmaactivitymanager.po`
- **Purpose:** Turkish localization for activity manager backend relative-time labels and activity switching actions.
- **Important symbols/config:** Time-ago plural forms (months/days/hours/minutes), activity walk actions.
- **Dependencies:** `sortedactivitiesmodel.cpp`, `switcherbackend.cpp`.
- **Integration role:** Supplies human-readable recency and navigation text in activity-related UI/backend surfaces.
- **Risks:** File is very old (`PO-Revision-Date: 2017`) versus newer POT; strong likelihood of missing modern strings.
- **Study notes:** High-priority candidate for refresh and terminology alignment with newer activity-related PO files.

