# Research: sources/desktop/plasma-desktop/po/eu/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012049-629137c73c9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/eu/kcm_touchscreen.po`
- **Purpose:** Basque localization for the Touchscreen KCM UI (device enablement, target display mapping, empty-state text).
- **Important symbols/config:** `kcmtouchscreen.cpp` labels (`Automatic`, display format `%1 - (%2,%3 %4×%5)`), `ui/main.qml` fields (`Device`, `Enabled`, `Target display`).
- **Dependencies/integration:** Bound to Plasma System Settings Touchscreen module (C++ backend + QML frontend); consumed by KDE i18n runtime.
- **Risks:** Small file but core UX strings; placeholder formatting must stay exact (`%1..%5`, multiplication sign) to avoid runtime formatting issues.
- **Study notes:** Good reference for display-selection wording and empty-device messaging conventions.

## `sources/desktop/plasma-desktop/po/eu/kcm_workspace.po`
- **Purpose:** Basque localization for Workspace behavior settings (clicking, scrolling, drag-and-drop, tablet mode, Plasma tooltip/OSD options).
- **Important symbols/config:** Dense `ui/main.qml` coverage plus `.kcfg` keys (`singleClick`, `dndBehavior`, `smoothScroll`, `tabletMode`, `primarySelection`, OSD/tooltip toggles).
- **Dependencies/integration:** Integrates with Plasma shell behavior, KWin settings, Wayland primary selection, and KDE globals config.
- **Risks:** Multiple `#, fuzzy` entries and at least one empty translation (`In Tablet Mode...`) indicate incomplete or stale translations; semantic rename “Touch Mode”→“Tablet Mode” may cause mismatch if not fully updated.
- **Study notes:** High-impact file for interaction behavior terminology; verify fuzzy strings before release.

## `sources/desktop/plasma-desktop/po/eu/kcmkclock.po`
- **Purpose:** Basque localization for Date & Time KCM (system time/date, timezone, NTP-related errors).
- **Important symbols/config:** UI form labels from `dateandtime.ui`, error strings in `main.cpp` (`Unable to set current time/timezone/NTP settings`), explanatory text in `dtime.cpp`.
- **Dependencies/integration:** Touches privileged operations (system clock/timezone), likely polkit/systemd timedate services via backend.
- **Risks:** `PO-Revision-Date` (2023) is far behind `POT-Creation-Date` (2026), so untranslated/new strings are likely.
- **Study notes:** Useful for privilege/error-path wording; old obsolete entries show historical feature drift.

## `sources/desktop/plasma-desktop/po/eu/kcmmouse.po`
- **Purpose:** Basque localization for Pointer Device KCM (mouse/trackball behavior, acceleration, scrolling, extra buttons).
- **Important symbols/config:** Backend failures (`kcm.cpp`, `kwin_wl_backend.cpp`), QML settings for device enablement, handedness, speed, acceleration, middle-button emulation, button bindings.
- **Dependencies/integration:** Depends on input backend selection (notably Wayland/KWin backend), hardware hotplug events, and per-device configuration dialogs.
- **Risks:** Error-heavy strings suggest many runtime failure paths; mistranslation can hinder troubleshooting. Large obsolete block indicates major UI evolution.
- **Study notes:** Good map of device lifecycle events (connect/disconnect/load/save failure) and advanced interaction options.

## `sources/desktop/plasma-desktop/po/eu/kcmqtquicksettings.po`
- **Purpose:** Basque localization for advanced QtQuick rendering settings used by Plasma.
- **Important symbols/config:** `kcfg_SceneGraphBackend` (`Automatic`, `Open GL`, `Software`, `Vulkan`), `kcfg_RenderLoop` (`Basic`, `Threaded`), `kcfg_ForceGlCoreProfile`.
- **Dependencies/integration:** Directly tied to Qt Quick scene graph/render loop runtime behavior.
- **Risks:** Warning text explicitly says misconfiguration can break desktop; translation clarity is safety-critical.
- **Study notes:** Small but high-risk KCM; excellent target for terminology consistency around rendering backends.

