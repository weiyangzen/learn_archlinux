# Research: sources/desktop/plasma-desktop/po/ia/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012084-78710407848b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/ia/kcm_workspace.po`
- **Purpose:** Interlingua localization for the Workspace KCM (general Plasma behavior: clicking, scrolling, drag/drop, tablet mode, middle-click paste, tooltips/OSD).
- **Important symbols/config:** Strings map to `ui/main.qml` and `.kcfg` keys like `singleClick`, `dndBehavior`, `smoothScroll`, `doubleClickInterval`, `tabletMode`, `primarySelection`, `osdEnabled`.
- **Dependencies:** KDE i18n (`kde-format`, `kde-kuit-format`), KCM QML UI, KConfigXT schema files.
- **Integration role:** User-facing text layer for workspace behavior settings; reflects both UI labels and explanatory tooltips.
- **Risks:** Translation quality inconsistencies/typos in several entries; high churn area (many legacy `#~` strings), so semantic drift risk between UI behavior and translated wording.
- **Study notes:** Cross-check current `ui/main.qml` and referenced `.kcfg` entries to verify terminology consistency (especially touch/tablet and OSD wording).

### `sources/desktop/plasma-desktop/po/ia/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM.
- **Important symbols/config:** `dateandtime.ui`, `dtime.cpp`, `main.cpp` messages for setting time, timezone, and NTP error paths.
- **Dependencies:** Qt Widgets UI, privileged system time services, KDE KCM i18n.
- **Integration role:** Presents admin-sensitive actions/errors to users (NTP, set time/timezone).
- **Risks:** `PO-Revision-Date` (2023) is much older than `POT-Creation-Date` (2026), likely untranslated/new strings missing elsewhere.
- **Study notes:** Validate whether newer NTP/time-sync flows added after 2023 are fully localized.

### `sources/desktop/plasma-desktop/po/ia/kcmmouse.po`
- **Purpose:** Localization for Mouse/pointing-device KCM (Wayland backend included).
- **Important symbols/config:** Backend and KCM errors (`kcm.cpp`, `kwin_wl_backend.cpp`), UI controls in `ui/main.qml` and extra-button binding workflow in `ui/bindings.qml`.
- **Dependencies:** Device backends (notably KWin Wayland), QML UI, input stack.
- **Integration role:** Exposes per-device settings and backend failure feedback to users.
- **Risks:** Error strings are critical for troubleshooting; translation ambiguity could hinder diagnosis. Some phrasing appears awkward.
- **Study notes:** Verify mappings between backend exceptions and displayed messages; review “simultaneous left+right => middle click” guidance for clarity.

### `sources/desktop/plasma-desktop/po/ia/kcmqtquicksettings.po`
- **Purpose:** Localization for low-level QtQuick rendering settings KCM.
- **Important symbols/config:** `kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`; warning message about desktop breakage risk.
- **Dependencies:** Qt Quick scene graph backend selection (Automatic/OpenGL/Software/Vulkan), render loop modes.
- **Integration role:** Advanced configuration UI text for Plasma rendering behavior.
- **Risks:** Outdated translation metadata (PO 2024 vs POT 2025) may miss newer strings/options.
- **Study notes:** Confirm terminology for backend names and warning severity remains aligned with current KCM behavior.

### `sources/desktop/plasma-desktop/po/ia/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/Ftp/SMB attach flow).
- **Important symbols/config:** `knetattach.cpp` setup/help/error strings; `knetattach.ui` wizard labels and protocol options.
- **Dependencies:** KIO network protocols, wizard UI, credential/path handling.
- **Integration role:** Human-readable guidance during remote folder creation and connection.
- **Risks:** Protocol-specific instructions are similar; mistranslation can cause setup errors.
- **Study notes:** Check protocol naming consistency (especially SMB/WebDAV wording) and connect/save button labels.

### `sources/desktop/plasma-desktop/po/ia/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Emoji Selector applet/app.
- **Important symbols/config:** Category names (`emojicategory.cpp`), search/history actions, skin tone and variant selection text in QML.
- **Dependencies:** QML UI, clipboard integration, emoji metadata/category backend.
- **Integration role:** User interaction text for browsing/copying emoji and choosing skin tone variants.
- **Risks:** Emoji+text combinations and accessibility labels must stay precise; minor inconsistencies visible in some tone labels.
- **Study notes:** Validate variant-selection and “copied to clipboard” feedback in assistive contexts.

### `sources/desktop/plasma-desktop/po/ia/plasma-desktop-sddm-theme.po`
- **Purpose:** Localization for Plasma SDDM login theme.
- **Important symbols/config:** Login placeholders/actions, power actions, session/keyboard layout selectors, Caps Lock/login failure status.
- **Dependencies:** SDDM QML theme runtime, session/power hooks.
- **Integration role:** Authentication and power/session UX text at login screen.
- **Risks:** High-impact UX; mistranslation of auth/power controls can confuse lock/login flows.
- **Study notes:** Check capitalization and consistency between “Log in”/“Log In” and “Other…” path.

