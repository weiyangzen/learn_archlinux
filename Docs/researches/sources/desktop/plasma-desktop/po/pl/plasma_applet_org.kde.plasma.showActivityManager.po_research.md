# Research: sources/desktop/plasma-desktop/po/pl/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012189-fcedba31e6a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/pl/kcm_touchpad.po`
- **Purpose:** Polish localization for the Touchpad KCM (settings module), covering backend errors, device lifecycle messaging, and full UI option set.
- **Important symbols/config:** References show two backend paths (`backends/kwin_wayland/...`, `backends/x11/...`) and `kcm.cpp` state/error flows; QML strings map to toggles for enablement, acceleration, scrolling modes, tap/drag, and click emulation.
- **Dependencies/integration:** Bound to C++ backend/KCM classes and `ui/main.qml`; uses rich `msgctxt` metadata for translator disambiguation.
- **Risks:** Large number of legacy `#~` obsolete strings increases maintenance noise; minor wording quality risks in some translated phrasing can affect UX clarity.
- **Study notes:** Useful as a feature inventory for touchpad behavior and for tracing migration from older Synaptics/libinput-era wording to newer UI structure.

### `sources/desktop/plasma-desktop/po/pl/kcm_touchscreen.po`
- **Purpose:** Polish translation for touchscreen KCM.
- **Important symbols/config:** Device enablement and target-display mapping; includes “Automatic” and model geometry formatting (`%1 - (%2,%3 %4×%5)`).
- **Dependencies/integration:** `kcmtouchscreen.cpp` + `ui/main.qml`; small, focused string surface.
- **Risks:** Low translation coverage risk due to small file, but format placeholder correctness is critical.
- **Study notes:** Good minimal example of KCM localization with placeholder and listbox labels.

### `sources/desktop/plasma-desktop/po/pl/kcm_workspace.po`
- **Purpose:** Localization for workspace behavior KCM (clicking, scrolling, tablet mode, OSD/tooltips).
- **Important symbols/config:** Mirrors `.kcfg` entries (`kdeglobals`, `kwinsettings`, `plasmasettings`) and QML UI groups; includes restart-required warning for middle-click paste behavior.
- **Dependencies/integration:** Tight coupling to KConfig-backed settings and KWin/Plasma behavior toggles.
- **Risks:** Semantics must remain aligned with backend setting names; mistranslation can invert behavior expectations.
- **Study notes:** Strong source for mapping user-visible text to persistent config keys.

### `sources/desktop/plasma-desktop/po/pl/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM.
- **Important symbols/config:** Covers automatic time setting (NTP), timezone tab, and privilege/error messaging (`Unable to set timezone`, etc.).
- **Dependencies/integration:** Mix of `.ui` and C++ (`dtime.cpp`, `main.cpp`) strings.
- **Risks:** **Staleness signal:** PO revision is much older than POT date; untranslated/new strings likely elsewhere in file lifecycle.
- **Study notes:** Contains classic admin-rights explanatory text and old deprecated entries, helpful for historical behavior changes.

### `sources/desktop/plasma-desktop/po/pl/kcmmouse.po`
- **Purpose:** Polish localization for mouse/pointing-device KCM.
- **Important symbols/config:** Backend/KCM errors plus UI for enablement, handedness, middle-click emulation, speed/acceleration, scrolling behavior, and extra button bindings.
- **Dependencies/integration:** `backends/kwin_wl`, `kcm.cpp`, `ui/main.qml`, `ui/bindings.qml`.
- **Risks:** Large obsolete block may hide current-vs-legacy wording drift; binding prompts need precise action wording.
- **Study notes:** Parallel structure with touchpad KCM makes it useful for cross-module terminology consistency audits.

### `sources/desktop/plasma-desktop/po/pl/kcmqtquicksettings.po`
- **Purpose:** Localization for advanced QtQuick rendering settings used by Plasma.
- **Important symbols/config:** Scene graph backend (`Automatic/OpenGL/Software/Vulkan`), render loop (`Basic/Threaded`), force GL core profile.
- **Dependencies/integration:** UI-driven KCM (`kcmqtquicksettingswidget.ui`) likely tied to environment/render config.
- **Risks:** High-impact wording: file explicitly warns settings can break desktop; mistranslation can mislead non-expert users.
- **Study notes:** Good marker for “expert-mode” UI copy patterns in Plasma.

### `sources/desktop/plasma-desktop/po/pl/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/Fish/FTP/SMB attachment flow).
- **Important symbols/config:** Protocol-specific guidance strings and connect/save actions; wizard page labels from `.ui`.
- **Dependencies/integration:** `knetattach.cpp`, `knetattach.ui`, `main.cpp`; integrates with remote URL mounting workflows.
- **Risks:** Old PO revision compared to POT suggests potential lag; protocol wording must remain accurate to avoid bad connection input.
- **Study notes:** Useful for studying KDE wizard-style translation with protocol-dependent dynamic instructions.

