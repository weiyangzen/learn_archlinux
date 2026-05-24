# Research: sources/desktop/plasma-desktop/po/de/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-011993-a7844ca989b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/de/kcm_tablet.po`
- **Purpose:** German localization for the tablet KCM (`kcm_tablet`), covering pen, pad, display mapping, calibration, and tester UI.
- **Important symbols/config:** Orientation/mapping enums (`Default`, `Portrait`, `Map to Portion`), action modes (`Defer to application`, keyboard/mouse/pen/scroll), calibration state strings, tester event format strings (`Stylus move X=%1...`).
- **Dependencies/integration:** Referenced by `inputsequence.cpp`, `kcmtablet.cpp`, and many `ui/*.qml` files; consumed by KDE i18n at runtime for the System Settings tablet module.
- **Risks:** Visible translation typos (e.g., `definitert`, `Querfomat`) and old fuzzy/obsolete entries indicate churn and possible quality drift.
- **Study notes:** Good file for understanding full tablet feature surface from user-facing strings alone.

## `sources/desktop/plasma-desktop/po/de/kcm_touchpad.po`
- **Purpose:** German localization for touchpad KCM, including backend errors and detailed gesture/click/scroll behavior settings.
- **Important symbols/config:** Backend failure messages (`Cannot connect to X server`, load/save/default errors), major toggles (disable while typing, pointer acceleration, scroll method, tap-and-drag, 2/3-finger tap mapping).
- **Dependencies/integration:** Tied to `backends/kwin_wayland`, `backends/x11`, `kcm.cpp`, and `ui/main.qml`; powers localized UX for device-capability-driven options.
- **Risks:** Very large obsolete history suggests long-term behavior changes; translation consistency can regress across renamed options/tooltips.
- **Study notes:** Useful diff target for backend behavior evolution (X11 vs Wayland paths).

## `sources/desktop/plasma-desktop/po/de/kcm_touchscreen.po`
- **Purpose:** German localization for touchscreen KCM.
- **Important symbols/config:** Device selection, enable toggle, target display mapping, `Automatic`, and geometry label formatting.
- **Dependencies/integration:** `kcmtouchscreen.cpp` + `ui/main.qml`; lightweight module focused on device-to-display assignment.
- **Risks:** Small surface area means limited diagnostics/localized troubleshooting strings.
- **Study notes:** Minimal, clean reference for a simple KCM localization structure.

## `sources/desktop/plasma-desktop/po/de/kcm_workspace.po`
- **Purpose:** German localization for global workspace behavior settings.
- **Important symbols/config:** Restart requirement message for middle-click paste, click/open behavior, drag-and-drop policy, smooth scrolling preference, tablet mode behavior.
- **Dependencies/integration:** `ui/main.qml` plus `.kcfg` schemas (`kdeglobals`, `kwinsettings`, `plasmasettings`) exposing persistent config keys.
- **Risks:** Some settings are advisory (“some applications may not honor”), so UX can appear inconsistent.
- **Study notes:** Strong mapping between UI text and config-key semantics via included `.kcfg` labels/tooltips.

