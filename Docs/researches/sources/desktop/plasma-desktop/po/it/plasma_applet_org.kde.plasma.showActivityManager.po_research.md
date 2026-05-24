# Research: sources/desktop/plasma-desktop/po/it/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012109-96e25322a8fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/it/kcm_touchpad.po`
- **Purpose:** Italian localization for the Touchpad KCM (settings module), covering backend errors and full QML UI labels/tooltips.
- **Important symbols/config:** `msgctxt` is heavily used to disambiguate identical strings by UI role; includes backend error strings from `kcm.cpp`, `xlibbackend.cpp`, `kwinwaylandbackend.cpp`.
- **Dependencies/integration:** Binds to C++ backend status/error paths and `ui/main.qml` controls (tap/drag, scrolling mode, click emulation, acceleration).
- **Risks:** Large amount of obsolete `#~` history; active strings must stay aligned with rapidly evolving input stack behavior text.
- **Study notes:** Good reference for current touchpad feature surface and UX wording consistency in Plasma input modules.

## `sources/desktop/plasma-desktop/po/it/kcm_touchscreen.po`
- **Purpose:** Italian localization for Touchscreen KCM (device enable + target display mapping).
- **Important symbols/config:** Core strings include `"Automatic"` and model formatting `"%1 - (%2,%3 %4×%5)"`.
- **Dependencies/integration:** Tied to `kcmtouchscreen.cpp` and `ui/main.qml`; reflects minimal UI focused on device/display assignment.
- **Risks:** Small catalog means missing/new strings are highly visible.
- **Study notes:** Useful as a compact example of KCM translation with placeholder and listbox contexts.

## `sources/desktop/plasma-desktop/po/it/kcm_workspace.po`
- **Purpose:** Italian strings for workspace behavior KCM (clicking, scrolling, drag/drop, tablet mode, Plasma tooltip/OSD behavior).
- **Important symbols/config:** Includes `.kcfg`-mapped settings labels (`singleClick`, `dndBehavior`, `smoothScroll`, `tabletMode`, `primarySelection`, OSD flags).
- **Dependencies/integration:** Bridges QML UI and KDE/KWin/Plasma settings backends via `kdeglobals` and KWin-related config entries.
- **Risks:** Restart requirement messaging for middle-click paste must remain precise to avoid user confusion.
- **Study notes:** Strong source for understanding user-facing wording of global interaction policies.

## `sources/desktop/plasma-desktop/po/it/kcmkclock.po`
- **Purpose:** Italian localization for Date/Time KCM (date/time/timezone + NTP error handling).
- **Important symbols/config:** Core operational errors: unable to change NTP settings/current time/timezone.
- **Dependencies/integration:** Connected to UI form (`dateandtime.ui`) and backend code (`dtime.cpp`, `main.cpp`) with privileged system operations.
- **Risks:** `PO-Revision-Date` is much older than `POT-Creation-Date` (2023 vs 2026), indicating likely stale/incomplete updates.
- **Study notes:** Good file for privilege-sensitive UX messaging and legacy migration traces in `#~` entries.

## `sources/desktop/plasma-desktop/po/it/kcmmouse.po`
- **Purpose:** Italian localization for Mouse KCM, including general pointer behavior and extra button bindings.
- **Important symbols/config:** Covers backend selection/load/save errors and advanced UI actions (`Add Binding…`, middle-button scroll mode, acceleration).
- **Dependencies/integration:** Integrates with Wayland backend (`kwin_wl_backend.cpp`), shared pointer-device KCM flow, and QML dialogs.
- **Risks:** Mis-translation in binding prompts can break usability for non-standard mouse buttons.
- **Study notes:** Parallel to touchpad KCM; useful for comparing shared error/state wording across input modules.

## `sources/desktop/plasma-desktop/po/it/kcmqtquicksettings.po`
- **Purpose:** Italian localization for low-level Plasma QtQuick rendering settings KCM.
- **Important symbols/config:** Scene graph backend (`Automatic`, `Open GL`, `Software`, `Vulkan`), render loop (`Basic`, `Threaded`), force GL core profile.
- **Dependencies/integration:** Backed by `.ui` form and KConfig keys (`kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`).
- **Risks:** Warning text is safety-critical; unclear translation could cause unsafe user changes.
- **Study notes:** Small but high-impact module; terminology consistency around graphics backends matters.

## `sources/desktop/plasma-desktop/po/it/knetattach.po`
- **Purpose:** Italian localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB attachment).
- **Important symbols/config:** Protocol-specific onboarding instructions, connect/save actions, and connection failure messaging.
- **Dependencies/integration:** Tied to `knetattach.cpp` logic and wizard UI (`knetattach.ui`) fields for server/user/port/path/encryption.
- **Risks:** Very old revision (2012) vs recent POT implies probable drift and untranslated/new strings risk.
- **Study notes:** Good legacy KDE wizard localization sample with protocol-dependent help text variants.