### `sources/desktop/plasma-desktop/po/pl/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Emoji Selector applet/app.
- **Important symbols/config:** Search/history, skin tone variants, copy actions, category taxonomy, and accessibility labels.
- **Dependencies/integration:** `app/emojier.cpp`, QML pages, emoji category enum mapping.
- **Risks:** Emoji + text variants require careful context handling; accessibility strings must stay concise and clear.
- **Study notes:** Good example of modern Plasma UI localization with context-rich `msgctxt` and variant pickers.

### `sources/desktop/plasma-desktop/po/pl/plasma-desktop-sddm-theme.po`
- **Purpose:** Polish strings for Plasma SDDM login theme.
- **Important symbols/config:** Login form placeholders/buttons, session/power actions, keyboard/session chooser labels, status messages (`Caps Lock`, `Login Failed`).
- **Dependencies/integration:** QML theme files (`Main.qml`, `Login.qml`, etc.) consumed by SDDM.
- **Risks:** Login-context wording is high-visibility and security-adjacent; must avoid ambiguity.
- **Study notes:** Captures both accessibility and interaction text in authentication UI.

### `sources/desktop/plasma-desktop/po/pl/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view applet configuration and context menus.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), sorting/arrangement/view modes, previews, typing behavior, folder model actions (`Refresh`, `Empty Trash`, `Properties`).
- **Dependencies/integration:** QML config + C++ folder plugin (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Risks:** Very broad scope; inconsistent translation across repeated terms (sort/alignment/view) can fragment UX.
- **Study notes:** Core file for desktop folder-view feature mapping and menu vocabulary standardization.

### `sources/desktop/plasma-desktop/po/pl/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for panel applet editing overlay.
- **Important symbols/config:** Widget actions (`Remove`, `Configure`, `Show Alternatives`) and spacer options (`width`, `flexible size`).
- **Dependencies/integration:** `ConfigOverlay.qml`, `main.qml`; part of panel edit UX.
- **Risks:** Small file but key edit actions; wrong wording can cause destructive-action confusion.
- **Study notes:** Minimal focused subset of panel-edit interaction strings.

### `sources/desktop/plasma-desktop/po/pl/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout indicator applet settings.
- **Important symbols/config:** Display style selection, no-flag placeholder, launch to keyboard KCM.
- **Dependencies/integration:** `qml/config*.qml`, external `kcm_keyboard`.
- **Risks:** Very short strings; must stay compact for panel real estate.
- **Study notes:** Good for studying “micro-label” translation constraints in panel widgets.

### `sources/desktop/plasma-desktop/po/pl/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker application menu applet.
- **Important symbols/config:** Favorites/actions, display mode (name/description variants), category visibility (recent/often-used), search scope, dark mode preference.
- **Dependencies/integration:** `code/tools.js`, `ConfigGeneral.qml`, menu/dash representations.
- **Risks:** Behavior-heavy settings; mistranslated options can invert expected menu organization.
- **Study notes:** Parallel with Kickoff; useful for comparing launcher variants and shared action vocabulary.

### `sources/desktop/plasma-desktop/po/pl/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff launcher applet.
- **Important symbols/config:** Icon/label customization, list/grid presentation, sidebar behavior/position, favorites and power/session button layout, search/plugin config.
- **Dependencies/integration:** JS tools + multiple QML components (`Header`, `Footer`, `LeaveButtons`, etc.).
- **Risks:** Dense configuration matrix; accessibility strings and explanatory text must remain synchronized with dynamic UI states.
- **Study notes:** Rich source for launcher IA (information architecture) and configurability semantics.

### `sources/desktop/plasma-desktop/po/pl/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input-method panel widget.
- **Important symbols/config:** Input method list orientation, custom font selection, panel icon size behavior, context menu controls (show/hide/config/reload/exit IM).
- **Dependencies/integration:** QML config and runtime menu; likely interfaces with external IM frameworks.
- **Risks:** Terminology around “input method” and panel scaling needs consistency with system IM settings.
- **Study notes:** Useful for IM UX terminology and panel-widget configuration patterns.

### `sources/desktop/plasma-desktop/po/pl/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager widget.
- **Important symbols/config:** Window outline visibility, layout orientation, text display mode, selection behavior for current desktop/activity, context actions for managing desktops/activities.
- **Dependencies/integration:** `qml/configGeneral.qml`, `qml/main.qml`, Activity Manager and virtual desktop subsystems.
- **Risks:** Ambiguity between “activity” and “desktop” terms can confuse users; plural tooltips must remain grammatically correct.
- **Study notes:** Good reference for dual-concept UX (activities vs virtual desktops) in Plasma.

### `sources/desktop/plasma-desktop/po/pl/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for activity-manager launcher applet.
- **Important symbols/config:** Icon mode (current/generic), optional title, tooltip/status for current activity, action to open activity manager.
- **Dependencies/integration:** Config QML + activity manager entry points.
- **Risks:** Low complexity; primary risk is inconsistent “activity” wording versus pager/shell modules.
- **Study notes:** Compact companion to larger activity-management localization files.

### `sources/desktop/plasma-desktop/po/pl/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for Show Desktop applet (minimize/restore/peek behaviors).
- **Important symbols/config:** Distinguishes persistent “minimize all” vs temporary “peek” semantics with separate controller strings.
- **Dependencies/integration:** `MinimizeAllController.qml`, `PeekController.qml`, main indicator labels.
- **Risks:** Action contrast is subtle; incorrect wording can cause behavior misunderstanding.
- **Study notes:** Good for stateful toggle phrasing patterns.

### `sources/desktop/plasma-desktop/po/pl/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for Task Manager applet (appearance, grouping, behavior, context menu, tooltips/media controls).
- **Important symbols/config:** Extensive configuration: grouping mode, sorting, click/middle-click/scroll actions, filtering by desktop/activity/screen, panel behavior, multi-row/column layout, audio indicators.
- **Dependencies/integration:** `backend.cpp` recents provider; broad QML surface (`ConfigAppearance`, `ConfigBehavior`, `ContextMenu`, `Task`, `ToolTipInstance`); integrates with KWin windows, activities/desktops, media sessions.
- **Risks:** Very high complexity and interaction density; translation drift can break mental model of window management actions.
- **Study notes:** Key file for understanding Plasma task semantics and context-menu command taxonomy.

### `sources/desktop/plasma-desktop/po/pl/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget.
- **Important symbols/config:** Status states (emptying/count/empty), context menu actions (`Open`, `Empty`, settings).
- **Dependencies/integration:** `main.qml`; tied to trash backend status updates.
- **Risks:** Simple but destructive action wording (`Empty`) must remain explicit.
- **Study notes:** Clean small example of state-dependent applet text with pluralization.

### `sources/desktop/plasma-desktop/po/pl/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List widget.
- **Important symbols/config:** Active-app display mode, open-on-hover with delay, filters (desktop/activity/screen/minimized), sorting modes.
- **Dependencies/integration:** Config QML + runtime `main.qml`; references panel orientation constraints.
- **Risks:** Conditional applicability messages (vertical panel/desktop placement) must be clear to prevent misconfiguration confusion.
- **Study notes:** Useful comparison point versus Task Manager (lighter, list-centric window navigation).

### `sources/desktop/plasma-desktop/po/pl/plasma_runner_keys.po`
- **Purpose:** Localization for KRunner “keys” runner (shortcut discovery).
- **Important symbols/config:** Usage-tip query semantics and action label formatting (`%1 - %2`).
- **Dependencies/integration:** `keysrunner.cpp`; integrates into KRunner plugin ecosystem.
- **Risks:** Query-help phrasing must preserve discoverability and syntax hinting.
- **Study notes:** Small but important for command-discovery UX.

### `sources/desktop/plasma-desktop/po/pl/plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner entry to open KWin debug console.
- **Important symbols/config:** Single action + explanatory text.
- **Dependencies/integration:** `kwin-runner.cpp`, KRunner + KWin debug tooling.
- **Risks:** Old PO revision indicates potential translation aging.
- **Study notes:** Minimal runner file useful for plugin-command pattern baselines.

### `sources/desktop/plasma-desktop/po/pl/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for Plasma desktop/KWin interactive console runner keywords.
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, with `:q:` variants) and action descriptions.
- **Dependencies/integration:** `plasma-desktop-runner.cpp`; bridges KRunner to scripting consoles.
- **Risks:** Very old revision; keyword translation choices can affect command matching expectations.
- **Study notes:** Good for studying how translated keyword strings interact with runner query UX.

