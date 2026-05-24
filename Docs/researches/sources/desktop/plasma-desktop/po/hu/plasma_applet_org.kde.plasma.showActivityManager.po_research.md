# Research: sources/desktop/plasma-desktop/po/hu/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012081-89e089297d17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/hu/kcm_touchpad.po`
- **Purpose:** Hungarian localization for the Touchpad KCM (settings UI + backend errors).
- **Important symbols/config:** Backend error strings (`kwin_wayland`, `x11`), device lifecycle messages, and many `ui/main.qml` option labels/tooltips (tap, drag, scroll mode, acceleration, click emulation).
- **Dependencies visible in strings:** KCM backend selection, KWin Wayland/X11 input stacks, QML UI, contextual help components.
- **Integration role:** User-facing text for touchpad configuration workflow and failure handling.
- **Risks:** Very large block of obsolete `#~` entries indicates long feature history; easy to keep stale terminology or mismatched wording vs current UI.
- **Study notes:** Compare active vs obsolete entries to track feature removals/renames and ensure modern terminology consistency.

## FILE: `sources/desktop/plasma-desktop/po/hu/kcm_touchscreen.po`
- **Purpose:** Hungarian strings for touchscreen KCM.
- **Important symbols/config:** Device enablement, target display selection, “Automatic”, model/geometry formatting (`%1 - (%2,%3 %4×%5)`).
- **Dependencies:** `kcmtouchscreen.cpp` model formatting + `ui/main.qml` controls.
- **Integration role:** Localization for mapping touchscreens to displays and toggling device state.
- **Risks:** Display geometry formatting must remain precise; placeholder/parameter ordering errors would break readability.
- **Study notes:** Verify `%` placeholders and multiplication symbol handling in HU locale output.

## FILE: `sources/desktop/plasma-desktop/po/hu/kcm_workspace.po`
- **Purpose:** Hungarian localization for Workspace behavior KCM.
- **Important symbols/config:** UI text for click behavior, smooth scrolling, DnD defaults, tablet mode, middle-click paste restart notice; also `.kcfg` entry labels/tooltips.
- **Dependencies:** QML UI + KConfig (`kdeglobalssettings`, `kwinsettings`, `plasmasettings`).
- **Integration role:** Bridges UI labels to workspace behavioral settings persisted in config backends.
- **Risks:** Settings apply across multiple apps/components; ambiguous wording can mislead about scope (“some apps may not honor”).
- **Study notes:** Track mapping between UI phrasing and kcfg keys (`singleClick`, `tabletMode`, `primarySelection`, OSD toggles).

## FILE: `sources/desktop/plasma-desktop/po/hu/kcmkclock.po`
- **Purpose:** Hungarian strings for Date & Time KCM.
- **Important symbols/config:** Date/time tab labels, auto time setting, timezone tab, privileged-operation error messages.
- **Dependencies:** Qt Widgets UI (`dateandtime.ui`), backend operations for NTP/timezone/time set.
- **Integration role:** Localization for system time management and authorization/error feedback.
- **Risks:** PO revision is much older than POT date; potential untranslated/new strings drift.
- **Study notes:** Prioritize sync review for privilege/error path text and legacy terminology consistency.

## FILE: `sources/desktop/plasma-desktop/po/hu/kcmmouse.po`
- **Purpose:** Hungarian localization for Mouse/pointer-device KCM.
- **Important symbols/config:** Backend selection/errors, extra button binding UI, pointer speed/acceleration, scrolling behavior, middle-button emulation.
- **Dependencies:** KWin Wayland backend, KCM C++ controller (`kcm.cpp`), QML (`ui/main.qml`, `ui/bindings.qml`).
- **Integration role:** User-facing layer for pointer device tuning and button-key binding.
- **Risks:** Technical tooltip wording (latency, interference with apps/games) must stay exact to avoid wrong expectations.
- **Study notes:** Verify consistency with touchpad KCM phrasing where features overlap (speed, acceleration, left-handed mode).

## FILE: `sources/desktop/plasma-desktop/po/hu/kcmqtquicksettings.po`
- **Purpose:** Localization for advanced QtQuick rendering settings used by Plasma.
- **Important symbols/config:** Warning banner (“can break your desktop”), backend choices (`Automatic`, `OpenGL`, `Software`, `Vulkan`), render loop, forced GL core profile.
- **Dependencies:** Qt Widgets form (`kcmqtquicksettingswidget.ui`) and corresponding config keys (`kcfg_*`).
- **Integration role:** Exposes low-level Qt scenegraph/render-loop toggles.
- **Risks:** High-impact settings; mistranslation of warning/options could cause unsafe user changes.
- **Study notes:** Confirm backend naming style consistency (e.g., “OpenGL” spacing conventions).

