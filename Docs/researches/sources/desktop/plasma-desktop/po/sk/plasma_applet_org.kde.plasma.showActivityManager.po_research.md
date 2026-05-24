# Research: sources/desktop/plasma-desktop/po/sk/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012260-500b9c95693d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/sk/kcm_workspace.po`
- **Purpose:** Slovak localization for Workspace Behavior KCM (clicking, scrolling, drag/drop, touch/tablet mode, OSD/tooltips).
- **Important symbols/config:** `ui/main.qml` strings and `workspaceoptions_*.kcfg` keys (`singleClick`, `dndBehavior`, `smoothScroll`, `doubleClickInterval`, `tabletMode`, `primarySelection`, `osdEnabled`).
- **Dependencies:** Plasma QML KCM UI, KConfigXT-backed settings (`kdeglobals`, KWin/Wayland settings, Plasma settings).
- **Integration role:** User-visible labels/tooltips directly map to behavior toggles in System Settings.
- **Risks:** Contains outdated/fuzzy/obsolete entries and a few wording mismatches/typos; mistranslation here can mislead about input behavior or restart requirements.
- **Study notes:** Compare current `msgid` set vs obsolete block to detect UI migrations (old “General Behavior” wording vs newer grouped design).

### `sources/desktop/plasma-desktop/po/sk/kcmkclock.po`
- **Purpose:** Slovak strings for Date & Time KCM.
- **Important symbols/config:** UI tabs (`dateandtime.ui`), NTP/time/timezone failure messages in `main.cpp`, explanatory text in `dtime.cpp`.
- **Dependencies:** System time services (NTP/timezone backends), privileged operations.
- **Integration role:** Translates critical status/error paths when changing clock/NTP/timezone.
- **Risks:** `PO-Revision-Date` is old relative to POT; newly added strings may be missing or linguistically stale.
- **Study notes:** Error strings are high-impact; verify clarity of failure causes and privilege constraints.

### `sources/desktop/plasma-desktop/po/sk/kcmmouse.po`
- **Purpose:** Localization for Pointer Devices KCM (mouse/trackball settings and extra button bindings).
- **Important symbols/config:** Backend/load/save error messages (`kcm.cpp`, `kwin_wl_backend.cpp`), QML options for acceleration, scroll inversion, middle-button emulation, extra bindings.
- **Dependencies:** Input backend selection (notably Wayland/KWin), per-device capabilities.
- **Integration role:** Bridges low-level device/backend states to user-facing diagnostics and controls.
- **Risks:** Complex behavior text (latency tradeoff, middle-button drag conflicts) must stay precise; translation inaccuracies can cause usability regressions.
- **Study notes:** Large obsolete block shows historical scope reduction/changes; useful for migration history.

### `sources/desktop/plasma-desktop/po/sk/kcmqtquicksettings.po`
- **Purpose:** Slovak localization for advanced Plasma QtQuick rendering settings KCM.
- **Important symbols/config:** `kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`, warning banner about desktop breakage.
- **Dependencies:** Qt Quick scene graph backends (Automatic/OpenGL/Software/Vulkan), render loop modes.
- **Integration role:** Exposes advanced rendering toggles; translation must preserve caution semantics.
- **Risks:** Safety warning is critical; weak translation can encourage unsafe experimentation.
- **Study notes:** Module is small but high-risk; prioritize consistency with upstream graphics terminology.

### `sources/desktop/plasma-desktop/po/sk/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB).
- **Important symbols/config:** Protocol-specific setup instructions, connection/save actions, wizard field labels.
- **Dependencies:** KIO network protocols and reachable remote services.
- **Integration role:** Guides users through remote folder mount/bookmark creation.
- **Risks:** Very old revision date vs modern POT suggests potential untranslated/new strings.
- **Study notes:** Check protocol-specific phrasing (server/port/folder) for correctness; user guidance quality is core here.

### `sources/desktop/plasma-desktop/po/sk/org.kde.plasma.emojier.po`
- **Purpose:** Slovak strings for Emoji Selector applet/app.
- **Important symbols/config:** Search/history actions, skin-tone variants, copy actions, category names, “Recent/All”.
- **Dependencies:** QML category pages and emoji dataset/category mapping.
- **Integration role:** Supports emoji browsing, filtering, and clipboard workflows.
- **Risks:** Some strings appear untranslated or partially English (e.g., “Select Variant”), and PO is older than POT.
- **Study notes:** Verify accessibility labels and variant-selection wording, since they drive discoverability.

### `sources/desktop/plasma-desktop/po/sk/plasma-desktop-sddm-theme.po`
- **Purpose:** Localization for Plasma SDDM login theme.
- **Important symbols/config:** Login placeholders/buttons, power actions (Sleep/Restart/Shut Down), session/layout selectors, status messages.
- **Dependencies:** SDDM QML theme runtime, session/power integration.
- **Integration role:** First-boot/login UX language surface.
- **Risks:** Authentication-critical UI; ambiguous translations can affect login recovery paths.
- **Study notes:** Keep capitalization/consistency across duplicate login actions (`Log in`/`Log In`) aligned with UI intent.