### `sources/desktop/plasma-desktop/po/ia/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Large localization surface for Desktop containment/Folder View applet and configuration UI.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), FolderView actions/menu, sorting/arrangement options, preview plugin dialog, warnings.
- **Dependencies:** QML UI, folder model/view C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`), KIO/file metadata.
- **Integration role:** Core desktop icon/folder experience and context menus.
- **Risks:** Very broad scope; terminology drift likely. Includes warnings/errors that affect user trust.
- **Study notes:** Prioritize consistency across duplicated sort/arrangement labels between config dialog and context menu.

### `sources/desktop/plasma-desktop/po/ia/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for Panel applet-level configuration overlay.
- **Important symbols/config:** Remove/configure/alternatives actions, spacer width/flexible size.
- **Dependencies:** Panel config overlay QML.
- **Integration role:** Inline editing UX for panel widgets/spacers.
- **Risks:** Small file but high-frequency actions; wording should be concise and unambiguous.
- **Study notes:** Ensure consistency with broader panel/shell strings in `plasma_shell_org.kde.plasma.desktop.po`.

### `sources/desktop/plasma-desktop/po/ia/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout applet config.
- **Important symbols/config:** Display style, fallback “No flag available,” link to `kcm_keyboard`.
- **Dependencies:** Keyboard layout service and KCM integration.
- **Integration role:** Panel indicator configuration text.
- **Risks:** Very short labels; translation length directly affects compact panel UI.
- **Study notes:** Validate truncation behavior for “No flag available.”

### `sources/desktop/plasma-desktop/po/ia/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker menu applet.
- **Important symbols/config:** Favorites/activity actions (`tools.js`), app display modes, sorting/flattening/search options, dark mode preference, “New!” badges.
- **Dependencies:** QML menu UI, activities backend, app model/search plugins.
- **Integration role:** Main app-launcher UX strings.
- **Risks:** Some strings appear semantically mismatched (e.g., highlight-newly-installed wording); could mislead settings meaning.
- **Study notes:** Compare similar options with Kickoff file to detect divergence.

### `sources/desktop/plasma-desktop/po/ia/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff launcher.
- **Important symbols/config:** Icon/text label config, app display style, category/sidebar behavior, favorites layout, power/session button display, search/plugins.
- **Dependencies:** QML launcher UI, search/plugin infrastructure, activity/session integration.
- **Integration role:** Alternate primary app launcher text layer.
- **Risks:** Dense config vocabulary; inconsistent wording across Kicker/Kickoff can confuse users switching launchers.
- **Study notes:** Audit parity of shared concepts (`Add to Favorites`, `New!`, `Edit Applications…`) with Kicker.

### `sources/desktop/plasma-desktop/po/ia/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for Input Method panel applet.
- **Important symbols/config:** Appearance config (IM list orientation, custom font, panel icon size), context menu actions (configure/reload/exit IM).
- **Dependencies:** Input method framework integration, panel applet QML.
- **Integration role:** IM status/control surface in panel.
- **Risks:** Operational actions like “Exit Input Method” need clear wording to avoid accidental disruption.
- **Study notes:** Verify consistency of “input method” terminology across panel/menus.

### `sources/desktop/plasma-desktop/po/ia/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager.
- **Important symbols/config:** Layout modes, text display modes, behavior when selecting current desktop/activity, context menu actions (add/remove desktop, configure).
- **Dependencies:** Virtual desktop/activity managers, pager QML.
- **Integration role:** Workspace navigation and overview.
- **Risks:** Mixed desktop/activity modes can be confusing if labels are not explicit.
- **Study notes:** Validate conditional strings where source toggles between “activity” and “virtual desktop.”

### `sources/desktop/plasma-desktop/po/ia/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for activity-manager launcher applet.
- **Important symbols/config:** Icon mode options, title visibility, tooltip/status strings.
- **Dependencies:** Activities subsystem and manager UI.
- **Integration role:** Quick access control for activities.
- **Risks:** Minimal set; most risk is inconsistency with pager/activity manager terminology.
- **Study notes:** Align “current activity” phrasing with other activity-related PO files.

### `sources/desktop/plasma-desktop/po/ia/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for “Show Desktop” applet (minimize-all/peek modes).
- **Important symbols/config:** Toggle actions for restore/minimize/peek and explanatory subtitles.
- **Dependencies:** Window manager operations, panel applet controllers.
- **Integration role:** One-click desktop visibility controls.
- **Risks:** Distinction between temporary peek and persistent minimize-all must stay clear.
- **Study notes:** Check terminology consistency for “Restore Windows” across task/window-related modules.

