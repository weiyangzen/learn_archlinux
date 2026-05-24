# Research: sources/desktop/plasma-desktop/po/pa/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012187-bdf6fafd7a80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/pa/kcm_workspace.po`
- **Purpose:** Punjabi localization for the Workspace Behavior KCM (Plasma, scrolling, clicking, drag/drop, tablet mode).
- **Important symbols/config:** References `ui/main.qml` plus KConfig keys in `workspaceoptions_kdeglobalssettings.kcfg`, `workspaceoptions_kwinsettings.kcfg`, `workspaceoptions_plasmasettings.kcfg` (e.g., `singleClick`, `smoothScroll`, `tabletMode`, `primarySelection`, OSD/tooltips toggles).
- **Dependencies/integration:** Tied to Plasma System Settings UI and KWin/Plasma settings backends.
- **Risks:** Multiple `fuzzy` and empty `msgstr` entries; wording shifts (Touch Mode → Tablet Mode) can leave partial/outdated translations.
- **Study notes:** Good file to trace user-facing behavior toggles that map directly to desktop interaction defaults.

## `sources/desktop/plasma-desktop/po/pa/kcmkclock.po`
- **Purpose:** Localization for Date/Time KCM UI and error messages.
- **Important symbols/config:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`; strings for auto time (NTP), timezone, privilege-required operations.
- **Dependencies/integration:** Connects to system time services and privileged setters.
- **Risks:** PO revision is much older than POT date; likely missing newer strings.
- **Study notes:** Useful for understanding failure paths (`Unable to set timezone/current time/NTP settings`) and root-permission UX.

## `sources/desktop/plasma-desktop/po/pa/kcmmouse.po`
- **Purpose:** Localization for Mouse/Pointer KCM.
- **Important symbols/config:** Backend error paths (`backends/kwin_wl`, `kcm.cpp`) and QML pages for device enablement, handedness, acceleration, scrolling, extra button bindings.
- **Dependencies/integration:** Depends on input backend selection (notably Wayland/KWin path), dynamic device connect/disconnect handling.
- **Risks:** Several untranslated/fuzzy strings in critical diagnostics and new options.
- **Study notes:** Strong signal of runtime robustness requirements: backend probing, hotplug, partial-save failure messaging.

## `sources/desktop/plasma-desktop/po/pa/kcmqtquicksettings.po`
- **Purpose:** Localization for advanced QtQuick rendering settings KCM.
- **Important symbols/config:** `kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`; options include Automatic/OpenGL/Software/Vulkan, Basic/Threaded loop.
- **Dependencies/integration:** Affects Plasma QtQuick runtime behavior globally.
- **Risks:** Warning text indicates misconfiguration can break desktop rendering.
- **Study notes:** Small file but high-impact settings; treat as expert-facing UI.

## `sources/desktop/plasma-desktop/po/pa/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard.
- **Important symbols/config:** Protocol onboarding flows (WebDAV, SSH/FISH, FTP, SMB), save/connect actions, credential/server/path fields.
- **Dependencies/integration:** Integrates with KDE network I/O stack and remote location mounting/bookmarking.
- **Risks:** Error handling is generic (“Unable to connect to server”), so troubleshooting relies on external logs/details.
- **Study notes:** Good source for protocol-specific wizard copy patterns.

## `sources/desktop/plasma-desktop/po/pa/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Emoji Selector app/applet.
- **Important symbols/config:** Search/history, skin tone variants, copy actions, category names (`emojicategory.cpp`), “Recent/All” views.
- **Dependencies/integration:** QML UI + emoji metadata categories + clipboard behavior.
- **Risks:** Many newer UI strings remain untranslated.
- **Study notes:** Tracks accessibility/context-rich message contexts (`@action`, `@title`, placeholders).

## `sources/desktop/plasma-desktop/po/pa/plasma-desktop-sddm-theme.po`
- **Purpose:** Localization for Plasma SDDM login theme.
- **Important symbols/config:** Login placeholders/buttons, power actions (Sleep/Restart/Shut Down/Hibernate), session and keyboard layout selectors, login failure state.
- **Dependencies/integration:** Runs in display manager (pre-session), interacts with session list/power controls/virtual keyboard.
- **Risks:** Fuzzy entries in authentication-critical UI could reduce clarity at login.
- **Study notes:** Important for accessibility labeling in constrained login environment.

