# Research: sources/desktop/plasma-desktop/po/gl/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012069-855a9fd2fa44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/gl/kcm_touchpad.po`
- **Purpose:** Galician localization for the Touchpad KCM UI and runtime error/status messages (backend selection, device hotplug, save/load failures, gesture/tapping/scrolling options).
- **Important symbols/config:** Rich `msgctxt` usage for accessibility/UI semantics; many strings map to `ui/main.qml`, plus backend errors from `kcm.cpp` and X11/Wayland backend sources.
- **Dependencies:** KDE i18n pipeline (`kde-format`), KCM touchpad backend implementations, QML UI text contexts.
- **Integration role:** User-facing text layer for touchpad settings and diagnostics in Plasma System Settings.
- **Risks:** Multiple `#, fuzzy` entries and some empty `msgstr` values indicate partial translation drift after upstream string updates; very large obsolete (`#~`) history increases maintenance noise.
- **Study notes:** Prioritize unresolved pointer-device wording updates and accessibility-context consistency (`@option`, `@info`, `@label`).

## `sources/desktop/plasma-desktop/po/gl/kcm_touchscreen.po`
- **Purpose:** Galician localization for Touchscreen KCM (device selection, enable toggle, target display mapping).
- **Important symbols/config:** `kcmtouchscreen.cpp` format string `%1 - (%2,%3 %4×%5)` for display geometry; QML placeholders for no-device state.
- **Dependencies:** KCM touchscreen backend/model, QML front-end, KDE localization context handling.
- **Integration role:** Localizes touchscreen routing/enabling UX in System Settings.
- **Risks:** Contains `fuzzy` markers; `PO-Revision-Date` (2024) is much older than `POT-Creation-Date` (2026), so untranslated/new strings are likely.
- **Study notes:** Check unresolved fuzzy strings first; verify compact geometry format readability in Galician.

## `sources/desktop/plasma-desktop/po/gl/kcm_workspace.po`
- **Purpose:** Galician strings for workspace behavior KCM (click behavior, smooth scrolling, drag/drop policy, tablet mode, Plasma tooltip/OSD options).
- **Important symbols/config:** Includes many strings sourced from `.kcfg` entries (`workspaceoptions_*settings.kcfg`) and QML tooltips/usagetips.
- **Dependencies:** KDE KConfigXT (`kcfg`), Plasma/KWin settings backends, QML config UI.
- **Integration role:** Translation layer for global workspace interaction preferences.
- **Risks:** Some fuzzy entries; mixed terminology migration from “Touch Mode” to “Tablet Mode” can cause inconsistency if not fully updated.
- **Study notes:** Validate sentence-fragment contexts (“part of sentence” entries) because grammar depends on composition at runtime.

## `sources/desktop/plasma-desktop/po/gl/kcmkclock.po`
- **Purpose:** Galician localization for Date & Time KCM (set date/time, NTP setting failures, timezone updates).
- **Important symbols/config:** Strings from legacy `.ui` forms and C++ help/error text (`dtime.cpp`, `main.cpp`).
- **Dependencies:** System time services (NTP/timezone backend), privileged actions, Qt Widgets UI.
- **Integration role:** Provides localized admin-facing date/time configuration feedback.
- **Risks:** `PO-Revision-Date` (2023) is stale vs 2026 POT; likely untranslated modern additions.
- **Study notes:** Old/obsolete blocks are extensive; active strings are comparatively small and should be audited for current terminology.

## `sources/desktop/plasma-desktop/po/gl/kcmmouse.po`
- **Purpose:** Galician localization for Mouse/pointing-device KCM (device enable, handedness, acceleration, scroll behavior, extra button bindings).
- **Important symbols/config:** Backend error strings (`kcm.cpp`, `kwin_wl_backend.cpp`) plus `ui/main.qml` and `ui/bindings.qml` workflows.
- **Dependencies:** Wayland/X11 pointing backend(s), KCM infrastructure, QML UI actions.
- **Integration role:** Localizes runtime messaging and input-device behavior controls.
- **Risks:** Several fuzzy/empty translations in active UI; interaction warnings (middle-button scroll conflicts) must remain precise.
- **Study notes:** Review consistency with touchpad wording (“pointer device” terminology is now shared across modules).