## FILE: `sources/desktop/plasma-desktop/po/hu/knetattach.po`
- **Purpose:** Hungarian localization for Network Folder Wizard.
- **Important symbols/config:** Protocol-specific setup instructions (WebDAV, SSH, FTP, SMB), connect/save actions, parameter labels (server/port/user/folder/protocol/encoding/encryption).
- **Dependencies:** Wizard UI (`knetattach.ui`) + C++ flow (`knetattach.cpp`).
- **Integration role:** Guides users through remote folder mount/bookmark creation.
- **Risks:** Protocol wording must remain precise; incorrect instruction text can block connection setup.
- **Study notes:** Validate consistency of protocol names and capitalization across wizard steps and action buttons.

## FILE: `sources/desktop/plasma-desktop/po/hu/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Plasma Emoji Selector app.
- **Important symbols/config:** Search/history actions, skin tone variants, copy actions, category names, “Recent/All” pages, notification on copy.
- **Dependencies:** QML UI pages + category enum mapping in C++.
- **Integration role:** User interaction layer for emoji discovery, variant selection, and clipboard copy.
- **Risks:** Emoji + text dual labels (tone entries) require exact pairing; mismatch can hurt accessibility/usability.
- **Study notes:** Check accessibility-related strings (`@info`, button labels) and variant dialog wording.

## FILE: `sources/desktop/plasma-desktop/po/hu/plasma-desktop-sddm-theme.po`
- **Purpose:** Hungarian localization for Plasma SDDM login theme.
- **Important symbols/config:** Username/password placeholders, login actions, caps lock status, session/power actions, virtual keyboard toggle, login failed status.
- **Dependencies:** SDDM QML theme files (`Main.qml`, `Login.qml`, `SessionButton.qml`, `KeyboardButton.qml`).
- **Integration role:** Login screen UX text for authentication/session management.
- **Risks:** Authentication-critical strings must be unambiguous; inconsistent capitalization between “Log in/Log In” could feel uneven.
- **Study notes:** Review consistency of action verbs across power/session buttons and accessibility contexts.

## FILE: `sources/desktop/plasma-desktop/po/hu/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for Desktop containment / Folder View applet configuration and actions.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), sorting/arrangement/view mode settings, preview plugin dialog, folder model context actions.
- **Dependencies:** Extensive QML config/UI + folder plugin C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`, `directorypicker.cpp`).
- **Integration role:** Core desktop file-view behavior, context menus, and visual arrangement controls.
- **Risks:** Very broad surface area and many context-specific strings increase regression risk on terminology consistency.
- **Study notes:** Map same concepts across config UI and runtime menus (e.g., sort labels, arrangement, “Folders first”) to avoid drift.

## FILE: `sources/desktop/plasma-desktop/po/hu/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for Panel containment editing UI.
- **Important symbols/config:** Widget overlay actions (remove/configure/alternatives), spacer width + flexible size, panel edit entry points.
- **Dependencies:** QML (`ConfigOverlay.qml`, `main.qml`).
- **Integration role:** Text for panel editing workflows and widget manipulation.
- **Risks:** Small file but high-frequency actions; wording should remain concise and distinct.
- **Study notes:** Keep consistency with similar action labels in other applets (“Configure…”, “Remove”).

## FILE: `sources/desktop/plasma-desktop/po/hu/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for Keyboard Layout applet config.
- **Important symbols/config:** Display style group, fallback “No flag available”, layouts section with button to open keyboard KCM.
- **Dependencies:** QML config pages and integration hook to `kcm_keyboard`.
- **Integration role:** Controls how layout indicator is shown in panel.
- **Risks:** Extremely short labels; any ambiguity strongly affects discoverability.
- **Study notes:** Confirm “Display style” and “Layouts” terms align with keyboard settings module vocabulary.

## FILE: `sources/desktop/plasma-desktop/po/hu/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker launcher applet.
- **Important symbols/config:** Favorites actions, activity scope actions, config for app label format, category visibility, sorting, search expansion, dark-mode preference.
- **Dependencies:** QML config/representations + JS tools.
- **Integration role:** Provides a configurable app launcher/menu UX.
- **Risks:** Many similar options to Kickoff; divergence in wording can confuse users switching launchers.
- **Study notes:** Compare wording parity with Kickoff PO for shared concepts (favorites, recent/often used, search behavior).

## FILE: `sources/desktop/plasma-desktop/po/hu/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff launcher applet.
- **Important symbols/config:** Launcher icon + label customization, category/sidebar behavior, favorites/app view modes, session/power button presentation, “new app” badges.
- **Dependencies:** QML pages/components + JS tools.
- **Integration role:** Primary application launcher UX text.
- **Risks:** Complex settings matrix (layout, sidebars, buttons) can produce subtle wording inconsistencies.
- **Study notes:** Watch accessibility/helper text quality (`@info:whatsthis`, icon tooltips) since this UI is heavily navigated.

## FILE: `sources/desktop/plasma-desktop/po/hu/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for Input Method panel applet.
- **Important symbols/config:** Appearance settings (orientation, custom font, panel icon sizing strategy), context actions (show/hide/config/reload/exit IM).
- **Dependencies:** QML config/context menu/main panel.
- **Integration role:** Front-end text for IME panel control and presentation.
- **Risks:** Naming overlap with other “panel” terms; must remain clear this is IME-specific.
- **Study notes:** Confirm action strings match expected behavior of underlying IM framework commands.