## `sources/desktop/plasma-desktop/po/pa/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for Desktop Folder View containment applet.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), sorting/alignment/view mode, hover behavior, previews, desktop typing behavior; folder model actions (refresh, trash, link target handling).
- **Dependencies/integration:** QML config + C++ folder model/plugins + desktop containment shell.
- **Risks:** Untranslated/fuzzy strings in config-heavy areas can degrade discoverability.
- **Study notes:** Central file for desktop icon/folder UX and context menu semantics.

## `sources/desktop/plasma-desktop/po/pa/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for panel applet editing actions.
- **Important symbols/config:** Widget overlay actions (`Remove`, `Configure`, `Show Alternatives`), spacer width/flexibility, panel edit affordance.
- **Dependencies/integration:** Used inside panel edit mode and widget management.
- **Risks:** Small surface area, but wrong wording can affect destructive actions.
- **Study notes:** Minimal but high-frequency strings during customization.

## `sources/desktop/plasma-desktop/po/pa/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout indicator applet configuration.
- **Important symbols/config:** Display style controls, “No flag available”, shortcut to open keyboard KCM.
- **Dependencies/integration:** Pulls layouts from `kcm_keyboard`; applet only controls presentation.
- **Risks:** Fuzzy translations in concise labels can confuse style selection.
- **Study notes:** Good example of “applet config delegates to full KCM”.

## `sources/desktop/plasma-desktop/po/pa/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for classic Application Menu (Kicker).
- **Important symbols/config:** Favorites/activity actions (`code/tools.js`), app display modes, category toggles (recent/often used), search behavior, dark-mode preference, “New!” badges.
- **Dependencies/integration:** Menu model + recent/frequent data providers + launcher editor integration.
- **Risks:** Newer features (badges, dark mode hints) have untranslated strings.
- **Study notes:** Captures migration toward richer metadata-driven launcher UI.

## `sources/desktop/plasma-desktop/po/pa/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for modern Kickoff launcher.
- **Important symbols/config:** Icon/text label customization, list/grid modes, sidebar behavior, power/session button composition, search plugin config, “newly-installed” badges.
- **Dependencies/integration:** QML launcher shell + search plugins + places/history models + session controls.
- **Risks:** Large, evolving UI; translation lag likely on new accessibility/tooltips.
- **Study notes:** Richest launcher config surface; useful for studying interaction toggles.

## `sources/desktop/plasma-desktop/po/pa/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for Input Method Panel applet.
- **Important symbols/config:** IM list orientation, custom font selection, panel icon sizing, context menu actions (configure/reload/exit IM).
- **Dependencies/integration:** Bridges Plasma panel UI with external input method framework.
- **Risks:** Very old PO revision; likely substantial untranslated drift.
- **Study notes:** Good case of applet acting as front-end to another subsystem lifecycle.

## `sources/desktop/plasma-desktop/po/pa/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Layout/text display modes, current desktop/activity selection behavior, context menu for desktop/activity management.
- **Dependencies/integration:** Relies on virtual desktop and activity managers from KWin/Plasma.
- **Risks:** Mixed conditional labels (activity vs desktop) can mistranslate if context ignored.
- **Study notes:** Helpful for understanding dual-mode pager semantics.

## `sources/desktop/plasma-desktop/po/pa/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for “Show Activity Manager” applet.
- **Important symbols/config:** Icon mode (current vs generic), optional title, tooltip and launch action.
- **Dependencies/integration:** Thin launcher into Activity Manager UI/KCM.
- **Risks:** Mostly low-risk; fuzzy entries around config labels.
- **Study notes:** Minimal wrapper applet with presentation toggles.