## `sources/desktop/plasma-desktop/po/eu/knetattach.po`
- **Purpose:** Basque localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB remote folder setup).
- **Important symbols/config:** Protocol-specific setup prompts, wizard page labels, `Save & Connect`/`Connect`, server/port/user/folder/encoding/encryption fields.
- **Dependencies/integration:** Integrates with KDE I/O stack and remote protocols via KIO slaves.
- **Risks:** Very old translation revision (2014) versus newer POT; likely outdated coverage for newer strings.
- **Study notes:** Good reference for protocol-specific onboarding copy and remote mount naming patterns.

## `sources/desktop/plasma-desktop/po/eu/org.kde.plasma.emojier.po`
- **Purpose:** Basque localization for Emoji Selector applet/app.
- **Important symbols/config:** Search, history clear, skin tone selection, variant picker, copy actions, category names (Smileys, People, Flags, etc.).
- **Dependencies/integration:** QML UI + emoji data/category backend; clipboard integration; recent-history store.
- **Risks:** Some `fuzzy` markers around updated labels (e.g., search/button text, skin tone format) may cause inconsistent UX.
- **Study notes:** Strong example of accessibility contexts (`@action`, `@label`, `@title`) in modern Plasma QML.

## `sources/desktop/plasma-desktop/po/eu/plasma-desktop-sddm-theme.po`
- **Purpose:** Basque localization for Plasma SDDM login theme.
- **Important symbols/config:** Login fields/buttons, power actions (`Sleep`, `Restart`, `Shut Down`, `Hibernate`), layout/session selectors, caps lock/login failed status.
- **Dependencies/integration:** Used by SDDM greeter QML; interacts with session chooser, keyboard layout, virtual keyboard.
- **Risks:** Authentication/power labels are critical-path strings; ambiguity here directly impacts login usability.
- **Study notes:** Compact but security- and accessibility-sensitive translation surface.

## `sources/desktop/plasma-desktop/po/eu/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Basque localization for desktop containment/folder view applet configuration and context menus.
- **Important symbols/config:** Location/icons/filter pages, file pattern/type filtering, sorting/alignment/view mode, preview plugin controls, folder model actions (trash, restore, properties).
- **Dependencies/integration:** Tightly coupled to Folder View plugin, KIO file ops, desktop containment configuration UI.
- **Risks:** Very large and feature-dense; mistranslations can break discoverability of destructive actions (`Empty Trash`, `Move to Trash`) or sort/filter semantics.
- **Study notes:** Central file for desktop file-management UX vocabulary in Plasma.

## `sources/desktop/plasma-desktop/po/eu/plasma_applet_org.kde.panel.po`
- **Purpose:** Basque localization for panel applet overlay actions and spacer controls.
- **Important symbols/config:** Widget context actions (`Remove`, `Configure`, `Show Alternatives`), spacer width and flexible sizing.
- **Dependencies/integration:** Panel edit mode overlay components.
- **Risks:** Small scope, but action labels affect edit-mode correctness.
- **Study notes:** Companion to larger shell/panel configuration files; focused on in-place widget manipulation.

## `sources/desktop/plasma-desktop/po/eu/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Basque localization for keyboard layout applet config UI.
- **Important symbols/config:** Display style, missing-flag placeholder, layouts button opening `kcm_keyboard`.
- **Dependencies/integration:** Keyboard layout applet + keyboard KCM.
- **Risks:** Contains fuzzy/obsolete transition from “Show flag” style; potential mismatch with current display options.
- **Study notes:** Small but useful for icon-vs-label display terminology.