## FILE: `sources/desktop/plasma-desktop/po/hu/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Outline/icon display toggles, layout mode, text mode (number/name), selection behavior, overflow tooltips, context menu desktop/activity actions.
- **Dependencies:** QML config/main; integration with activities and virtual desktop management.
- **Integration role:** Navigation/control surface for desktops/activities.
- **Risks:** Conditional wording (desktop vs activity contexts) is easy to mistranslate if context markers ignored.
- **Study notes:** Validate dual-context strings that switch noun based on mode.

## FILE: `sources/desktop/plasma-desktop/po/hu/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for “Show Activity Manager” applet.
- **Important symbols/config:** Appearance choices (current activity icon vs generic), optional activity name title, tooltip/action text.
- **Dependencies:** QML config/main and activity manager invocation.
- **Integration role:** Lightweight trigger widget for activity overview.
- **Risks:** Minimal file; primary risk is tooltip/action mismatch.
- **Study notes:** Keep “activity” terminology consistent with pager and kickoff contexts.

## FILE: `sources/desktop/plasma-desktop/po/hu/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for “Show Desktop / Minimize All” behavior.
- **Important symbols/config:** Two controller modes: minimize/restore all windows and “peek at desktop” temporary reveal.
- **Dependencies:** QML controllers and main applet UI.
- **Integration role:** Quick desktop visibility control from panel.
- **Risks:** Distinguishing persistent minimize vs temporary peek must stay explicit in wording.
- **Study notes:** Validate subtitles/tooltips so users understand reversal behavior.

## FILE: `sources/desktop/plasma-desktop/po/hu/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Large localization set for Task Manager applet behavior, menus, tooltips, and media controls.
- **Important symbols/config:** Appearance/behavior config (grouping, sorting, previews, filtering, scrolling actions), rich context menu window ops, pinning/activity/desktop placement, audio controls, tooltip metadata.
- **Dependencies:** C++ backend (`backend.cpp`) + extensive QML (`ConfigAppearance`, `ConfigBehavior`, `ContextMenu`, `Task`, `ToolTipInstance`).
- **Integration role:** Central window/task interaction surface in Plasma panel.
- **Risks:** High complexity and many conditional strings; incorrect context can break UX clarity or accessibility.
- **Study notes:** Treat this as a terminology anchor for window/action verbs across other applets (windowlist, pager, kickoff).

## FILE: `sources/desktop/plasma-desktop/po/hu/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget status and actions.
- **Important symbols/config:** Status states (emptying, one item, N items, empty), context actions (open, empty, settings).
- **Dependencies:** QML `main.qml`.
- **Integration role:** Simple panel/desktop trash indicator and launcher to trash operations.
- **Risks:** Plural formatting and whitespace in `%1 items` form should be checked.
- **Study notes:** Verify plural messages and status brevity for small widget displays.

## FILE: `sources/desktop/plasma-desktop/po/hu/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet.
- **Important symbols/config:** Active app display mode, hover-open delay, window filters (desktop/activity/screen/minimized), sort modes, empty-state placeholder.
- **Dependencies:** QML config + main window list model/view.
- **Integration role:** Alternate task-switching/listing UI.
- **Risks:** Mode constraints (vertical panel/desktop placement) need clear warnings; otherwise config may appear broken.
- **Study notes:** Compare filtering/sorting terms with Task Manager for consistency.

## FILE: `sources/desktop/plasma-desktop/po/hu/plasma_runner_keys.po`
- **Purpose:** Localization for KRunner “keys” runner.
- **Important symbols/config:** Usage tip for searching shortcuts by name/description and reporting shortcut names; match formatting `%1 - %2`.
- **Dependencies:** `keysrunner.cpp`, KRunner query syntax (`:q:` token).
- **Integration role:** Enables keyboard shortcut discovery in runner.
- **Risks:** Query syntax explanation must remain accurate; small wording errors hurt discoverability.
- **Study notes:** Ensure `:q:` placeholder survives exactly and reads naturally.

## FILE: `sources/desktop/plasma-desktop/po/hu/plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner command opening KWin debug console.
- **Important symbols/config:** One action label + description.
- **Dependencies:** `kwin-runner.cpp`, KWin console entry point.
- **Integration role:** Developer/debug utility command surfaced in KRunner.
- **Risks:** Very old translation revision vs newer POT suggests possible stale style.
- **Study notes:** Check modernization and consistency with other console-runner wording.

## FILE: `sources/desktop/plasma-desktop/po/hu/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for runner entries opening Plasma desktop or KWin interactive consoles (optionally with script path).
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, variants with `:q:`), action labels, behavior descriptions.
- **Dependencies:** `plasma-desktop-runner.cpp`, KRunner keyword matching, console launchers.
- **Integration role:** Developer-facing command surface for scripting/debugging consoles.
- **Risks:** Keyword translations act as command triggers; accidental changes can reduce matchability.
- **Study notes:** Keep keyword-style strings stable and verify `:q:` query placeholder integrity.

