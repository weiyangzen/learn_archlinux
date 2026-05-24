# Research: sources/desktop/plasma-desktop/po/et/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012044-0e20dafe267a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/et/kcmmouse.po`
- **Purpose:** Estonian localization for the Pointer Device KCM (mouse/trackball settings), including backend errors and QML UI labels/tooltips.
- **Important symbols/config:** References `kcm.cpp`, Wayland backend (`kwin_wl_backend.cpp`), and QML pages (`ui/main.qml`, `ui/bindings.qml`) for extra buttons, acceleration, scrolling, and device enablement.
- **Dependencies:** KCM backend selection, device hotplug/disconnect handling, Wayland input stack, QML UI context comments (`@action`, `@label`, `@info`).
- **Integration role:** User-facing translations for System Settings → Mouse; directly impacts usability and error clarity.
- **Risks:** Many empty/fuzzy entries and old `PO-Revision-Date` (2020) vs recent POT (2026) imply stale localization; typo in existing translation (`Palunn`) indicates QA debt.
- **Study notes:** High-value review areas are new strings around “extra mouse buttons”, accessibility context labels, and technical warnings (latency/gesture behavior).

### FILE: `sources/desktop/plasma-desktop/po/et/kcmqtquicksettings.po`
- **Purpose:** Localization for Plasma QtQuick rendering settings KCM.
- **Important symbols/config:** `kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`; options include Automatic/OpenGL/Software/Vulkan.
- **Dependencies:** QtQuick scene graph and render loop runtime behavior.
- **Integration role:** Advanced desktop rendering tuning UI with explicit safety warning text.
- **Risks:** Strong warning string changed upstream; fuzzy translation may dilute “can break your desktop” severity. “Vulkan” untranslated.
- **Study notes:** Validate consistency with current KDE terminology for rendering backends and risk messaging.

### FILE: `sources/desktop/plasma-desktop/po/et/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB mount shortcuts).
- **Important symbols/config:** Wizard pages in `knetattach.ui`; action labels `Save && Connect`, connection-type-specific instruction strings.
- **Dependencies:** KIO network protocols and wizard flow from `knetattach.cpp`.
- **Integration role:** User setup path for persistent remote folder entries in KDE.
- **Risks:** PO is very old (2011) vs POT 2025; newer UX strings may be missing; protocol guidance text accuracy is important.
- **Study notes:** Check protocol capitalization and consistency (“WebFolder”, “Secure shell”) with modern KDE UI language.

### FILE: `sources/desktop/plasma-desktop/po/et/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Emoji Selector applet/app.
- **Important symbols/config:** `CategoryPage.qml`, `Emojier.qml`, `emojicategory.cpp`; skin-tone variants, history clear, copy actions, search/empty-state strings.
- **Dependencies:** QML emoji picker UI, clipboard feedback, category model.
- **Integration role:** Provides localized emoji browsing and insertion workflow.
- **Risks:** Many untranslated new strings (skin tone labels, variant selector, copy menu items), likely degrading UX.
- **Study notes:** Prioritize recent/empty/search states and action strings because they are high-frequency interactions.

### FILE: `sources/desktop/plasma-desktop/po/et/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Large localization surface for desktop containment/folder view widget.
- **Important symbols/config:** Config pages (`ConfigLocation`, `ConfigIcons`, `ConfigFilter`, `ConfigOverlay`), file operations (`foldermodel.cpp`), view menus (`viewpropertiesmenu.cpp`).
- **Dependencies:** Plasma folder plugin, file manager actions, desktop icon layout/sorting/preview systems.
- **Integration role:** Core desktop icon/folder behavior and its configuration UI.
- **Risks:** Heavy fuzzy/untranslated set in actively evolving areas (accessibility text, context menus, warnings); broad regression impact.
- **Study notes:** Focus on new accessibility contexts and safety strings (“many files can cause performance issues”, missing link target notifications).

### FILE: `sources/desktop/plasma-desktop/po/et/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for panel applet editing overlay actions.
- **Important symbols/config:** `ConfigOverlay.qml`, `main.qml`; widget removal/configure/alternatives and spacer settings.
- **Dependencies:** Panel edit-mode controls and widget host interactions.
- **Integration role:** Essential text for panel customization interactions.
- **Risks:** Several untranslated strings (spacer width/flexible size/accessibility descriptions).
- **Study notes:** Verify concise action wording; these strings are context-menu critical.