## `sources/desktop/plasma-desktop/po/it/org.kde.plasma.emojier.po`
- **Purpose:** Italian localization for Emoji Selector app and QML UI.
- **Important symbols/config:** Search, skin tone variants, copy actions, recent/history states, category names from `emojicategory.cpp`.
- **Dependencies/integration:** Connects app metadata (`emojier.cpp`) with QML pages and context menus.
- **Risks:** Contains `#, fuzzy` entries; requires review for translation certainty and UI quality.
- **Study notes:** Useful for emoji-specific UX localization (tone variants, accessibility-friendly labels).

## `sources/desktop/plasma-desktop/po/it/plasma-desktop-sddm-theme.po`
- **Purpose:** Italian strings for Plasma SDDM login theme.
- **Important symbols/config:** Login placeholders/buttons, session/keyboard selectors, power actions, failure and caps-lock status.
- **Dependencies/integration:** Used by SDDM QML theme (`Main.qml`, `Login.qml`, button components); directly user-facing at login time.
- **Risks:** Authentication/power action strings must be unambiguous; mistakes are high-friction.
- **Study notes:** Good reference for concise login UX terminology and accessibility context tags.

## `sources/desktop/plasma-desktop/po/it/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Italian localization for desktop containment/folder view applet configuration and menu actions.
- **Important symbols/config:** Extensive config domains: location, filtering, icon layout/sort, previews, typing behavior, context actions.
- **Dependencies/integration:** Spans many QML files and C++ plugin code (`foldermodel.cpp`, `viewpropertiesmenu.cpp`, directory picker).
- **Risks:** High string volume and many UI states increase regression probability when behavior changes.
- **Study notes:** Key file for understanding desktop folder-view feature scope and terminology in Plasma desktop shell.

## `sources/desktop/plasma-desktop/po/it/plasma_applet_org.kde.panel.po`
- **Purpose:** Italian strings for panel applet editing overlays.
- **Important symbols/config:** Widget actions (`Remove`, `Configure…`, alternatives), spacer sizing and flexibility, add widgets action.
- **Dependencies/integration:** Bound to panel edit-mode QML (`ConfigOverlay.qml`, `main.qml`).
- **Risks:** Minimal catalog; any missing string is immediately obvious in edit mode.
- **Study notes:** Compact but central for panel customization UX.

## `sources/desktop/plasma-desktop/po/it/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Italian localization for keyboard layout applet config.
- **Important symbols/config:** Display style selection, fallback `"No flag available"`, link to keyboard KCM via `"Configure…"`.
- **Dependencies/integration:** QML-only config path; depends on available layouts/flags and keyboard subsystem config.
- **Risks:** Contains fuzzy history; style labels must stay short and clear in panel constraints.
- **Study notes:** Useful for localization under tight UI space constraints.

## `sources/desktop/plasma-desktop/po/it/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Italian localization for Kicker application launcher.
- **Important symbols/config:** Favorites actions, activity targeting, category toggles (recent/often used), search options, dark-mode preference.
- **Dependencies/integration:** Uses `tools.js`, multiple QML representations (dashboard/menu/list/grid delegates), and menu editor hook.
- **Risks:** Dense option set; inconsistent terminology with Kickoff can confuse users.
- **Study notes:** Good comparison point for launcher UX variants and shared launcher vocabulary.

## `sources/desktop/plasma-desktop/po/it/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Italian localization for Kickoff launcher.
- **Important symbols/config:** Icon/label customization, list/grid choices, sidebar behavior, search plugin config, power/session button modes.
- **Dependencies/integration:** Integrates numerous QML components (`ConfigGeneral`, `Header`, `LeaveButtons`, pages) and `tools.js`.
- **Risks:** Many mode-dependent strings (panel orientation, sidebar side) require precise contextual translation.
- **Study notes:** Canonical launcher file for modern Plasma menu behavior and accessibility messages.

## `sources/desktop/plasma-desktop/po/it/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Italian localization for input method panel applet.
- **Important symbols/config:** Appearance controls (orientation, custom font, panel icon sizing), context actions (configure/reload/exit IM).
- **Dependencies/integration:** QML-driven UI that depends on external input method framework state/actions.
- **Risks:** Terminology around IM concepts must remain consistent for multilingual users.
- **Study notes:** Useful for i18n patterns in language/input tooling applets.

