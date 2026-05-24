# Research: sources/desktop/plasma-workspace/po/ru/plasma_applet_org.kde.plasma.systemmonitor.po

Source group: `group-012976-209e814e1536`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/ru/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Russian localization for Plasma Notifications applet (QML + helper C++).
- **Important symbols/config:** Dense coverage of notification lifecycle strings (reply, DND timers, job progress, OSD texts), pluralized time/file/folder/item forms; `Plural-Forms` is Russian 4-form rule.
- **Dependencies/integration:** Bound to `components/*.qml`, `FullRepresentation.qml`, `main.qml`, `filemenu.cpp`, `globalshortcuts.cpp`; loaded through KDE `ki18n` runtime.
- **Risks:** Large surface means regression risk if msgctxt/msgid drift; many obsolete (`#~`) entries show active churn; punctuation style varies (`…` vs `...`) but current entries are mostly aligned.

### `sources/desktop/plasma-workspace/po/ru/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** RU strings for System Monitor plasmoid UI/config.
- **Important symbols/config:** “Appearance”, “%1 Details”, “Sensors Details”, action “Open System Monitor…”.
- **Dependencies/integration:** Maps to `package/contents/config/*.qml` and `ui/main.qml`; depends on sensor naming from libksysguard/localized catalogs.
- **Risks:** `PO-Revision-Date` (2023) older than template (2025) suggests potential untranslated additions outside shown snippet.

### `sources/desktop/plasma-workspace/po/ru/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** RU localization for System Tray applet and config.
- **Important symbols/config:** Entry visibility modes, category labels, icon size/spacing/direction controls, risk-warning tooltips for disabling tray entries.
- **Dependencies/integration:** Tied to `qml/ConfigGeneral.qml`, `ExpandedRepresentation.qml`, hidden-items views; KUIT markup (`<nl/>`, `<application>`).
- **Risks:** `msgstr` is empty for `Quit %1` (untranslated active string); large obsolete/fuzzy history indicates recurring UX renames.

### `sources/desktop/plasma-workspace/po/ru/plasma_containmentactions_applauncher.po`
- **Purpose:** RU text for desktop containment action plugin opening app launcher.
- **Important symbols/config:** Checkbox label “Show applications by name”; plugin config title.
- **Dependencies/integration:** `config.ui`, `launch.cpp`; used in mouse/containment action settings.
- **Risks:** Very old revision (2021) vs 2025 POT; likely stale for newer strings.

### `sources/desktop/plasma-workspace/po/ru/plasma_containmentactions_contextmenu.po`
- **Purpose:** RU strings for containment context-menu actions.
- **Important symbols/config:** Actions for KRunner, terminal, lock/logout, display config; special tokens like `[Separator]`, `[Other Actions]`.
- **Dependencies/integration:** `menu.cpp`; appears in desktop/panel right-click action plugin config.
- **Risks:** Translator BUGME note about missing context indicates potential ambiguity around window titles.

### `sources/desktop/plasma-workspace/po/ru/plasma_containmentactions_switchwindow.po`
- **Purpose:** RU localization for “switch window” containment action plugin.
- **Important symbols/config:** Modes for listing windows (all, per desktop, current desktop), labels “Windows”, “All Desktops”.
- **Dependencies/integration:** `config.ui`, `switch.cpp`; integrates with virtual desktop model.
- **Risks:** Revision from 2014 is highly stale against 2026 POT.

### `sources/desktop/plasma-workspace/po/ru/plasma_interactiveconsole.po`
- **Purpose:** RU strings for Plasma interactive scripting console.
- **Important symbols/config:** Toolbar mode switches (“Plasma”, “KWin”), load/use/execute flow, runtime/error text.
- **Dependencies/integration:** `interactiveconsole.cpp`; developer tool for scripting shell/kwin.
- **Risks:** Minor typo risk in “Open Script File” translation (“Открытие файл…” grammar).

### `sources/desktop/plasma-workspace/po/ru/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** RU localization for look-and-feel package (logout/restart/shutdown/splash).
- **Important symbols/config:** Countdown plurals, update+power actions, firmware/bootloader messaging, splash branding line.
- **Dependencies/integration:** `contents/logout/Logout.qml`, `contents/splash/Splash.qml`; interacts with power/session paths.
- **Risks:** Critical UX text; plural correctness is essential; many removed legacy login/lock strings indicate migration across components.