### `sources/desktop/plasma-desktop/po/ia/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for Task Manager applet (largest behavioral surface).
- **Important symbols/config:** Grouping/sorting/scroll behavior, preview/tooltips, audio controls, activity/desktop filtering, context menu window operations, launcher pinning.
- **Dependencies:** Task backend C++, window manager/compositor capabilities, audio stream integration, activities/desktops model.
- **Integration role:** Central window/task interaction UI in panel.
- **Risks:** High complexity + many conditional UI paths; mistranslations can alter perceived behavior. Some strings show grammar/spacing issues.
- **Study notes:** Focus on option sentence-completion strings; these are easy to mistranslate and hard to test without UI context.

### `sources/desktop/plasma-desktop/po/ia/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash applet status and context menu.
- **Important symbols/config:** State texts (`Emptying…`, item count pluralization, `Empty`, `Open`, settings entry).
- **Dependencies:** Trash backend and panel widget UI.
- **Integration role:** Quick trash state/action surface on desktop/panel.
- **Risks:** Low complexity; plural handling correctness is the main concern.
- **Study notes:** Confirm status transitions map correctly to applet states.

### `sources/desktop/plasma-desktop/po/ia/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet and its configuration.
- **Important symbols/config:** Active app display mode, open-on-hover delay, window filtering by desktop/activity/screen/minimized, sort modes.
- **Dependencies:** Window model, panel/desktop embedding behavior.
- **Integration role:** Alternate window switch/list UI.
- **Risks:** Context-dependent strings (panel orientation, desktop embedding) require precise wording.
- **Study notes:** Validate accessibility labels around hover delay and conditional applicability notes.

### `sources/desktop/plasma-desktop/po/ia/plasma_runner_keys.po`
- **Purpose:** Localization for KRunner “keys/shortcuts” runner.
- **Important symbols/config:** Usage-tip query pattern `:q:` and result label format `%1 - %2`.
- **Dependencies:** KRunner plugin API, shortcuts metadata.
- **Integration role:** Enables keyboard shortcut discovery in KRunner.
- **Risks:** Short usage text must remain concise and clear for command syntax.
- **Study notes:** Check that punctuation/placeholder usage in Interlingua mirrors parser expectations.

### `sources/desktop/plasma-desktop/po/ia/plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner action opening KWin debug console.
- **Important symbols/config:** Command title + description in `kwin-runner.cpp`.
- **Dependencies:** KRunner plugin, KWin debug console availability.
- **Integration role:** Developer/diagnostic quick entry point.
- **Risks:** PO is very old (2017) vs POT 2025; update coverage risk.
- **Study notes:** Confirm whether newer runner commands exist but are untranslated.

### `sources/desktop/plasma-desktop/po/ia/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for runner commands opening Plasma/KWin interactive consoles with script paths.
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, `:q:` variants) and command descriptions.
- **Dependencies:** KRunner plugin, scripting consoles in Plasma/KWin.
- **Integration role:** Power-user/dev workflow integration via runner keywords.
- **Risks:** Very old PO (2012) vs POT 2025 strongly suggests stale terminology or missing entries.
- **Study notes:** Verify keyword strings are still canonical and not changed upstream.

### `sources/desktop/plasma-desktop/po/ia/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Core Plasma shell localization across activity manager, applet config dialogs, panel settings, widget explorer, lock screen, desktop edit mode.
- **Important symbols/config:** High-value UI contracts: apply/cancel flows, panel geometry/visibility/opacity/floating, widget install/uninstall flows, lockscreen actions/media/fingerprint hints.
- **Dependencies:** Plasma shell QML modules, widget system, activities, lockscreen/auth services, panel management.
- **Integration role:** Primary localization layer for shell-wide configuration and runtime UX.
- **Risks:** Extremely broad, with many accessibility strings; inconsistency here impacts most of desktop UX.
- **Study notes:** Prioritize consistency of repeated terms (“Panel”, “Widget”, “Activity”, “Configure…”, “Close”) and accessibility phrasing.

### `sources/desktop/plasma-desktop/po/ia/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entrypoint.
- **Important symbols/config:** Accessible name/description for “Configure Panel…” action.
- **Dependencies:** Panel toolbox QML.
- **Integration role:** Accessibility-facing label for opening panel configuration.
- **Risks:** Small but accessibility-critical; should match equivalent phrasing in shell/panel PO files.
- **Study notes:** Ensure exact wording parity with other “Open Panel configuration ui” strings.

### `sources/desktop/plasma-desktop/po/ia/plasmaactivitymanager.po`
- **Purpose:** Localization for activity recency grouping and activity switcher actions.
- **Important symbols/config:** Time-ago buckets in `sortedactivitiesmodel.cpp`; switch commands in `switcherbackend.cpp`.
- **Dependencies:** Activity manager backend models and switcher integration.
- **Integration role:** Human-readable activity history grouping and navigation action names.
- **Risks:** Old PO (2017) vs POT 2025; recency phrase style may be outdated or incomplete.
- **Study notes:** Validate plural/time-unit phrasing consistency with modern KDE relative-time conventions.