## `sources/desktop/plasma-desktop/po/gl/kcmqtquicksettings.po`
- **Purpose:** Galician localization for Plasma QtQuick rendering settings KCM (scene graph backend, render loop, GL core profile force toggle).
- **Important symbols/config:** Key config keys include `kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`; strong warning banner about desktop breakage.
- **Dependencies:** Plasma QtQuick runtime and rendering backend selection (OpenGL/Software/Vulkan/Automatic).
- **Integration role:** Localized advanced troubleshooting/performance settings UI.
- **Risks:** High-impact strings; mistranslation can mislead users into destabilizing their desktop.
- **Study notes:** Keep terminology exact (“Render Loop”, “Core Profile”, “Force”) due to technical precision needs.

## `sources/desktop/plasma-desktop/po/gl/knetattach.po`
- **Purpose:** Galician localization for Network Folder Wizard (WebDAV, SSH/FISH, FTP, SMB attach flow).
- **Important symbols/config:** Wizard-page labels and protocol-specific guidance; connect/save actions and connection failure status.
- **Dependencies:** KIO network protocols and wizard UI.
- **Integration role:** Localizes remote-folder onboarding in Plasma file integration.
- **Risks:** Instructional strings are protocol-specific; any ambiguity can produce wrong server/path/port input.
- **Study notes:** Verify consistency for “Save & Connect” action text and protocol naming across steps.

## `sources/desktop/plasma-desktop/po/gl/org.kde.plasma.emojier.po`
- **Purpose:** Galician localization for Emoji Selector applet/app (search, history, categories, skin tones, variant picker, copy actions).
- **Important symbols/config:** Category names from `emojicategory.cpp`; rich QML action contexts and placeholders.
- **Dependencies:** Plasma emoji UI, clipboard actions, category/variant model.
- **Integration role:** User-facing text for emoji browsing and insertion workflow.
- **Risks:** Many active entries still empty/fuzzy (skin tone labels, variant titles, “no matching emoji found”); affects discoverability/accessibility.
- **Study notes:** Prioritize untranslated action labels and placeholders, since they are high-frequency UI entry points.

## `sources/desktop/plasma-desktop/po/gl/plasma-desktop-sddm-theme.po`
- **Purpose:** Galician localization for Plasma SDDM login theme (username/password placeholders, power actions, session/layout selectors, error states).
- **Important symbols/config:** QML files `Main.qml`, `Login.qml`, button contexts include accessibility-oriented metadata.
- **Dependencies:** SDDM theme runtime + Plasma session/power hooks.
- **Integration role:** Localizes authentication and session selection on login screen.
- **Risks:** Security-critical UX; unclear translations on login failure, username/password prompts, and shutdown actions can cause user error.
- **Study notes:** Ensure consistent capitalization/action style for “Log in/Log In” variants and power-state terminology.

## `sources/desktop/plasma-desktop/po/gl/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Galician localization for Desktop containment/folder view widget configuration and context menus.
- **Important symbols/config:** Broad coverage of config pages (`Location`, `Icons`, `Filter`), folder model actions, sort/arrange options, preview plugins.
- **Dependencies:** Plasma desktop containment, foldermodel/viewpropertiesmenu C++ backend, QML config stack.
- **Integration role:** Main localization surface for desktop icon/folder behavior and desktop-context actions.
- **Risks:** Very large file with many fuzzy updates; sentence-fragment and menu taxonomy inconsistencies can degrade UX.
- **Study notes:** Validate newly added typing behavior strings and sort alignment terminology against existing desktop icon vocabulary.