### `sources/desktop/plasma-desktop/po/pl/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Large shell-level localization for desktop shell, panel/desktop edit mode, widget explorer, lock screen, activity manager, and generic configuration dialogs.
- **Important symbols/config:** Core settings flows (`Apply/Cancel`, unsaved changes), panel configuration dimensions/visibility/opacity/floating, widget install/uninstall lifecycle, lock screen controls/media, activity management actions.
- **Dependencies/integration:** Extensive QML across shell components; tightly integrated with Plasma shell core, KCMs, KNewStuff, activity and lock-screen subsystems.
- **Risks:** Central high-impact file; inconsistencies propagate widely. Accessibility labels/tooltips are numerous and critical.
- **Study notes:** Primary corpus for Plasma shell UX language; ideal anchor for terminology normalization across modules.

### `sources/desktop/plasma-desktop/po/pl/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entry point.
- **Important symbols/config:** Accessible name/description for “Configure Panel…”.
- **Dependencies/integration:** `contents/ui/main.qml`; links into panel configuration UI.
- **Risks:** Minimal surface; accessibility wording quality is the main concern.
- **Study notes:** Tiny but important bridge text in edit workflows.

### `sources/desktop/plasma-desktop/po/pl/plasmaactivitymanager.po`
- **Purpose:** Localization for activity manager backend time-relative labels and activity-switch commands.
- **Important symbols/config:** Humanized recency buckets (moment/minute/hour/day/month/year) and walk-through actions (forward/reverse).
- **Dependencies/integration:** `sortedactivitiesmodel.cpp`, `switcherbackend.cpp`; supports activity switchers and managers.
- **Risks:** Relative-time grammar/plurals are easy to get wrong; some strings appear old and may lag style updates.
- **Study notes:** Useful for testing pluralization and temporal phrasing quality in Polish localization.