## `sources/desktop/plasma-desktop/po/eu/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Basque localization for Kicker application launcher.
- **Important symbols/config:** Favorites actions, activity scoping, app display formats, category toggles (recent/often used apps/files/places), search expansion, dark mode preference, “New!” badges.
- **Dependencies/integration:** Launcher model, activities system, search plugins/history/favorites.
- **Risks:** Several fuzzy/new strings (notably newly-installed highlighting and recent/often used places); potential inconsistency with Kickoff.
- **Study notes:** Important for comparing legacy launcher variants and feature parity language.

## `sources/desktop/plasma-desktop/po/eu/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Basque localization for Kickoff launcher.
- **Important symbols/config:** Icon/label customization, app display mode, compact list style, new-app highlighting, sidebar behavior/position, favorites/application layout mode, power/session button sets.
- **Dependencies/integration:** Kickoff QML frontend, search plugins, user settings, session/power actions.
- **Risks:** Multiple fuzzy updates around “newly-installed” terminology; launcher is high-traffic UI.
- **Study notes:** Rich source for modern launcher UX and accessibility string patterns.

## `sources/desktop/plasma-desktop/po/eu/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Basque localization for input method panel applet.
- **Important symbols/config:** Input method list orientation, custom font picker, panel icon size behavior, context menu actions (`Configure Input Method`, `Reload Config`, `Exit Input Method`).
- **Dependencies/integration:** IM framework integration (e.g., panel provided by input method daemon) plus panel embedding.
- **Risks:** Operational actions (reload/exit) must remain unambiguous; wrong wording may disrupt IM workflow.
- **Study notes:** Good reference for typography/config wording in compact applets.

## `sources/desktop/plasma-desktop/po/eu/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Basque localization for virtual desktop/activity pager.
- **Important symbols/config:** Window outlines/icons toggles, screen filtering, wrap navigation, layout orientation, text display mode, behavior when selecting current desktop/activity.
- **Dependencies/integration:** KWin virtual desktops and Plasma activities.
- **Risks:** Option text is behaviorally subtle; mistranslation could invert expected navigation/actions.
- **Study notes:** Useful mapping between desktop/activity dual-mode wording.

## `sources/desktop/plasma-desktop/po/eu/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Basque localization for the applet/button opening Activity Manager.
- **Important symbols/config:** Icon mode (current vs generic activity icon), title visibility, tooltips, configure activities action.
- **Dependencies/integration:** Plasma activities subsystem and activity manager UI.
- **Risks:** Minimal scope; correctness mainly around activity naming/context.
- **Study notes:** Good lightweight activity-related terminology reference.

## `sources/desktop/plasma-desktop/po/eu/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Basque localization for Show Desktop / Minimize All behavior applet.
- **Important symbols/config:** Toggle actions (`Minimize All Windows`/`Restore Windows`), Peek mode controls and tooltips.
- **Dependencies/integration:** Window manager actions for minimizing/restoring/peeking.
- **Risks:** Opposite-state actions must stay clearly distinguishable.
- **Study notes:** Small file, but state-dependent labels are important for accessibility.

## `sources/desktop/plasma-desktop/po/eu/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Basque localization for Task Manager applet (appearance, grouping/sorting, context menu, media controls, filtering, behaviors).
- **Important symbols/config:** Extensive behavior matrix in `ConfigBehavior.qml`, preview/media toggles in `ConfigAppearance.qml`, rich window/task context actions in `ContextMenu.qml`, tooltip/volume interactions.
- **Dependencies/integration:** KWin window model, activities/desktops, media session controls, recent files/places data.
- **Risks:** Very large and interaction-heavy; mistranslations can alter user understanding of grouping, click/middle-click/scroll behavior, and window-management actions.
- **Study notes:** Core source for Plasma task/workflow semantics and accessibility phrasing.

## `sources/desktop/plasma-desktop/po/eu/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Basque localization for Trash widget status and menu actions.
- **Important symbols/config:** State text (`Emptying…`, item count pluralization, `Empty`), actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies/integration:** Trash backend state notifications and file operations.
- **Risks:** Destructive action labels must be clear; pluralization correctness matters for status clarity.
- **Study notes:** Concise but user-critical file for safety language.