## `sources/desktop/plasma-desktop/po/gl/plasma_applet_org.kde.panel.po`
- **Purpose:** Galician localization for panel edit overlay actions (remove/configure/alternatives/spacer sizing).
- **Important symbols/config:** `ConfigOverlay.qml` menu/action strings; panel-edit entry-point accessibility text in `main.qml`.
- **Dependencies:** Plasma panel edit mode and widget manipulation UI.
- **Integration role:** Localizes panel customization interactions.
- **Risks:** Sparse but high-visibility strings; fuzzy tags suggest recent context annotation changes not fully confirmed.
- **Study notes:** Confirm consistency with other applets’ “Configure…” and “Remove” wording.

## `sources/desktop/plasma-desktop/po/gl/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Galician localization for keyboard layout applet config (display style, flag/no-flag handling, shortcut to keyboard KCM).
- **Important symbols/config:** Config pages and placeholders in `qml/config*.qml`.
- **Dependencies:** Keyboard layout service/apply logic plus applet config UI.
- **Integration role:** Localized configuration and status text for panel keyboard-layout indicator.
- **Risks:** Stale translation date vs newer POT; likely pending context updates.
- **Study notes:** Keep “No flag available” short as requested by context note.

## `sources/desktop/plasma-desktop/po/gl/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Galician localization for Kicker application menu widget.
- **Important symbols/config:** Favorites/activity actions in `code/tools.js`, large `ConfigGeneral.qml` settings surface, “new app” badges, menu/search statuses.
- **Dependencies:** Kicker applet models for apps/files/places and Plasma menu UI.
- **Integration role:** Localization for alternate application launcher UX.
- **Risks:** Several newly added strings are untranslated (e.g., dark mode option/help, no-matches statuses in places); stale revision (2023) vs 2026 POT.
- **Study notes:** Audit all empty `msgstr` in active sections, especially discoverability cues and accessibility descriptions.

## `sources/desktop/plasma-desktop/po/gl/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Galician localization for Kickoff launcher (icon/text label config, sidebar behavior, favorites/app grids, power/session buttons, places/history).
- **Important symbols/config:** Extensive context-rich strings in `ConfigGeneral.qml`, representation delegates, and action menus.
- **Dependencies:** Kickoff UI models, KRunner/plugin search integration, panel orientation behavior.
- **Integration role:** Primary app launcher localization for many Plasma setups.
- **Risks:** Some fuzzy entries; mixed punctuation/capitalization across legacy and new strings can fragment UX.
- **Study notes:** Validate sidebar-position and button-group sentence fragments, since runtime composition is context-sensitive.

## `sources/desktop/plasma-desktop/po/gl/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Galician localization for input method panel applet (IM list orientation, font choice, panel icon scaling, context menu actions).
- **Important symbols/config:** `ConfigAppearance.qml`, `ContextMenu.qml`, missing-label placeholder in `main.qml`.
- **Dependencies:** Input method framework integration (e.g., fcitx/ibus via panel interface), Plasma applet UI.
- **Integration role:** Localization for IM switching/control surface.
- **Risks:** Some fuzzy entries and empty new-format placeholders; UI clarity depends on concise action naming.
- **Study notes:** Ensure font selection summary `%1 %2 pt` reads naturally and consistently.

## `sources/desktop/plasma-desktop/po/gl/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Galician localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Config options for layout/text display/navigation behavior; runtime tooltip counts and context-menu actions for desktop/activity management.
- **Dependencies:** Virtual desktop manager, activities subsystem, pager QML.
- **Integration role:** Localized control/feedback for workspace navigation.
- **Risks:** Fuzzy tags on many context-labeled strings; number/plural tooltip phrasing must remain grammatically correct.
- **Study notes:** Recheck “Selecting current …” sentence-completion entries for both activity and virtual desktop modes.

## `sources/desktop/plasma-desktop/po/gl/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Galician localization for the “Show Activity Manager” applet and its appearance options.
- **Important symbols/config:** Icon/title display toggles, tooltips with current activity name, configure-activities action.
- **Dependencies:** Plasma activities manager and applet shell integration.
- **Integration role:** Localized quick access point to activity management.
- **Risks:** Minor fuzzy markers; low volume but high visibility in panel/tooltips.
- **Study notes:** Keep tooltip/subtext distinction clear (“what it is” vs “what click does”).

