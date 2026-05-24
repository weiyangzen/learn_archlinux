# Research: sources/desktop/plasma-workspace/po/eu/plasma_applet_org.kde.plasma.systemmonitor.po

Source group: `group-012796-30b5b42d881c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/eu/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Basque localization for Plasma Notifications applet (notifications, jobs/progress, DND, shortcuts, file actions).
- **Important symbols/config:** Extensive `%1/%2/%3` placeholders, plural forms, many `msgctxt` disambiguations (`@action`, OSD-short text, time-remaining labels), metadata shows active upkeep (`PO-Revision-Date: 2026-03-08`).
- **Dependencies:** Strings map to QML/C++ (`components/*.qml`, `filemenu.cpp`, `globalshortcuts.cpp`, `main.qml`) via KDE i18n tooling.
- **Integration role:** Drives user-facing text in notification popups/history, transfer jobs UI, and panel tooltip/state text.
- **Risks:** High placeholder density and escaped percent patterns (`%%1`) are easy to break; short OSD/time labels are space-constrained.
- **Study notes:** Includes obsolete historical entries (`#~`) useful for feature evolution tracking (old history/clear modes, timing labels, etc.).

## `sources/desktop/plasma-workspace/po/eu/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Basque localization for System Monitor widget shell/config UI.
- **Important symbols/config:** Small string set (`Appearance`, sensor details, open action); metadata is old vs POT (`PO-Revision-Date: 2023`).
- **Dependencies:** QML config and main UI (`package/contents/config/*.qml`, `ui/main.qml`).
- **Integration role:** Labels widget title, sensor summary format, and action to open full monitor.
- **Risks:** Stale PO revision may miss newer upstream strings/features.
- **Study notes:** Good low-complexity file for checking translation freshness workflows.

## `sources/desktop/plasma-workspace/po/eu/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Basque localization for System Tray applet and settings UX.
- **Important symbols/config:** Visibility modes, category names, icon size/spacing/direction controls, several warning tips (`kde-kuit-format` with `<nl/>`), touch-mode behavior.
- **Dependencies:** QML files (`ConfigGeneral.qml`, `ExpandedRepresentation.qml`, etc.) and KI18n/KUIT formatting.
- **Integration role:** Defines tray configuration language and action labels in panel/popup contexts.
- **Risks:** Contains untranslated entries (`msgstr ""`) and `fuzzy` markers; rich-text tips and option semantics must stay precise.
- **Study notes:** Strong indicator file for QA on config safety messaging and accessibility phrasing.

## `sources/desktop/plasma-workspace/po/eu/plasma_containmentactions_applauncher.po`
- **Purpose:** Basque localization for containment action plugin that launches apps.
- **Important symbols/config:** `config.ui` option “Show applications by name”; plugin config title string.
- **Dependencies:** Qt UI form + C++ plugin (`launch.cpp`).
- **Integration role:** Labels desktop/right-click action plugin settings.
- **Risks:** Very old PO revision (2021) vs newer POT.
- **Study notes:** Minimal surface; easy candidate for completeness audits.

## `sources/desktop/plasma-workspace/po/eu/plasma_containmentactions_contextmenu.po`
- **Purpose:** Basque localization for desktop contextual menu containment actions.
- **Important symbols/config:** Core actions (`KRunner`, terminal, lock/logout, display config), structural placeholders (`[Separator]`, `[Other Actions]`).
- **Dependencies:** `menu.cpp` plugin implementation.
- **Integration role:** User-visible action names in desktop context menu pipeline.
- **Risks:** Literal bracketed pseudo-items need exact meaning preservation.
- **Study notes:** Obsolete entries show command naming migration (“Run Command…”, “Leave…”).

## `sources/desktop/plasma-workspace/po/eu/plasma_containmentactions_switchwindow.po`
- **Purpose:** Basque localization for window-switch containment action plugin.
- **Important symbols/config:** UI modes in `config.ui` (flat list, per-desktop submenu, current desktop only); “All Desktops” label reuse.
- **Dependencies:** Qt UI form + `switch.cpp`.
- **Integration role:** Controls wording of desktop window-list behavior.
- **Risks:** Very old PO revision (2018) with much newer template date; likely drift risk.
- **Study notes:** Good file to compare UI-option semantics against current Plasma behavior.

## `sources/desktop/plasma-workspace/po/eu/plasma_interactiveconsole.po`
- **Purpose:** Basque localization for Plasma/KWin interactive scripting console.
- **Important symbols/config:** Mode toggles (`Plasma`, `KWin`), execution/load/save/output labels, runtime and error strings.
- **Dependencies:** `interactiveconsole.cpp`; KDE action/toolbar/UI infrastructure.
- **Integration role:** Localizes developer tooling embedded in Plasma workspace.
- **Risks:** Script/file error messages include markup/placeholders (`<b>%1</b>`), must preserve safely.
- **Study notes:** Useful for tracing scripting-console UX states (editor, templates, runtime output).

## `sources/desktop/plasma-workspace/po/eu/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Basque localization for look-and-feel package logout/splash UX.
- **Important symbols/config:** Countdown plurals for logout/restart/shutdown, update-install variants, firmware/boot-entry notices, short button labels.
- **Dependencies:** QML (`contents/logout/Logout.qml`, `contents/splash/Splash.qml`), plural handling.
- **Integration role:** Text layer for critical session-ending dialogs and splash branding.
- **Risks:** High-impact wording (power/session actions) and plural correctness are safety-critical.
- **Study notes:** Obsolete block documents prior login/lockscreen text scope no longer active here.

## `sources/desktop/plasma-workspace/po/eu/plasma_runner_appstream.po`
- **Purpose:** Basque localization for KRunner AppStream runner (discover non-installed components).
- **Important symbols/config:** Query description string with `:q:` token; install/get action (`Get %1…`).
- **Dependencies:** `appstreamrunner.cpp`; KRunner runner API.
- **Integration role:** Surfaces package/app discovery suggestions in launcher search.
- **Risks:** Old PO revision (2021); runner descriptions can become outdated relative to backend capability.
- **Study notes:** Small file, easy to validate trigger/help text quality.

## `sources/desktop/plasma-workspace/po/eu/plasma_runner_baloosearch.po`
- **Purpose:** Basque localization for file-content/index search runner.
- **Important symbols/config:** Runner title (“File Search”), action (“Open Containing Folder”), category labels (Audio, Images, Documents, etc.).
- **Dependencies:** `baloosearchrunner.cpp`, Baloo indexing ecosystem, KRunner UI.
- **Integration role:** Provides localized result grouping/type filters for indexed search results.
- **Risks:** Category nouns must align with plural/context guidance (`msgctxt` note on Audio pluralization).
- **Study notes:** Metadata is current (2026) and includes explicit translator identity placeholders resolved.

## `sources/desktop/plasma-workspace/po/eu/plasma_runner_bookmarksrunner.po`
- **Purpose:** Basque localization for browser bookmarks runner.
- **Important symbols/config:** Query help text, keyword trigger `bookmarks`, “list all bookmarks” action.
- **Dependencies:** `bookmarksrunner.cpp`; browser bookmark providers.
- **Integration role:** Enables localized discoverability of bookmark search commands in KRunner.
- **Risks:** Very old PO revision (2014) may miss modern browser scope nuances.
- **Study notes:** Same trigger string reused with context-specific meanings.

## `sources/desktop/plasma-workspace/po/eu/plasma_runner_calculatorrunner.po`
- **Purpose:** Basque localization for calculator runner.
- **Important symbols/config:** Clipboard action, syntax/help description mentioning operators, approximation marker.
- **Dependencies:** `calculatorrunner.cpp`; math evaluation backend; clipboard integration.
- **Integration role:** Labels inline compute results and actions in KRunner.
- **Risks:** Math syntax help must stay consistent with actual parser capabilities.
- **Study notes:** Obsolete currency-rate error hints historical optional features.

## `sources/desktop/plasma-workspace/po/eu/plasma_runner_kill.po`
- **Purpose:** Basque localization for process-termination runner and its config UI.
- **Important symbols/config:** Actions (`Send SIGTERM`, `Send SIGKILL`), trigger word (`kill`), sorting criteria, config labels.
- **Dependencies:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`; process/system APIs.
- **Integration role:** Localizes dangerous system-control actions exposed in KRunner.
- **Risks:** High safety impact; ambiguous/incorrect translation could cause accidental termination. Tooltip already indicates uncertainty.
- **Study notes:** Combines runtime actions and settings in one PO; good candidate for terminology consistency checks.

## `sources/desktop/plasma-workspace/po/eu/plasma_runner_locations.po`
- **Purpose:** Basque localization for location/path runner.
- **Important symbols/config:** Generic location matching description; actions for open, launch-with, go-to, send email.
- **Dependencies:** `locationrunner.cpp`; URL/path/email handlers.
- **Integration role:** Bridges typed paths/URLs/mail targets to actionable runner results.
- **Risks:** Old revision (2018); command wording should remain unambiguous across protocols.
- **Study notes:** Covers local FS, network locations, and internet in one runner narrative.

## `sources/desktop/plasma-workspace/po/eu/plasma_runner_placesrunner.po`
- **Purpose:** Basque localization for file-manager “Places” runner.
- **Important symbols/config:** Trigger `places`; list/search descriptions.
- **Dependencies:** `placesrunner.cpp`; Dolphin/KIO places model.
- **Integration role:** Exposes bookmarked locations in KRunner.
- **Risks:** Very old translation (2014); naming may not reflect modern “Places” UX conventions.
- **Study notes:** Minimal string surface, mostly command discovery text.

## `sources/desktop/plasma-workspace/po/eu/plasma_runner_recentdocuments.po`
- **Purpose:** Basque localization for recent documents runner.
- **Important symbols/config:** Query help and “Open Containing Folder” action.
- **Dependencies:** `recentdocuments.cpp`; recent-documents tracking.
- **Integration role:** Lets users find and open recently used files via KRunner.
- **Risks:** Old PO revision (2018); potential mismatch if recent-doc provider behavior changed.
- **Study notes:** Includes obsolete “Recent Document” singular label.

## `sources/desktop/plasma-workspace/po/eu/plasma_runner_services.po`
- **Purpose:** Basque localization for application/service runner.
- **Important symbols/config:** Jump-list result format `%1 - %2`; app name/description match description.
- **Dependencies:** `servicerunner.cpp`; desktop entry/service metadata.
- **Integration role:** Core app-launch search wording in KRunner.
- **Risks:** Old revision (2020) vs newer POT; service taxonomy strings may lag.
- **Study notes:** Obsolete entries indicate historical result categories.

## `sources/desktop/plasma-workspace/po/eu/plasma_runner_sessions.po`
- **Purpose:** Basque localization for session-control runner commands.
- **Important symbols/config:** Keyword trigger sets (`logout`, `shutdown`, `restart`, `lock`, `save`, `switch user`) and matching command labels/descriptions.
- **Dependencies:** `sessionrunner.cpp`; session manager/power management integration.
- **Integration role:** Provides localized natural-language control of session/power actions in KRunner.
- **Risks:** Keyword typos/format issues (semicolon-separated) directly affect discoverability; safety-sensitive actions.
- **Study notes:** Contains rich obsolete history of older session-switch UX and warnings.

## `sources/desktop/plasma-workspace/po/eu/plasma_runner_shell.po`
- **Purpose:** Basque localization for shell command runner.
- **Important symbols/config:** Action “Run in Terminal Window”, command search description using shell syntax, “Run %1”.
- **Dependencies:** `shellrunner.cpp`; command resolution and execution path.
- **Integration role:** Human-facing text for command execution from KRunner.
- **Risks:** Old translation (2018); execution-related wording should remain explicit to avoid user confusion.
- **Study notes:** Obsolete block documents older run-as-user/password UI concepts.

## `sources/desktop/plasma-workspace/po/eu/plasma_runner_webshortcuts.po`
- **Purpose:** Basque localization for web shortcut runner.
- **Important symbols/config:** “Search %1 for %2”, DuckDuckGo bang syntax description, private/incognito window actions.
- **Dependencies:** `webshortcutrunner.cpp`; browser integration and web-shortcut providers.
- **Integration role:** Localizes quick web search actions from KRunner.
- **Risks:** Old PO revision (2022) with newer POT; browser privacy-mode naming can vary by platform.
- **Study notes:** Obsolete entries show prior verbose shortcut listing/help text format.

## `sources/desktop/plasma-workspace/po/eu/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Basque localization for solid-color wallpaper plugin config.
- **Important symbols/config:** Only color selector label/title strings.
- **Dependencies:** `contents/ui/config.qml`.
- **Integration role:** Minimal UI text for selecting background color wallpaper mode.
- **Risks:** Very old translation (2017); low complexity but may miss new options if added.
- **Study notes:** Tiny file, useful as baseline for PO pipeline sanity checks.

## `sources/desktop/plasma-workspace/po/eu/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Basque localization for image/slideshow wallpaper plugin + CLI/helper tools.
- **Important symbols/config:** Positioning modes, dynamic wallpaper switching policy, blur/solid background options, add/get/select actions, slideshow order/interval/folders, CLI messages (`plasma-apply-wallpaperimage`), file item actions (“Set as Wallpaper” targets).
- **Dependencies:** Multiple QML components, C++ tools/plugins (`plasma-apply-wallpaperimage.cpp`, `imagebackend.cpp`, `wallpaperfileitemaction.cpp`), DBus/config interactions.
- **Integration role:** End-to-end user text for wallpaper selection, slideshow management, and external “set wallpaper” actions.
- **Risks:** Large surface with many placeholders and plurals; includes error paths and security-adjacent filename quoting warning.
- **Study notes:** Rich obsolete history helps study feature evolution (geolocation timings, tiled mode, legacy dialogs).

## `sources/desktop/plasma-workspace/po/eu/plasmashell.po`
- **Purpose:** Basque localization for main Plasma shell process and shell UI/OSD messages.
- **Important symbols/config:** Version banners, bug-report actions, edit mode toggles, startup failure/OpenGL fallback messages, hardware OSD states (audio/wifi/bluetooth/power profile), panel config visibility, CLI options.
- **Dependencies:** Core C++ components (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, etc.) and QML OSD item.
- **Integration role:** Central language layer for shell lifecycle, global shortcuts, panel/desktop management, and status feedback.
- **Risks:** High-impact operational messaging; placeholders/percent escaping and short OSD text constraints must remain exact.
- **Study notes:** Template contains explicit dev/beta/RC branding strings and NVIDIA/X11 performance warning text.

## `sources/desktop/plasma-workspace/po/eu/plasmashellprivateplugin.po`
- **Purpose:** Basque localization for private shell plugin components (calendar, widget explorer, session settings, timezone selector, battery naming).
- **Important symbols/config:** Calendar section headers, month navigation labels, `kscreenlockersettings.kcfg` labels/whatsthis docs, widget category taxonomy, install/download flows, compatibility warnings.
- **Dependencies:** Mixed QML/C++/KConfig (`*.qml`, `widgetexplorer.cpp`, `plasmaappletitemmodel.cpp`, `kscreenlockersettings.kcfg`).
- **Integration role:** Supports internal shell submodules used by multiple UI surfaces (calendar popup, widget browser, timezone selector).
- **Risks:** Contains `fuzzy` entries around compatibility-warning text; large taxonomy set demands consistency.
- **Study notes:** Useful cross-cutting file for terminology normalization across shell subsystems.

## `sources/desktop/plasma-workspace/po/eu/plasmawindowed.po`
- **Purpose:** Basque localization for `plasmawindowed` host app.
- **Important symbols/config:** App title, debugger flag text, “stay alive in notification area” behavior, shell plugin and applet args descriptions, close action.
- **Dependencies:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Integration role:** Enables plasmoids to run as windowed apps with localized CLI/help/UI strings.
- **Risks:** Old PO revision (2023) with newer POT; argument/help text accuracy matters for CLI usability.
- **Study notes:** Small but functionally important for standalone plasmoid workflows.

## `sources/desktop/plasma-workspace/po/eu/session-shortcuts-kded.po`
- **Purpose:** Basque localization for KDED session-management shortcut service.
- **Important symbols/config:** Actions for logout/reboot/shutdown with and without confirmation.
- **Dependencies:** `main.cpp` in session-shortcuts daemon/plugin.
- **Integration role:** Localizes global shortcut names shown in settings and action registries.
- **Risks:** Safety-sensitive command naming; “without confirmation” wording must stay unmistakable.
- **Study notes:** Clean modern metadata (2024) and compact action surface.

## `sources/desktop/plasma-workspace/po/eu/soliduiserver.po`
- **Purpose:** Basque localization for Solid UI server prompts (device access auth).
- **Important symbols/config:** Password-required prompt with `%1` device placeholder.
- **Dependencies:** `soliduiserver.cpp`; Solid hardware/device stack.
- **Integration role:** User-facing authentication prompt when accessing protected devices.
- **Risks:** Very old PO revision (2014); security prompt clarity is critical.
- **Study notes:** Most legacy UI strings are obsolete here, leaving a narrow active surface.

