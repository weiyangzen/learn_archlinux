# Research: sources/desktop/plasma-desktop/po/sv/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012304-daeb12fc7676`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/sv/kcm_touchpad.po`
- **Purpose:** Swedish localization for Touchpad KCM (backend errors + QML settings UI for pointer, scrolling, tapping, click emulation).
- **Important symbols/config:** Backend strings from `kcm.cpp`, `backends/x11/*`, `backends/kwin_wayland/*`; extensive `msgctxt` use for UI semantics/accessibility; many historical obsolete (`#~`) entries.
- **Dependencies/integration:** Consumed by KDE i18n at runtime for Touchpad module in System Settings (QML + C++ backend selection).
- **Risks:** Several `fuzzy` entries and some empty `msgstr` (e.g., new strings) can surface English fallbacks/inconsistent wording; terminology shift touchpad→pointer device may be partially translated.
- **Study notes:** Good file to trace current UX evolution (new context labels, accessibility text, deprecations).

## `sources/desktop/plasma-desktop/po/sv/kcm_touchscreen.po`
- **Purpose:** Swedish localization for Touchscreen KCM (device enablement + target display mapping).
- **Important symbols/config:** `kcmtouchscreen.cpp` model formatting string and QML placeholders/options.
- **Dependencies/integration:** Used by touchscreen settings module; ties to display list/model from backend.
- **Risks:** Older `PO-Revision-Date` vs newer `POT-Creation-Date` plus `fuzzy` markers indicate potential untranslated/new text.
- **Study notes:** Small, focused file; easy candidate for translation completeness checks.

## `sources/desktop/plasma-desktop/po/sv/kcm_workspace.po`
- **Purpose:** Localization for general workspace behavior KCM (click behavior, smooth scroll, drag/drop, tablet mode, Plasma tips/OSD).
- **Important symbols/config:** Strings map to `workspaceoptions_*.kcfg` keys (`singleClick`, `dndBehavior`, `tabletMode`, `primarySelection`, tooltip/OSD toggles).
- **Dependencies/integration:** Bridges QML UI and KConfig-backed settings (`kdeglobals`, KWin, Plasma settings).
- **Risks:** Several `fuzzy` entries; wording drift from “Touch Mode” to “Tablet Mode” may be partially inconsistent.
- **Study notes:** Useful for understanding user-facing semantics of cross-component workspace defaults.

## `sources/desktop/plasma-desktop/po/sv/kcmkclock.po`
- **Purpose:** Swedish localization for Date & Time KCM (time/date/timezone + NTP/system permission errors).
- **Important symbols/config:** UI from `dateandtime.ui`, logic/errors in `dtime.cpp`/`main.cpp`; includes privileged-operation messaging.
- **Dependencies/integration:** Integrates with system time services and auth/policy paths from KCM backend.
- **Risks:** Very old translation baseline relative to POT date; likely stale phrasing and missing newer strings.
- **Study notes:** Obsolete block preserves historical NTP UX and legacy KCM structure.

## `sources/desktop/plasma-desktop/po/sv/kcmmouse.po`
- **Purpose:** Localization for Mouse/Pointer-device KCM (device config + extra button bindings).
- **Important symbols/config:** Error/status strings in `kcm.cpp`; UI in `ui/main.qml` and `ui/bindings.qml`; backend error in Wayland path.
- **Dependencies/integration:** Works with pointer backend abstraction and QML UI; includes per-button keybinding workflow.
- **Risks:** Multiple `fuzzy` strings and at least one empty translation (`Enable device`) can yield mixed-language UI.
- **Study notes:** Mirrors touchpad module patterns; useful for comparing shared pointer terminology migration.

## `sources/desktop/plasma-desktop/po/sv/kcmqtquicksettings.po`
- **Purpose:** Localization for advanced QtQuick rendering settings KCM.
- **Important symbols/config:** `kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`; warning text about desktop breakage.
- **Dependencies/integration:** Affects Plasma QtQuick rendering stack (OpenGL/software/Vulkan, threaded/basic loops).
- **Risks:** Mis-translation here is high impact because options are low-level and safety warning is critical.
- **Study notes:** Small but sensitive file; accuracy more important than stylistic consistency.

## `sources/desktop/plasma-desktop/po/sv/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB attach flow).
- **Important symbols/config:** Wizard steps in `knetattach.ui`; protocol-specific guidance strings in `knetattach.cpp`; connect/save actions.
- **Dependencies/integration:** Integrates with KIO network protocols and remote-folder shortcuts/icons.
- **Risks:** Translation is very old (2014) vs modern POT; likely outdated vocabulary and missing new contexts.
- **Study notes:** Good source for legacy KDE remote-mount UX text conventions.