## `sources/desktop/plasma-desktop/po/gl/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Galician localization for Show Desktop / Minimize All applet.
- **Important symbols/config:** Two controller modes (`MinimizeAllController`, `PeekController`) with distinct action and subtitle semantics.
- **Dependencies:** Window management actions from Plasma/KWin.
- **Integration role:** Localizes desktop reveal/minimize behavior affordances.
- **Risks:** Action pair semantics (“Peek” vs “Minimize”) can be confused if translated too similarly.
- **Study notes:** Verify accessibility label wording for active indicator remains understandable to screen readers.

## `sources/desktop/plasma-desktop/po/gl/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Galician localization for Task Manager applet, including behavior/appearance config, context menu window actions, media controls, tooltips.
- **Important symbols/config:** Very broad symbol surface (`backend.cpp`, multiple QML files), many contextual sentence fragments and action labels.
- **Dependencies:** KWin window/task data, media session controls, activities/desktops, panel behavior.
- **Integration role:** Core task-switching and window-management localization.
- **Risks:** Large file with many nuanced action strings; mistranslations can change perceived behavior (grouping, scroll behavior, minimize/restore semantics). Contains some new untranslated entries.
- **Study notes:** Prioritize consistency across menu, tooltip, and config for the same concept (`Mute`, grouping, desktop/activity scope).

## `sources/desktop/plasma-desktop/po/gl/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Galician localization for Trash widget status and actions.
- **Important symbols/config:** Compact states in `main.qml` (emptying/count/empty) and actions (`Open`, `Empty`, settings).
- **Dependencies:** Trash KIO backend/state updates.
- **Integration role:** Localizes desktop/panel trash affordance.
- **Risks:** Low complexity; plural handling correctness is the key quality point.
- **Study notes:** Ensure status punctuation/style matches other Plasma widget status lines.

## `sources/desktop/plasma-desktop/po/gl/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Galician localization for Window List applet (active app display mode, hover-open behavior, window filtering/sorting).
- **Important symbols/config:** `ConfigGeneral.qml` introduces multiple new options with spinbox/listbox labels and scope filters.
- **Dependencies:** Window model from KWin/Plasma task data, panel/desktop embedding behavior.
- **Integration role:** Localized window list widget configuration and empty-state text.
- **Risks:** Many active `msgstr` are empty, including core options; strong candidate for incomplete localization.
- **Study notes:** Translate new filtering/sorting strings first; they are needed for usable config UX.

## `sources/desktop/plasma-desktop/po/gl/plasma_runner_kwin.po`
- **Purpose:** Galician localization for KRunner action opening KWin debug console.
- **Important symbols/config:** Short command/action/help strings in `kwin-runner.cpp`.
- **Dependencies:** KRunner plugin framework and KWin debug console availability.
- **Integration role:** Localizes developer/debug command discoverability in KRunner.
- **Risks:** Very old revision (2016) against 2025 POT; minimal scope but likely outdated metadata.
- **Study notes:** Confirm terminology consistency with newer “interactive console” runner strings elsewhere.

## `sources/desktop/plasma-desktop/po/gl/plasma_runner_plasma-desktop.po`
- **Purpose:** Galician localization for KRunner keywords/actions opening Plasma/KWin interactive consoles with script path support.
- **Important symbols/config:** Keyword tokens (`desktop console`, `wm console`, variants with `:q:`), help text describing path argument behavior.
- **Dependencies:** KRunner parser/trigger matching and console components.
- **Integration role:** Localization of developer-oriented command triggers in launcher/search.
- **Risks:** Old revision (2017) vs 2025 POT; keyword translations may affect discoverability if inconsistent with user expectations.
- **Study notes:** Treat keyword strings carefully; changing them impacts command matching semantics, not just display text.