## `sources/desktop/plasma-desktop/po/it/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Italian localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Layout modes, text display modes, wrap navigation, behavior when selecting current desktop/activity, context menu actions.
- **Dependencies/integration:** QML config + runtime pager views; interacts with activity manager and virtual desktop management.
- **Risks:** Dual activity/desktop wording can be easily mistranslated if context is lost.
- **Study notes:** Strong example of conditional text keyed to feature mode (activities vs virtual desktops).

## `sources/desktop/plasma-desktop/po/it/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Italian localization for activity manager launcher applet.
- **Important symbols/config:** Appearance toggles for icon/title and tooltips showing current activity.
- **Dependencies/integration:** Small QML applet linked to Activity Manager invocation and activity config action.
- **Risks:** Minimal file; mismatch in activity terminology would stand out.
- **Study notes:** Useful tiny module for activity-related wording conventions.

## `sources/desktop/plasma-desktop/po/it/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Italian strings for Show Desktop/Minimize All applet.
- **Important symbols/config:** Distinguishes persistent minimize-all mode vs temporary peek mode with separate action/tooltip text.
- **Dependencies/integration:** QML controllers (`MinimizeAllController`, `PeekController`) tied to window manager behavior.
- **Risks:** Opposite action pairs (restore/minimize, peek/stop peek) must stay semantically crisp.
- **Study notes:** Good reference for reversible-action wording.

## `sources/desktop/plasma-desktop/po/it/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Italian localization for Task Manager applet (appearance, grouping, sorting, filtering, context menus, tooltips, media controls).
- **Important symbols/config:** Very rich settings matrix in `ConfigAppearance.qml`/`ConfigBehavior.qml`; runtime actions in `ContextMenu.qml`; backend recent places/files labels.
- **Dependencies/integration:** Deep integration with window manager state, activities/desktops, audio streams, media controls, and launcher pinning.
- **Risks:** High complexity and many conditional strings; translation inconsistencies can directly alter discoverability and behavior comprehension.
- **Study notes:** Critical file for studying Plasma task workflow semantics and context-heavy `msgctxt` usage.

## `sources/desktop/plasma-desktop/po/it/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Italian localization for Trash widget.
- **Important symbols/config:** Status states (`Emptying…`, item count pluralization, `Empty`) and actions (`Open`, `Empty`, settings).
- **Dependencies/integration:** QML-only applet UI tied to trash backend state/count.
- **Risks:** Plural forms and action verb/noun ambiguity (`Empty`) need careful context handling.
- **Study notes:** Good concise example of status-driven UI localization.

## `sources/desktop/plasma-desktop/po/it/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Italian localization for Window List applet.
- **Important symbols/config:** Active-app display mode, hover-open delay with ms suffix/plurals, window filters, sorting strategies.
- **Dependencies/integration:** QML config/runtime list tied to current desktop/activity/screen and window ordering metadata.
- **Risks:** Different panel orientations and desktop-widget mode alter applicability; explanatory messages must remain accurate.
- **Study notes:** Useful for delay/accessibility phrasing and filter/sort vocabulary.

## `sources/desktop/plasma-desktop/po/it/plasma_runner_keys.po`
- **Purpose:** Italian localization for KRunner “keys” plugin.
- **Important symbols/config:** Usage tip describing query matching, plus formatted result label `%1 - %2`.
- **Dependencies/integration:** Connected to `keysrunner.cpp`; contributes command/help text in KRunner.
- **Risks:** Query syntax explanation (`:q:` placeholder) must remain understandable.
- **Study notes:** Minimal runner file showing concise command-discovery messaging.

## `sources/desktop/plasma-desktop/po/it/plasma_runner_kwin.po`
- **Purpose:** Italian localization for KWin runner command opening debug console.
- **Important symbols/config:** Two core strings: action title and descriptive help.
- **Dependencies/integration:** `kwin-runner.cpp`; appears in KRunner command results.
- **Risks:** Very old revision (2016) vs newer POT suggests potential outdated translation coverage.
- **Study notes:** Tiny runner catalog; good for auditing stale translation maintenance.

## `sources/desktop/plasma-desktop/po/it/plasma_runner_plasma-desktop.po`
- **Purpose:** Italian localization for Plasma desktop/KWin interactive console runner commands.
- **Important symbols/config:** Keyword triggers (`desktop console`, `wm console`, with `:q:` variants) and action descriptions.
- **Dependencies/integration:** Bound to `plasma-desktop-runner.cpp`; enables script-path based console launching.
- **Risks:** Old revision (2012) indicates likely drift; keyword translations must preserve discoverability and intent.
- **Study notes:** Important for runner keyword semantics and script-console command UX.