## `sources/desktop/plasma-desktop/po/sv/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Emoji Selector applet/app.
- **Important symbols/config:** Category/search/history UI, skin-tone/variant selection, copy actions; emoji category names in `emojicategory.cpp`.
- **Dependencies/integration:** QML front-end + app wrapper; clipboard interaction.
- **Risks:** Many new strings remain empty in `msgstr` (notably skin-tone/variant text), causing English fallbacks.
- **Study notes:** Strong example of accessibility/context-rich msgctxt modernization.

## `sources/desktop/plasma-desktop/po/sv/plasma-desktop-sddm-theme.po`
- **Purpose:** Localization for Plasma SDDM login theme.
- **Important symbols/config:** Login placeholders/buttons, power actions, session/layout selectors, lock-state status.
- **Dependencies/integration:** Used by SDDM QML theme runtime.
- **Risks:** Numerous `fuzzy` entries in security-critical/login UI can degrade consistency.
- **Study notes:** Keep terminology aligned with lock-screen/session strings elsewhere for coherence.

## `sources/desktop/plasma-desktop/po/sv/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for Folder View desktop containment and its configuration/context menus.
- **Important symbols/config:** Config pages (`Location/Icons/Filter`), file sorting/arrangement, previews, typing behavior, folder model actions.
- **Dependencies/integration:** Deeply tied to `plugins/folder/*` C++ and QML config surfaces.
- **Risks:** Large file with many fuzzy entries; partial updates can create inconsistent desktop/file-manager terminology.
- **Study notes:** Central file for desktop icon workflow and context-menu behavior mapping.

## `sources/desktop/plasma-desktop/po/sv/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for panel applet editing overlay actions.
- **Important symbols/config:** Remove/configure/alternatives actions, spacer width/flexible size, panel edit-mode accessibility text.
- **Dependencies/integration:** Panel editing UI QML.
- **Risks:** Small file but fuzzy status on key edit actions may impact discoverability/accessibility.
- **Study notes:** Works alongside shell/panel toolbox translations; consistency across those files matters.

## `sources/desktop/plasma-desktop/po/sv/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout applet config.
- **Important symbols/config:** Display style options, “No flag available”, shortcut to open `kcm_keyboard`.
- **Dependencies/integration:** Applet config QML + keyboard KCM.
- **Risks:** Old PO revision (2022) vs newer POT; fuzzy markers imply possible stale UI text.
- **Study notes:** Minimal file; verify modern accessibility contexts.

## `sources/desktop/plasma-desktop/po/sv/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for classic application launcher (Kicker).
- **Important symbols/config:** Favorites/activity actions (`tools.js`), configurable display/sorting/categories/search, newly-installed badge text.
- **Dependencies/integration:** Launcher QML views and menu logic.
- **Risks:** Mixed fuzzy/new strings including empty translations (e.g., reset icon/new badges) may produce partial English UI.
- **Study notes:** Parallel with Kickoff file; compare for terminology parity.

## `sources/desktop/plasma-desktop/po/sv/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff launcher.
- **Important symbols/config:** Icon/label config, sidebar/favorites layout, power/session button modes, plugin config entry points.
- **Dependencies/integration:** Kickoff QML components (`Header`, `Footer`, delegates, places pages).
- **Risks:** Many fuzzy markers; some accessibility strings are newly introduced and sensitive to quality.
- **Study notes:** Rich source for modern KDE msgctxt patterns and adaptive launcher UX wording.

## `sources/desktop/plasma-desktop/po/sv/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input method panel applet.
- **Important symbols/config:** Appearance config (orientation/font/icon size), context menu actions (configure/reload/exit IM), empty-menu placeholder.
- **Dependencies/integration:** Input method framework front-end in Plasma panel.
- **Risks:** Old PO revision (2021) and fuzzy entries suggest lag behind current UI conventions.
- **Study notes:** Includes migrated emoji-related obsolete strings, useful for historical split context.

## `sources/desktop/plasma-desktop/po/sv/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Layout/text display modes, wrap navigation, behavior when selecting current desktop/activity, context-menu desktop management actions.
- **Dependencies/integration:** Tied to virtual desktop and activity subsystems.
- **Risks:** Fuzzy entries around labels/tooltips could affect clarity in dense UI.
- **Study notes:** Good mapping of pager behavior options to runtime actions.

## `sources/desktop/plasma-desktop/po/sv/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for “Show Activity Manager” widget.
- **Important symbols/config:** Icon/title appearance toggles, tooltips, action to open activity configuration.
- **Dependencies/integration:** Activity manager launcher applet.
- **Risks:** Mostly fuzzy-tagged; small file but user-facing hints may remain inconsistent.
- **Study notes:** Compact companion to larger activity-manager shell strings.