### `sources/desktop/plasma-workspace/po/ru/plasma_runner_appstream.po`
- **Purpose:** RU strings for KRunner AppStream runner (discover non-installed software).
- **Important symbols/config:** Query description and install action “Get %1…”.
- **Dependencies/integration:** `appstreamrunner.cpp`; depends on software-center/AppStream integration.
- **Risks:** Old revision (2021) may miss newer runner capabilities.

### `sources/desktop/plasma-workspace/po/ru/plasma_runner_baloosearch.po`
- **Purpose:** RU localization for Baloo file-search runner.
- **Important symbols/config:** Runner name “File Search”, action “Open Containing Folder”, file-type category labels.
- **Dependencies/integration:** `baloosearchrunner.cpp`; depends on Baloo index and KRunner results model.
- **Risks:** Contains translator identity placeholders filled manually; keep synced with upstream metadata conventions.

### `sources/desktop/plasma-workspace/po/ru/plasma_runner_bookmarksrunner.po`
- **Purpose:** RU strings for browser bookmarks runner.
- **Important symbols/config:** Trigger/help text for listing/finding bookmarks.
- **Dependencies/integration:** `bookmarksrunner.cpp`; depends on bookmark providers (browser/KIO sources).
- **Risks:** Revision is 2010; very likely stale for modern browser integration terminology.

### `sources/desktop/plasma-workspace/po/ru/plasma_runner_calculatorrunner.po`
- **Purpose:** RU localization for calculator runner.
- **Important symbols/config:** Clipboard action, accepted operators/help text, “Approximation” marker.
- **Dependencies/integration:** `calculatorrunner.cpp`; used in KRunner math parsing/execution.
- **Risks:** Math help string must track parser features; outdated if functions/operators expanded.