### FILE: `sources/desktop/plasma-desktop/po/et/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker application launcher.
- **Important symbols/config:** `ConfigGeneral.qml`, `DashboardRepresentation.qml`, delegates and menu representation; favorites, recent/often-used categories, search behavior, dark-mode preference.
- **Dependencies:** Launcher model, activities integration, app metadata, KRunner/search plugins.
- **Integration role:** Main start-menu experience for one launcher variant.
- **Risks:** Numerous fuzzy/new untranslated strings (new-app badges, accessibility labels, dark-mode option), affecting discoverability/accessibility.
- **Study notes:** Compare with Kickoff strings to keep cross-launcher terminology aligned.

### FILE: `sources/desktop/plasma-desktop/po/et/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff launcher UI and configuration.
- **Important symbols/config:** Icon/menu label controls, sidebar position, favorites layout, leave/power button grouping, plugin configuration.
- **Dependencies:** App launcher backend, panel orientation constraints, system/session actions.
- **Integration role:** Default launcher path in many Plasma setups.
- **Risks:** Significant untranslated/fuzzy new accessibility and configurability strings; vertical-panel constraints need clear translation.
- **Study notes:** Validate action verbs and sentence fragments that are combined dynamically (“Show favorites: In a grid/list”).

### FILE: `sources/desktop/plasma-desktop/po/et/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input-method panel applet.
- **Important symbols/config:** Appearance config (`ConfigAppearance.qml`), font chooser, icon sizing policy, context menu IM actions.
- **Dependencies:** IM framework bridge, panel embedding behavior.
- **Integration role:** Input method status/control in Plasma panel.
- **Risks:** Some fuzzy and untranslated modern labels; old legacy/deprecated history in file may mask current scope.
- **Study notes:** Check font-related phrasing and panel-size scaling options for clarity.

### FILE: `sources/desktop/plasma-desktop/po/et/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager widget.
- **Important symbols/config:** Layout mode, text display mode, wrap navigation, context menu desktop/activity actions.
- **Dependencies:** Virtual desktop manager, activities service, pager QML tooltip summaries.
- **Integration role:** Workspace navigation UI.
- **Risks:** New context/menu/accessibility strings partly fuzzy; plural tooltip strings are user-visible and sensitive.
- **Study notes:** Verify “activity vs desktop” conditional text remains semantically correct in Estonian.

### FILE: `sources/desktop/plasma-desktop/po/et/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for activity-manager launcher applet.
- **Important symbols/config:** Appearance options (current icon vs generic icon, show activity name), tooltip and context action.
- **Dependencies:** Plasma Activities subsystem and KCM entrypoint.
- **Integration role:** Quick access to activity switching/management.
- **Risks:** Small file but includes fuzzy entries; wrong nuance can mislead icon/title behavior.
- **Study notes:** Keep wording consistent with pager/activity manager components.

### FILE: `sources/desktop/plasma-desktop/po/et/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for Show Desktop / Minimize All behavior.
- **Important symbols/config:** `MinimizeAllController.qml`, `PeekController.qml`; toggle labels and tooltips.
- **Dependencies:** Window manager actions (minimize/restore/peek).
- **Integration role:** Core desktop visibility control from panel.
- **Risks:** Accessibility label strings are fuzzy and important for screen readers.
- **Study notes:** Distinguish persistent minimize-all vs temporary peek semantics in translation.