## `sources/desktop/plasma-desktop/po/de/kcmkclock.po`
- **Purpose:** German localization for Date & Time KCM.
- **Important symbols/config:** Automatic date/time checkbox, date/time/timezone tabs, permission/privilege messaging, NTP/timezone failure strings.
- **Dependencies/integration:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`; likely integrates with privileged system services for clock and timezone changes.
- **Risks:** Security/privilege flow is critical; stale wording can mislead users about required admin rights.
- **Study notes:** Includes legacy-obsolete strings showing historical NTP tooling assumptions.

## `sources/desktop/plasma-desktop/po/de/kcmmouse.po`
- **Purpose:** German localization for mouse/pointing-device KCM including extra button bindings.
- **Important symbols/config:** Backend/load/save/device hotplug errors; pointer speed/acceleration/scrolling; middle-button emulation; extra-button binding dialog flow.
- **Dependencies/integration:** `backends/kwin_wl`, `kcm.cpp`, `ui/main.qml`, `ui/bindings.qml`.
- **Risks:** Hotplug/disconnect paths are user-visible and easy to regress; wording must stay aligned with backend behavior.
- **Study notes:** Parallel structure with `kcm_touchpad.po` helps compare shared input KCM patterns.

## `sources/desktop/plasma-desktop/po/de/kcmqtquicksettings.po`
- **Purpose:** German localization for Plasma QtQuick rendering settings (advanced/dangerous).
- **Important symbols/config:** Warning banner, rendering backend (`Automatic`, `Open GL`, `Software`, `Vulkan`), render loop (`Basic`, `Threaded`), force core profile.
- **Dependencies/integration:** `kcmqtquicksettingswidget.ui`; likely writes Qt scenegraph/render env/config values used by Plasma shell.
- **Risks:** Misconfiguration can degrade or break desktop rendering; translation clarity is safety-critical.
- **Study notes:** Small but high-impact module; prioritize accuracy over stylistic translation changes.

## `sources/desktop/plasma-desktop/po/de/knetattach.po`
- **Purpose:** German localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB).
- **Important symbols/config:** Step-by-step wizard text, protocol-specific instructions, connect/save actions, connection failure messaging, parameter labels (server/port/user/folder/encoding/encryption).
- **Dependencies/integration:** `knetattach.cpp`, `knetattach.ui`, `main.cpp`; integrates with KIO network-location workflows.
- **Risks:** PO revision is very old relative to POT date; high probability of stale terminology and untranslated new strings elsewhere.
- **Study notes:** Good candidate for l10n freshness audit.

## `sources/desktop/plasma-desktop/po/de/org.kde.plasma.emojier.po`
- **Purpose:** German localization for Emoji Selector app.
- **Important symbols/config:** Search, recent history, skin-tone selection, variant picker, copy character/description actions, category names.
- **Dependencies/integration:** `app/emojier.cpp`, `app/ui/*.qml`, `emojicategory.cpp`; integrates with clipboard and emoji data/category models.
- **Risks:** Emoji naming/category conventions evolve; translations can lag semantic updates.
- **Study notes:** Accessibility contexts are well represented (`@title`, `@action`, `@label`).

## `sources/desktop/plasma-desktop/po/de/plasma-desktop-sddm-theme.po`
- **Purpose:** German localization for Plasma SDDM login theme.
- **Important symbols/config:** Login fields/actions, session and keyboard layout selectors, power actions (sleep/restart/shutdown/hibernate), caps-lock and login-failed status.
- **Dependencies/integration:** Theme QML files (`Main.qml`, `Login.qml`, `SessionButton.qml`, `KeyboardButton.qml`) used by SDDM greeter.
- **Risks:** Authentication UX strings are critical; mistranslation impacts login clarity.
- **Study notes:** Captures both accessibility and operational states in a compact file.

## `sources/desktop/plasma-desktop/po/de/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** German localization for desktop containment/folder view applet configuration and menus.
- **Important symbols/config:** Location/icons/filter config pages, sort/view/arrangement options, previews, rename behavior, folder model context actions (trash/restore/open/properties).
- **Dependencies/integration:** `package/contents/ui/*.qml`, `plugins/folder/*.cpp`; bridges Plasma shell UI with folder model actions.
- **Risks:** Very broad feature coverage; high chance of inconsistency across duplicated sort/view terms in config vs context menu.
- **Study notes:** Key file for desktop icon/folder-view behavior research and terminology standardization.

## `sources/desktop/plasma-desktop/po/de/plasma_applet_org.kde.panel.po`
- **Purpose:** German localization for panel containment editing affordances.
- **Important symbols/config:** Remove/configure/alternatives actions, spacer width and flexible sizing, panel edit mode and add-widgets entry points.
- **Dependencies/integration:** `ConfigOverlay.qml`, `main.qml` in panel applet.
- **Risks:** Small file but high-visibility strings; terminology must match other widget-management UIs.
- **Study notes:** Focused reference for panel edit-mode action vocabulary.

## `sources/desktop/plasma-desktop/po/de/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** German localization for keyboard layout applet settings.
- **Important symbols/config:** Display style choice, “No flag available”, open keyboard KCM button.
- **Dependencies/integration:** `qml/config.qml`, `qml/configGeneral.qml`.
- **Risks:** Contains fuzzy obsolete marker near “Show label”; indicates pending cleanup.
- **Study notes:** Small but sensitive around locale/flag representation semantics.

## `sources/desktop/plasma-desktop/po/de/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** German localization for Kicker application launcher.
- **Important symbols/config:** Favorites/actions/activity scoping, app display format, category toggles (recent/often used apps/files/places), search expansion, dark mode preference.
- **Dependencies/integration:** `code/tools.js`, `ConfigGeneral.qml`, representation/delegate QMLs, launcher context menus.
- **Risks:** New “places” category strings show fuzzy markers; localization may be partially unsettled.
- **Study notes:** Good for comparing launcher UX policy with Kickoff (similar but distinct options).

## `sources/desktop/plasma-desktop/po/de/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** German localization for Kickoff launcher.
- **Important symbols/config:** Icon/label customization, app list style, compact mode, hover-switch sidebar, favorites/other apps grid-vs-list, power/session button modes.
- **Dependencies/integration:** `code/tools.js`, `ConfigGeneral.qml`, main/sidebar/footer/leave-button QMLs.
- **Risks:** Dense settings matrix (panel orientation, sidebar position, content layout) can cause translation ambiguity if contexts are weak.
- **Study notes:** Rich accessibility strings (`whatsthis`, tooltip, usage tips) worth preserving during updates.

## `sources/desktop/plasma-desktop/po/de/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** German localization for input method panel applet.
- **Important symbols/config:** IM list orientation, custom font selection, panel icon sizing mode, context-menu actions (configure/reload/exit IM).
- **Dependencies/integration:** `qml/ConfigAppearance.qml`, `qml/ContextMenu.qml`, `qml/main.qml`.
- **Risks:** Input-method ecosystem varies by backend; generic labels may mismatch specific IM engines.
- **Study notes:** Clear separation between appearance config and runtime action menu strings.

## `sources/desktop/plasma-desktop/po/de/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** German localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Window outlines/icons, current screen filter, wrap-around navigation, layout orientation, text mode (name/number/none), current-desktop click behavior.
- **Dependencies/integration:** `qml/configGeneral.qml`, `qml/main.qml`; includes context menu entries for desktop/activity management.
- **Risks:** Desktop vs activity terminology is easy to confuse; context strings help but must stay consistent.
- **Study notes:** Includes pluralized tooltip summaries for window counts/minimized windows.

## `sources/desktop/plasma-desktop/po/de/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** German localization for “Show Activity Manager” applet.
- **Important symbols/config:** Icon strategy (current activity vs generic), title visibility, tooltip with current activity name, action to open activity manager.
- **Dependencies/integration:** `qml/config.qml`, `qml/ConfigAppearance.qml`, `qml/main.qml`.
- **Risks:** Small file; mismatched wording with pager/activity KCM can still create UX inconsistency.
- **Study notes:** Good micro-example of activity-centric applet localization.

## `sources/desktop/plasma-desktop/po/de/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** German localization for Show Desktop / Minimize All applet.
- **Important symbols/config:** Toggle actions (`Minimize All Windows` / `Restore Windows`), “Peek at Desktop” mode and explanatory tooltips, accessibility label for active indicator.
- **Dependencies/integration:** `main.qml`, `MinimizeAllController.qml`, `PeekController.qml`.
- **Risks:** Behavior wording must clearly distinguish temporary “peek” vs persistent minimize-all.
- **Study notes:** Tight coupling between stateful controller strings and tooltip guidance.

## `sources/desktop/plasma-desktop/po/de/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** German localization for Task Manager applet (very broad scope).
- **Important symbols/config:** Recent places/downloads actions, audio mute controls, appearance/behavior settings, grouping/sorting policies, context menu window-management actions, activity/desktop pinning, tooltip metadata.
- **Dependencies/integration:** `backend.cpp` and extensive `qml/*` (config pages, task delegates, context menus, tooltips); ties into window manager, activities, media controls, and recent-docs providers.
- **Risks:** Largest surface; high regression risk in terminology consistency, pluralization, and action semantics. Multiple feature flags interact (grouping, click behavior, scrolling behavior).
- **Study notes:** Core file for understanding Plasma task interaction model; prioritize systematic glossary checks.

## `sources/desktop/plasma-desktop/po/de/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** German localization for Trash applet.
- **Important symbols/config:** Status states (`Emptying…`, item count pluralization, `Empty`), context actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies/integration:** `main.qml`; integrates with trash KIO backend state/count operations.
- **Risks:** Item-count/status strings are highly visible; pluralization correctness is essential.
- **Study notes:** Compact file, good for testing live-state localization.

## `sources/desktop/plasma-desktop/po/de/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** German localization for Window List applet.
- **Important symbols/config:** Active-app display mode (icon/name), hover-open delay in ms, window filtering (desktop/activity/screen/minimized), sorting criteria.
- **Dependencies/integration:** `ConfigGeneral.qml`, `main.qml`; interacts with window/task models and panel orientation constraints.
- **Risks:** Orientation-specific behavior (“only icons in vertical panel”) must remain explicit to avoid confusion.
- **Study notes:** Useful contrast with Task Manager: list-centric rather than task-button-centric interaction.

## `sources/desktop/plasma-desktop/po/de/plasma_runner_keys.po`
- **Purpose:** German localization for KRunner “keys” runner (shortcut lookup).
- **Important symbols/config:** Usage tip for query matching and shortcut-name retrieval; result label format `%1 - %2`.
- **Dependencies/integration:** `keysrunner.cpp`; integrates with KRunner search pipeline and shortcut metadata.
- **Risks:** Query help text precision matters for discoverability.
- **Study notes:** Small runner localization with clear functional messaging.

## `sources/desktop/plasma-desktop/po/de/plasma_runner_kwin.po`
- **Purpose:** German localization for KRunner entry opening KWin debug console.
- **Important symbols/config:** Command label and description for debug console action.
- **Dependencies/integration:** `kwin-runner.cpp`; KRunner -> KWin debugging workflow.
- **Risks:** PO is very old vs newer POT date, implying potential l10n staleness.
- **Study notes:** Minimal runner; good candidate for freshness sync.

## `sources/desktop/plasma-desktop/po/de/plasma_runner_plasma-desktop.po`
- **Purpose:** German localization for KRunner keywords/actions opening Plasma/KWin interactive consoles with script paths.
- **Important symbols/config:** Runner keywords (`desktop console`, `wm console`, with `:q:` variants), action descriptions for opening interactive consoles.
- **Dependencies/integration:** `plasma-desktop-runner.cpp`; bridges KRunner command parsing to scripting/debug consoles.
- **Risks:** Keywords remain English literals in translation (likely intentional for command matching); must stay consistent with parser expectations.
- **Study notes:** Important for understanding developer/debug entrypoints exposed via KRunner.