### `sources/desktop/plasma-workspace/po/ru/plasma_runner_kill.po`
- **Purpose:** RU strings for process-termination runner and config UI.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger word (`kill`), sorting options (CPU usage), config labels/tooltips.
- **Dependencies/integration:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`; interacts with process model and permissions.
- **Risks:** High-sensitivity command wording; mistranslation could cause destructive user actions.

### `sources/desktop/plasma-workspace/po/ru/plasma_runner_locations.po`
- **Purpose:** RU localization for path/URL/location runner.
- **Important symbols/config:** Open/launch/go-to/email actions based on parsed query type.
- **Dependencies/integration:** `locationrunner.cpp`; integrates file paths, URLs, and mailto handling.
- **Risks:** Revision from 2013; may lag current URI/action semantics.

### `sources/desktop/plasma-workspace/po/ru/plasma_runner_placesrunner.po`
- **Purpose:** RU strings for “Places” runner (file manager locations).
- **Important symbols/config:** Trigger keyword `places`, list/find descriptions.
- **Dependencies/integration:** `placesrunner.cpp`; likely backed by KFilePlaces/KIO.
- **Risks:** Low volume but keyword translation quality impacts discoverability.

### `sources/desktop/plasma-workspace/po/ru/plasma_runner_recentdocuments.po`
- **Purpose:** RU localization for recent-documents runner.
- **Important symbols/config:** Action “Open Containing Folder”, query help text.
- **Dependencies/integration:** `recentdocuments.cpp`; depends on recent-documents store.
- **Risks:** Very old revision (2016) vs 2025 template.

### `sources/desktop/plasma-workspace/po/ru/plasma_runner_services.po`
- **Purpose:** RU strings for application/service runner.
- **Important symbols/config:** Jump-list format `%1 - %2`, matching description for app name/description.
- **Dependencies/integration:** `servicerunner.cpp`; integrates with desktop-entry/service metadata.
- **Risks:** Old revision date may miss newer categories/actions.

### `sources/desktop/plasma-workspace/po/ru/plasma_runner_sessions.po`
- **Purpose:** RU localization for session-control runner commands.
- **Important symbols/config:** Rich keyword sets (EN+RU) for logout/shutdown/reboot/lock/save/switch; action labels.
- **Dependencies/integration:** `sessionrunner.cpp`; ties KRunner to session manager/power actions.
- **Risks:** Keyword quality directly affects command matching; this file appears actively maintained (2025).

### `sources/desktop/plasma-workspace/po/ru/plasma_runner_shell.po`
- **Purpose:** RU strings for shell command runner.
- **Important symbols/config:** “Run in Terminal Window”, command matching help, “Run %1”.
- **Dependencies/integration:** `shellrunner.cpp`; integrates with shell command execution backend.
- **Risks:** Security/intent clarity matters; old translation (2016) may not reflect current safeguards.

### `sources/desktop/plasma-workspace/po/ru/plasma_runner_webshortcuts.po`
- **Purpose:** RU localization for web-shortcuts runner.
- **Important symbols/config:** Search result formatting, DuckDuckGo bang syntax hint, private/incognito window action labels.
- **Dependencies/integration:** `webshortcutrunner.cpp`; depends on web shortcut providers and browser launch options.
- **Risks:** Browser-specific term variation (“private” vs “incognito”) can confuse if backend only supports one mode.

### `sources/desktop/plasma-workspace/po/ru/plasma_wallpaper_org.kde.color.po`
- **Purpose:** RU strings for solid-color wallpaper plugin config.
- **Important symbols/config:** Color label and background color picker title.
- **Dependencies/integration:** `contents/ui/config.qml`; tiny UI surface.
- **Risks:** Minimal, but translation is very old (2015).

### `sources/desktop/plasma-workspace/po/ru/plasma_wallpaper_org.kde.image.po`
- **Purpose:** RU localization for image/slideshow wallpaper plugin, CLI tool, and file-manager actions.
- **Important symbols/config:** Fill modes, dynamic wallpaper switching modes, slideshow ordering/timing, add/get/select actions, CLI errors/success for `plasma-apply-wallpaperimage`.
- **Dependencies/integration:** Multiple QML packages, `plugin/imagebackend.cpp`, `plasma-apply-wallpaperimage.cpp`, file-item action plugin; uses KUIT and plural forms heavily.
- **Risks:** Very broad feature coverage; wording precision affects destructive actions (“Remove Wallpaper”) and error diagnosis; contains one doubled “не не” typo in a current string.

### `sources/desktop/plasma-workspace/po/ru/plasmashell.po`
- **Purpose:** Core RU localization for plasmashell (desktop shell, panel, OSD, startup/errors, actions).
- **Important symbols/config:** Version/banner labels, edit mode toggles, OSD status messages, command-line option descriptions, panel warnings, screen naming patterns.
- **Dependencies/integration:** C++ shell core (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, etc.); central runtime catalog.
- **Risks:** High-impact file; many legacy removed entries imply frequent semantic shifts; includes hardcoded historical strings like “KDE Plasma 6.0 Beta 1” that must track code paths carefully.

### `sources/desktop/plasma-workspace/po/ru/plasmashellprivateplugin.po`
- **Purpose:** RU localization for private shell plugin internals (calendar, widget explorer, timezone selector, compatibility warnings).
- **Important symbols/config:** Widget category taxonomy, “Get New Widgets”, install-failure dialogs, timezone selector labels, applet compatibility warnings.
- **Dependencies/integration:** Multiple modules (`calendar/*`, `shellprivate/*`, `timezoneselector/*`, session kcfg); supports internal QML components.
- **Risks:** Contains active `fuzzy` markers in compatibility-warning strings; these should be resolved to avoid shipping uncertain translations.

### `sources/desktop/plasma-workspace/po/ru/plasmawindowed.po`
- **Purpose:** RU strings for `plasmawindowed` host app (running plasmoids in windows).
- **Important symbols/config:** App name, CLI options (debugger, keep-alive in tray, shell plugin, applet args), close-window action.
- **Dependencies/integration:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Risks:** Revision (2024) older than POT (2026), so potential new option strings may be missing.

### `sources/desktop/plasma-workspace/po/ru/session-shortcuts-kded.po`
- **Purpose:** RU localization for KDED session-management global shortcuts.
- **Important symbols/config:** Actions for logout/shutdown/reboot with and without confirmation; module title.
- **Dependencies/integration:** `main.cpp` in session-shortcuts daemon module; feeds shortcut names in settings/UI.
- **Risks:** Action wording must stay distinct to prevent accidental no-confirmation use.

### `sources/desktop/plasma-workspace/po/ru/soliduiserver.po`
- **Purpose:** RU strings for Solid UI server prompts (device access credentials).
- **Important symbols/config:** Password-required prompt for device `%1`.
- **Dependencies/integration:** `soliduiserver.cpp`; integrates with hardware/device authorization flows.
- **Risks:** Very old translation (2009); security prompt clarity is critical and should be re-reviewed for modern UX terminology.