### `sources/desktop/plasma-desktop/po/sk/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for Desktop containment / Folder View configuration and actions.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), sorting/arrangement/view mode options, folder model context actions.
- **Dependencies:** Folder model plugin, preview plugins dialog, desktop containment QML.
- **Integration role:** Drives desktop icon/file presentation and context menus.
- **Risks:** Very large surface area; translation inconsistency can cause settings confusion. Includes performance warning string (many files on desktop).
- **Study notes:** Good reference for mapping between config UI and folder model actions.

### `sources/desktop/plasma-desktop/po/sk/plasma_applet_org.kde.panel.po`
- **Purpose:** Minimal localization for generic panel applet configuration overlay.
- **Important symbols/config:** Remove/configure/show alternatives, spacer width/flex size, “Add Widgets”.
- **Dependencies:** Panel edit mode and widget host UI.
- **Integration role:** Core panel editing verbs across applets.
- **Risks:** Small file but high-frequency strings; terminology consistency matters.
- **Study notes:** Compare wording with shell-level panel configuration file for consistency.

### `sources/desktop/plasma-desktop/po/sk/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout applet settings.
- **Important symbols/config:** Display style options, no-flag fallback, shortcut to open keyboard KCM.
- **Dependencies:** Keyboard layout service/KCM.
- **Integration role:** User control over panel indicator style and layout management entry point.
- **Risks:** Old PO revision; likely lagging new UI additions.
- **Study notes:** Keep “flag vs label” semantics explicit; this applet is heavily icon/text dependent.

### `sources/desktop/plasma-desktop/po/sk/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker application launcher widget.
- **Important symbols/config:** Favorites actions, activity scoping, general config (sorting, categories, search scope, dark mode preference), “New!” badges.
- **Dependencies:** App launcher data models, activity manager, search plugins.
- **Integration role:** Start-menu-style launcher UX and behavior customization.
- **Risks:** Mixed old/new strings in obsolete block; ensure current behavior strings are not contaminated by legacy terms.
- **Study notes:** Compare with Kickoff file to understand divergent launcher UX vocabulary.

### `sources/desktop/plasma-desktop/po/sk/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff launcher widget.
- **Important symbols/config:** Icon/label controls, list/grid toggles, sidebar position, power/session buttons, search plugin config.
- **Dependencies:** Kickoff QML views, app/system models, search infra.
- **Integration role:** Primary application launcher for many Plasma setups.
- **Risks:** Dense config terminology; mistranslation can obscure behavioral differences (hover-switching, compact mode, menu button sets).
- **Study notes:** PO is relatively current; useful baseline for modern launcher translation style.

### `sources/desktop/plasma-desktop/po/sk/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input method panel applet.
- **Important symbols/config:** Input method list orientation, custom font selection, panel icon sizing, IM context menu actions.
- **Dependencies:** Input method framework integration (e.g., FCITX/IBus-adjacent behavior via panel bridge).
- **Integration role:** Panel-side control/visibility for IM engines.
- **Risks:** Old revision date; some terminology may drift from current IM UX.
- **Study notes:** Font and orientation options are primary accessibility knobs.

### `sources/desktop/plasma-desktop/po/sk/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Layout and text display modes, wrap navigation, current desktop/activity click behavior, context actions add/remove desktops.
- **Dependencies:** Virtual desktop manager + activity manager.
- **Integration role:** Spatial navigation between workspaces and activities.
- **Risks:** Option text must clearly distinguish activity vs desktop semantics.
- **Study notes:** Tooltip pluralization strings are important for window-count accuracy.

### `sources/desktop/plasma-desktop/po/sk/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for activity manager launcher applet.
- **Important symbols/config:** Icon/title display options, tooltip prompts, “Configure Activities”.
- **Dependencies:** Activity subsystem and its KCM.
- **Integration role:** Quick entry point to activity management from panel/desktop.
- **Risks:** Small file but meaning-sensitive around “current vs generic activity icon.”
- **Study notes:** Consistency with shell activity manager strings is desirable.

### `sources/desktop/plasma-desktop/po/sk/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for Show Desktop / Minimize All applet.
- **Important symbols/config:** Toggle actions for minimize/restore and peek/unpeek; explanatory tooltips.
- **Dependencies:** Window management/compositor behaviors.
- **Integration role:** Quick workspace declutter interaction.
- **Risks:** Action polarity must be exact (restore vs minimize vs peek) to avoid wrong user expectations.
- **Study notes:** Distinguishes persistent minimize-all from temporary “peek”.