## `sources/desktop/plasma-desktop/po/sv/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for Show Desktop / Minimize All widget.
- **Important symbols/config:** Modes for restore/minimize all and “peek at desktop”; accessible indicator label.
- **Dependencies/integration:** Window management controls exposed in applet QML.
- **Risks:** Fuzzy on accessibility label; action strings otherwise straightforward.
- **Study notes:** Good reference for concise action/subtitle tooltip patterns.

## `sources/desktop/plasma-desktop/po/sv/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for Task Manager applet (appearance, grouping/sorting, behavior, context menus, tooltips/media controls).
- **Important symbols/config:** Extensive options in `ConfigAppearance.qml`/`ConfigBehavior.qml`; dynamic actions in `ContextMenu.qml`; audio/volume controls and window/activity scoping strings.
- **Dependencies/integration:** Integrates with window manager state, activities/desktops, media sessions, recent places/files backends.
- **Risks:** Very large surface with many fuzzy/new strings; any inconsistency impacts core daily UI heavily.
- **Study notes:** High-priority translation QA target due to breadth and interaction complexity.

## `sources/desktop/plasma-desktop/po/sv/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget.
- **Important symbols/config:** Status text (emptying/count/empty), menu actions (open/empty/settings), plural handling.
- **Dependencies/integration:** Trash KIO integration through applet QML.
- **Risks:** Low complexity; ensure noun/verb distinction for “Empty” remains context-correct.
- **Study notes:** Clean example of concise status/action translation with plural forms.

## `sources/desktop/plasma-desktop/po/sv/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet.
- **Important symbols/config:** Active-app display mode, hover-open delay, filtering and sorting controls, empty placeholder.
- **Dependencies/integration:** Works with panel/desktop embedding and window model filters.
- **Risks:** Multiple empty `msgstr` entries in newer options imply visible untranslated UI.
- **Study notes:** Good candidate for quick completeness pass due to moderate size and obvious gaps.

## `sources/desktop/plasma-desktop/po/sv/plasma_runner_keys.po`
- **Purpose:** Localization for KRunner “keys” runner (shortcut discovery).
- **Important symbols/config:** Usage-tip query semantics and action-app formatting (`%1 - %2`).
- **Dependencies/integration:** KRunner plugin exposing shortcut metadata.
- **Risks:** Low; ensure query description stays precise to avoid user confusion.
- **Study notes:** Tiny, modern file with clear scope.

## `sources/desktop/plasma-desktop/po/sv/plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner command opening KWin debug console.
- **Important symbols/config:** Trigger description and action text in `kwin-runner.cpp`.
- **Dependencies/integration:** KRunner + KWin debugging tools.
- **Risks:** Very old PO revision vs newer POT suggests potential stale metadata even if string set is small.
- **Study notes:** Minimal maintenance burden.

## `sources/desktop/plasma-desktop/po/sv/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for runners opening Plasma/KWin interactive consoles, optionally with script path.
- **Important symbols/config:** Keyword triggers (`desktop console`, `wm console`, `:q:` variants) and action descriptions.
- **Dependencies/integration:** KRunner command parsing + Plasma/KWin scripting consoles.
- **Risks:** Old translation; keyword translation choices can affect discoverability if mismatched with expected commands.
- **Study notes:** Verify whether keywords are intended localized or fixed command tokens.

## `sources/desktop/plasma-desktop/po/sv/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Core shell localization covering activity manager, widget explorer, applet/panel configuration, lock screen, desktop edit mode.
- **Important symbols/config:** Large QML surface: panel sizing/visibility/opacity/floating, widget install/uninstall, lock-screen controls, apply/discard dialogs, shortcut/mouse action config.
- **Dependencies/integration:** Central Plasma shell runtime integration across configuration dialogs, lock screen, activities, panels, widgets.
- **Risks:** Largest/highest-impact file; many fuzzy entries and constant feature churn create high regression risk in terminology and accessibility text.
- **Study notes:** Priority file for ongoing sync; cross-reference with applet-specific PO files to keep shared wording consistent.

## `sources/desktop/plasma-desktop/po/sv/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entry point (“Configure Panel…”).
- **Important symbols/config:** Accessible name/description for opening panel configuration UI.
- **Dependencies/integration:** Panel toolbox widget in Plasma desktop shell.
- **Risks:** Old PO revision with fuzzy markers; tiny scope but accessibility text quality matters.
- **Study notes:** Keep wording aligned with panel configuration strings in shell/panel PO files.