## `sources/desktop/plasma-desktop/po/pa/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for “Show Desktop” applet behaviors.
- **Important symbols/config:** Two controllers: minimize/restore all vs peek/unpeek desktop.
- **Dependencies/integration:** Hooks into window manager state transitions.
- **Risks:** Action wording must clearly differentiate temporary peek vs full minimize.
- **Study notes:** Good small file for command semantics and tooltip-subtitle pairing.

## `sources/desktop/plasma-desktop/po/pa/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for Task Manager applet (major UI surface).
- **Important symbols/config:** Appearance/behavior pages, grouping/sorting, filter scopes (desktop/activity/screen/minimized), click/middle-click/scroll actions, context menu window ops, media controls, places/recent files sections.
- **Dependencies/integration:** Deeply integrated with window manager, activities/desktops, audio streams, recent-document providers.
- **Risks:** Very large and fast-changing; mistranslations can alter user expectations for destructive/window-management actions.
- **Study notes:** Core file for studying Plasma task semantics and accessibility cues.

## `sources/desktop/plasma-desktop/po/pa/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget.
- **Important symbols/config:** State labels (emptying/item count/empty), actions (open/empty/settings).
- **Dependencies/integration:** Uses trash backend status and operations.
- **Risks:** Low complexity; but verb/noun ambiguity of “Empty” needs consistency.
- **Study notes:** Compact example of plural handling and stateful status text.

## `sources/desktop/plasma-desktop/po/pa/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet.
- **Important symbols/config:** Active-app display mode, hover-open with delay, window filters, sort options.
- **Dependencies/integration:** Needs panel orientation/context and window model metadata.
- **Risks:** Many new strings untranslated (empty `msgstr`) including timing units and sort labels.
- **Study notes:** Good file for hover-activation UX and panel-dependent behavior constraints.

## `sources/desktop/plasma-desktop/po/pa/plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner action to open KWin debug console.
- **Important symbols/config:** Single command description/action text in `kwin-runner.cpp`.
- **Dependencies/integration:** KRunner plugin invoking KWin debug tooling.
- **Risks:** Very old translation revision; small but stale.
- **Study notes:** Minimal runner plugin vocabulary.

## `sources/desktop/plasma-desktop/po/pa/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for KRunner keywords/actions opening Plasma/KWin interactive consoles.
- **Important symbols/config:** Keywords `desktop console`, `wm console`, plus `:q:` variants and descriptions.
- **Dependencies/integration:** KRunner command parser + console launch endpoints.
- **Risks:** Keyword translation choices can affect discoverability; must preserve expected trigger tokens where required.
- **Study notes:** Important for command-oriented UX and alias mapping.

## `sources/desktop/plasma-desktop/po/pa/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Localization for the main Plasma desktop shell UI (very broad scope).
- **Important symbols/config:** Activity manager UI, applet error dialogs, applet configuration/about pages, containment mouse actions, panel settings (position/alignment/visibility/opacity/floating), widget explorer (install/uninstall), lock screen controls, desktop edit mode.
- **Dependencies/integration:** Cross-cuts shell, panel system, lock screen, activity system, plugin metadata, KCM entry points.
- **Risks:** High churn and large surface; translation gaps can impact critical flows (lockscreen, panel deletion, widget uninstall).
- **Study notes:** Primary file for end-to-end shell customization and management text.

## `sources/desktop/plasma-desktop/po/pa/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entry point.
- **Important symbols/config:** Accessible name/description for “Configure Panel…”.
- **Dependencies/integration:** Connects toolbox button to panel configuration UI.
- **Risks:** Small but accessibility-sensitive wording.
- **Study notes:** Complements panel config strings in shell/panel applet files.

## `sources/desktop/plasma-desktop/po/pa/plasmaactivitymanager.po`
- **Purpose:** Localization for activity manager backend relative-time labels and activity-switch actions.
- **Important symbols/config:** `sortedactivitiesmodel.cpp` (“Used X ago” buckets) and `switcherbackend.cpp` walk-through actions.
- **Dependencies/integration:** Activity usage history data + activity switcher UI/actions.
- **Risks:** Very old PO revision; relative-time phrasing may be outdated/incomplete vs current source.
- **Study notes:** Key file for humanized time strings and activity recency sorting semantics.