### `sources/desktop/plasma-desktop/po/sk/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Extensive localization for Task Manager applet.
- **Important symbols/config:** Appearance and behavior settings, grouping/sorting, scroll/middle-click actions, context menu window operations, media controls, pinning/activity/desktop routing.
- **Dependencies:** Window model, audio stream integration, activities/desktops, compositor capabilities.
- **Integration role:** Central multitasking surface for windows, launchers, and media-state feedback.
- **Risks:** Very high complexity and many conditional behaviors; ambiguous translations can produce incorrect mental models.
- **Study notes:** Inline warnings about compositor/tooltips are key for fallback behavior understanding.

### `sources/desktop/plasma-desktop/po/sk/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget state and actions.
- **Important symbols/config:** Emptying status, item-count plural forms, open/empty/settings actions.
- **Dependencies:** Trash backend (KIO Trash).
- **Integration role:** Simple but frequent file lifecycle control.
- **Risks:** Distinguish noun/adjective/verb forms of “Empty” carefully; historical comments show this was tricky.
- **Study notes:** Pluralization quality directly impacts status readability.

### `sources/desktop/plasma-desktop/po/sk/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet.
- **Important symbols/config:** Active app display mode, hover-open delay, filtering (desktop/activity/screen/minimized), sort modes.
- **Dependencies:** Window/task model and panel orientation context.
- **Integration role:** Alternative window switcher/list for panel or desktop.
- **Risks:** Contains one untranslated English sort value (`Alphabetically`), indicating QA gap.
- **Study notes:** Orientation constraints (“only icons on vertical panel”) are important UX guardrails.

### `sources/desktop/plasma-desktop/po/sk/plasma_runner_keys.po`
- **Purpose:** Localization for KRunner “keys” runner (shortcut discovery).
- **Important symbols/config:** Usage tip query semantics (`:q:`), formatted result label `%1 - %2`.
- **Dependencies:** KRunner framework and shortcut metadata.
- **Integration role:** Enables searching shortcuts by name/description.
- **Risks:** New file (2026) with concise strings; low surface but high discoverability impact.
- **Study notes:** Ensure `:q:` placeholder wording stays clear to users.

### `sources/desktop/plasma-desktop/po/sk/plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner action opening KWin debug console.
- **Important symbols/config:** Trigger/result text in `kwin-runner.cpp`.
- **Dependencies:** KRunner + KWin debug console availability.
- **Integration role:** Developer/power-user entry point.
- **Risks:** Very old PO revision; may miss newer runner metadata strings.
- **Study notes:** Keep terminology consistent with KWin/Plasma naming.

### `sources/desktop/plasma-desktop/po/sk/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for runners opening Plasma/KWin interactive consoles with optional script path.
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, `:q:` forms) and explanatory texts.
- **Dependencies:** KRunner, Plasma desktop console, KWin console.
- **Integration role:** Script/debug workflow shortcut from launcher.
- **Risks:** Old translation may not reflect current runner behavior or keywords expected by users.
- **Study notes:** Keyword translations are functionally critical for matching.

### `sources/desktop/plasma-desktop/po/sk/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Major localization file for Plasma shell UI: activity manager, widget explorer, panel/desktop edit mode, lockscreen, applet configuration dialogs.
- **Important symbols/config:** Panel settings axes (position/alignment/size/visibility/opacity/floating), shortcut config, wallpaper/layout controls, lockscreen controls, widget marketplace/uninstall flows.
- **Dependencies:** Core Plasma shell QML stack, widget metadata/services, lockscreen/session/power subsystems.
- **Integration role:** Defines most end-user shell management text across desktop session.
- **Risks:** Broadest blast radius; translation errors can affect accessibility, security-adjacent lockscreen prompts, and panel management comprehension.
- **Study notes:** Good canonical source for current Plasma terminology in Slovak; validate typo consistency in placeholder/status lines.

### `sources/desktop/plasma-desktop/po/sk/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entry points.
- **Important symbols/config:** Accessible “Configure Panel…” label and description.
- **Dependencies:** Panel toolbox UI plugin.
- **Integration role:** Bridge into panel configuration from toolbox affordance.
- **Risks:** Minimal scope; mostly accessibility phrasing quality.
- **Study notes:** Align wording with panel config actions in shell and panel applet PO files.

### `sources/desktop/plasma-desktop/po/sk/plasmaactivitymanager.po`
- **Purpose:** Localization for activity usage recency labels and activity switcher actions.
- **Important symbols/config:** Relative-time buckets in `sortedactivitiesmodel.cpp`, walk-through actions in `switcherbackend.cpp`.
- **Dependencies:** Activity tracking/history model and activity switcher backend.
- **Integration role:** Human-readable recency grouping in activity UIs and shortcut actions.
- **Risks:** Old PO revision; time phrasing may be stylistically outdated, and one string has a probable typo (“Použite včera”).
- **Study notes:** Relative-time pluralization is central; verify grammar for all count forms.