### FILE: `sources/desktop/plasma-desktop/po/et/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for Task Manager applet (largest panel workflow surface).
- **Important symbols/config:** `ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `ToolTipInstance.qml`, backend recents strings.
- **Dependencies:** Window/task model, audio stream controls, virtual desktops/activities, media control integration.
- **Integration role:** Primary window switching and app lifecycle control UI.
- **Risks:** Many new untranslated strings (audio mute toggles, scrolling behavior modes, side-by-side preview fallbacks, accessibility/usage tips); high user impact.
- **Study notes:** Prioritize dynamic sentence fragments and context-sensitive menu items to avoid grammar mismatch in assembled UI strings.

### FILE: `sources/desktop/plasma-desktop/po/et/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash applet status/actions.
- **Important symbols/config:** Status states (`Emptying…`, count pluralization), actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** Trash model state and action hooks.
- **Integration role:** Quick trash monitoring/management widget.
- **Risks:** Old translation base (2016) with newer punctuation/ellipsis conventions; status clarity matters.
- **Study notes:** Validate plural behavior and action verb consistency with Dolphin/KIO trash dialogs.

### FILE: `sources/desktop/plasma-desktop/po/et/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet configuration and empty states.
- **Important symbols/config:** Active-app display mode, hover-open delay, filtering by desktop/activity/screen/minimized, sorting strategy.
- **Dependencies:** Window model and panel orientation constraints.
- **Integration role:** Alternative to Task Manager for window switching.
- **Risks:** Many strings still untranslated (including basic config labels), likely incomplete localization coverage.
- **Study notes:** Confirm UI constraints text (“vertical panel”, “not applicable on desktop”) is explicit and concise.

### FILE: `sources/desktop/plasma-desktop/po/et/plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner action opening KWin debug console.
- **Important symbols/config:** `kwin-runner.cpp` trigger/action description.
- **Dependencies:** KRunner plugin + KWin debug console availability.
- **Integration role:** Developer/support workflow shortcut.
- **Risks:** Minimal; mostly stable two-string scope.
- **Study notes:** Ensure “KWin” capitalization consistency (“Kwini” appears elsewhere in older translations).

### FILE: `sources/desktop/plasma-desktop/po/et/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for KRunner keywords opening Plasma/KWin interactive consoles with script paths.
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, variants with `:q:`), action descriptions.
- **Dependencies:** KRunner parser and interactive console tools.
- **Integration role:** Advanced scripting/debug entrypoints from launcher.
- **Risks:** Keyword translations are functional triggers; altering them can break discoverability or expected behavior.
- **Study notes:** Confirm whether keywords should remain English for compatibility or be localized by project policy.

### FILE: `sources/desktop/plasma-desktop/po/et/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Major shell-level localization covering desktop shell, panel configuration, widget explorer, lockscreen, activity manager, and applet config framework.
- **Important symbols/config:** Extensive QML surface: panel position/alignment/visibility/opacity/floating, widget lifecycle (install/uninstall), lockscreen controls, configuration dialogs and accessibility labels.
- **Dependencies:** Plasma shell runtime, KCMs, activities, lockscreen auth flows, widget marketplace.
- **Integration role:** Central UX text layer for desktop shell behavior and editing mode.
- **Risks:** Very high due to breadth and age mismatch (PO 2020 vs POT 2026); many untranslated/fuzzy strings in security-sensitive and accessibility-sensitive areas (unlocking, focus shortcuts, panel settings).
- **Study notes:** Prioritize lockscreen and panel settings terminology, then widget explorer actions and accessibility strings.

### FILE: `sources/desktop/plasma-desktop/po/et/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entrypoint.
- **Important symbols/config:** `Configure Panel…` accessible name and description (`Open Panel configuration ui`).
- **Dependencies:** Panel toolbox QML.
- **Integration role:** Gateway text into panel configuration mode.
- **Risks:** Small scope; accessibility description currently untranslated.
- **Study notes:** Align wording with shell/panel config strings for consistency.

### FILE: `sources/desktop/plasma-desktop/po/et/plasmaactivitymanager.po`
- **Purpose:** Localization for activity manager time-relative labels and activity switching actions.
- **Important symbols/config:** `sortedactivitiesmodel.cpp` relative-time buckets (moment/minute/hour/day/month/year), `switcherbackend.cpp` walk-through actions.
- **Dependencies:** Activity usage history model and shortcut backend.
- **Integration role:** Human-readable recency and navigation feedback across activity UI.
- **Risks:** Relative-time pluralization/grammar correctness is critical; old PO date suggests possible terminology drift.
- **Study notes:** Verify consistency with broader KDE relative-time phrasing and plural forms in Estonian.