## `sources/desktop/plasma-desktop/po/eu/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Basque localization for Window List applet configuration and empty-state UI.
- **Important symbols/config:** Active app display mode (icon/name), hover-open delay, window filters (desktop/activity/screen/minimized), sort modes.
- **Dependencies/integration:** Window model from KWin and panel/desktop placement context.
- **Risks:** Behavior text depends on panel orientation and containment type; guidance strings are important to avoid confusion.
- **Study notes:** Useful contrast against Task Manager for simpler window-selection workflows.

## `sources/desktop/plasma-desktop/po/eu/plasma_runner_keys.po`
- **Purpose:** Basque localization for KRunner plugin that searches keyboard shortcuts.
- **Important symbols/config:** Usage tip explaining query matching `:q:`, combined label format `%1 - %2`.
- **Dependencies/integration:** KRunner + shortcut metadata sources.
- **Risks:** Query-help text must remain precise for discoverability.
- **Study notes:** Small, focused runner docstring-style translation.

## `sources/desktop/plasma-desktop/po/eu/plasma_runner_kwin.po`
- **Purpose:** Basque localization for KRunner command opening KWin debug console.
- **Important symbols/config:** Action and description strings in `kwin-runner.cpp`.
- **Dependencies/integration:** KRunner invoking KWin debug tooling.
- **Risks:** Very old PO revision (2018) suggests potential lag against current POT/runner behavior.
- **Study notes:** Minimal scope; maintenance age is the main concern.

## `sources/desktop/plasma-desktop/po/eu/plasma_runner_plasma-desktop.po`
- **Purpose:** Basque localization for KRunner keywords/actions opening Plasma/KWin interactive consoles, optionally with script paths.
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, variants with `:q:`), action descriptions.
- **Dependencies/integration:** KRunner + Plasma desktop scripting console + KWin console.
- **Risks:** Old revision (2014) likely misses newer wording updates; keyword accuracy is critical for command matching.
- **Study notes:** Useful for understanding runner keyword localization constraints.

## `sources/desktop/plasma-desktop/po/eu/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Basque localization for the main Plasma shell desktop package (activity manager, widget explorer, configuration dialogs, panel settings, lock screen, edit mode).
- **Important symbols/config:** Massive coverage across `contents/configuration/*`, `contents/explorer/*`, `contents/lockscreen/*`, `contents/activitymanager/*`; includes panel positioning/visibility/opacity/floating, widget install/uninstall flows, shortcut config, and lockscreen controls.
- **Dependencies/integration:** Central integration point across Plasma shell, activities, panels, widgets, lockscreen auth UX, plugin management.
- **Risks:** Largest high-impact file; any regression affects core shell usability. Contains fuzzy/new badge terminology updates and many action-critical strings.
- **Study notes:** Primary reference for Plasma shell UI vocabulary and end-to-end configuration language.

## `sources/desktop/plasma-desktop/po/eu/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Basque localization for panel toolbox entry point.
- **Important symbols/config:** “Configure Panel…” accessible name/description.
- **Dependencies/integration:** Panel toolbox button in shell UI.
- **Risks:** Tiny file; accessibility wording is the key quality point.
- **Study notes:** Minimal but tied to first-step discoverability of panel config.

## `sources/desktop/plasma-desktop/po/eu/plasmaactivitymanager.po`
- **Purpose:** Basque localization for activity manager backend relative-time labels and activity-switch actions.
- **Important symbols/config:** Humanized “used X ago” strings (months/days/hours/minutes) and “Walk through activities” actions.
- **Dependencies/integration:** Activity sorting model and switcher backend.
- **Risks:** Old revision (2018) vs newer POT suggests likely stale coverage; relative-time phrasing needs plural precision.
- **Study notes:** Good for time-ago phrasing consistency in activity UX.

