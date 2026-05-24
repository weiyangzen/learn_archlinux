# Research: sources/desktop/plasma-workspace/po/pt_BR/plasma_lookandfeel_org.kde.lookandfeel.po

Source group: `group-012955-2e56f670c489`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/pt_BR/plasma_interactiveconsole.po`
- **Purpose:** pt_BR localization for Plasma Interactive Console UI (script editor/executor for Plasma/KWin scripting).
- **Important symbols/config:** `&Execute`, mode toggles (`Plasma`, `KWin`), file actions (`Open Script File`, `Save Script File`), runtime/output messages (`Executing script at %1`, `Runtime: %1ms`), and error path (`Unable to load script file <b>%1</b>`).
- **Dependencies/integration:** Bound to `interactiveconsole.cpp` string IDs and KDE i18n (`kde-format`, placeholders `%1`, accelerator markers `&`).
- **Risks/study notes:** Translation uses “Runtime” untranslated; confirm style guide preference. Verify accelerator conflicts in toolbar/buttons for pt_BR.

## `sources/desktop/plasma-workspace/po/pt_BR/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** pt_BR strings for logout/restart/shutdown/splash flows in Look-and-Feel package QML.
- **Important symbols/config:** Heavy pluralization (`msgid_plural` countdowns), boot-target messaging (UEFI/boot loader/entry `%1`), action buttons (`Install Updates and Restart/Shut Down`), and splash branding text.
- **Dependencies/integration:** Mapped to `contents/logout/Logout.qml` and `contents/splash/Splash.qml`; depends on correct plural forms (`nplurals=2`).
- **Risks/study notes:** Contains many obsolete (`#~`) entries and one fuzzy obsolete item; active set seems current but churn is high. Button-length constraints (`Keep short`) should be validated in UI.

## `sources/desktop/plasma-workspace/po/pt_BR/plasma_runner_appstream.po`
- **Purpose:** Localization for KRunner AppStream runner (discover/install non-installed components).
- **Important symbols/config:** Query description string with `:q:` token and result action `Get %1…`.
- **Dependencies/integration:** Tied to `appstreamrunner.cpp`; relies on KRunner query token conventions.
- **Risks/study notes:** Very small file; low coverage risk except terminology consistency for “components” vs “apps”.

## `sources/desktop/plasma-workspace/po/pt_BR/plasma_runner_baloosearch.po`
- **Purpose:** pt_BR strings for Baloo file search runner categories/actions.
- **Important symbols/config:** Runner title (`File Search`), action (`Open Containing Folder`), media/type buckets (`Audio`, `Images`, `Videos`, etc.).
- **Dependencies/integration:** Connected to `baloosearchrunner.cpp`; depends on Baloo indexing features and KRunner category presentation.
- **Risks/study notes:** `Archives` and `Files` both translated as “Arquivos” (possible ambiguity). Check category distinctness in UI filters.

## `sources/desktop/plasma-workspace/po/pt_BR/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for browser bookmarks runner.
- **Important symbols/config:** Trigger/keyword `bookmarks`, descriptions for listing and matching `:q:`.
- **Dependencies/integration:** From `bookmarksrunner.cpp`; integrates with browser bookmark providers.
- **Risks/study notes:** Very old PO revision (2012) vs modern POT date; likely missing newer strings or outdated phrasing quality.

## `sources/desktop/plasma-workspace/po/pt_BR/plasma_runner_calculatorrunner.po`
- **Purpose:** pt_BR for calculator runner prompts and actions.
- **Important symbols/config:** Clipboard action, math-expression help text including operators (`+, -, /, *, !, ^`), approximation label.
- **Dependencies/integration:** Mapped to `calculatorrunner.cpp`; depends on parser behavior implied by help text.
- **Risks/study notes:** Ensure help text matches real supported syntax/functions (doc/runtime drift risk).

## `sources/desktop/plasma-workspace/po/pt_BR/plasma_runner_kill.po`
- **Purpose:** Localization for process-termination runner and its config UI.
- **Important symbols/config:** Signal actions (`SIGTERM`, `SIGKILL`), trigger word `kill`, process metadata (`Process ID: %1`), config options (`Sort by`, trigger word usage).
- **Dependencies/integration:** Uses `killrunner.cpp`, `killrunner_config.cpp`, and `killrunner_config.ui`.
- **Risks/study notes:** Tooltip translation (“It is not sure…”) appears semantically off in pt_BR; safety-critical context suggests extra review.

## `sources/desktop/plasma-workspace/po/pt_BR/plasma_runner_locations.po`
- **Purpose:** pt_BR for location/path runner (local/network/web/mail handling).
- **Important symbols/config:** Path-matching description and action verbs (`Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`).
- **Dependencies/integration:** Bound to `locationrunner.cpp`; interoperates with URL detection and app launching.
- **Risks/study notes:** Very old revision (2013); terminology consistency with current Dolphin/KIO wording should be checked.

## `sources/desktop/plasma-workspace/po/pt_BR/plasma_runner_placesrunner.po`
- **Purpose:** Localization for “places” runner listing file-manager locations.
- **Important symbols/config:** Keyword `places`, list-all description, match-by-query description.
- **Dependencies/integration:** From `placesrunner.cpp`; tied to file manager places model.
- **Risks/study notes:** PO is old (2011). Short command strings are sensitive to discoverability; verify modern KRunner keyword expectations.

## `sources/desktop/plasma-workspace/po/pt_BR/plasma_runner_recentdocuments.po`
- **Purpose:** pt_BR strings for recent documents runner.
- **Important symbols/config:** Query description, action `Open Containing Folder`.
- **Dependencies/integration:** `recentdocuments.cpp`; depends on recent-documents data source.
- **Risks/study notes:** Old revision (2017). Minimal surface area, but quality impact is high for common launcher usage.

## `sources/desktop/plasma-workspace/po/pt_BR/plasma_runner_services.po`
- **Purpose:** Localization for application/service runner search results.
- **Important symbols/config:** Jump-list result format `%1 - %2`, search description matching app name/description.
- **Dependencies/integration:** `servicerunner.cpp`; integrated with desktop entry metadata and action lists.
- **Risks/study notes:** Old revision (2020) and sparse active strings suggest potential lag behind current runner capabilities.

## `sources/desktop/plasma-workspace/po/pt_BR/plasma_runner_sessions.po`
- **Purpose:** pt_BR for session-management KRunner commands (logout, shutdown, restart, lock, save session, switch user).
- **Important symbols/config:** Command keyword sets (semicolon-separated), action labels, explanatory descriptions.
- **Dependencies/integration:** `sessionrunner.cpp`; depends on command-trigger matching semantics and session management backend.
- **Risks/study notes:** Keyword localization is behavior-critical. Some translated aliases differ from source nuance; test command discoverability in pt_BR.

## `sources/desktop/plasma-workspace/po/pt_BR/plasma_runner_shell.po`
- **Purpose:** Localization for shell command runner.
- **Important symbols/config:** Action `Run in Terminal Window`, query description using shell syntax, command result label `Run %1`.
- **Dependencies/integration:** `shellrunner.cpp`; relies on shell parsing/execution pipeline.
- **Risks/study notes:** Old revision (2016). Security/UX wording should stay precise to avoid ambiguity in command execution contexts.

## `sources/desktop/plasma-workspace/po/pt_BR/plasma_runner_webshortcuts.po`
- **Purpose:** pt_BR strings for web shortcut runner (search providers, bang syntax, private/incognito modes).
- **Important symbols/config:** Search template `Search %1 for %2`, provider-open description with `:q:`, DuckDuckGo bang reference, private/incognito actions.
- **Dependencies/integration:** `webshortcutrunner.cpp`; depends on browser integration and web shortcut registry.
- **Risks/study notes:** Old revision (2022) vs newer POT (2026-03) indicates probable untranslated new strings elsewhere; verify full coverage.

## `sources/desktop/plasma-workspace/po/pt_BR/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config.
- **Important symbols/config:** Minimal UI labels (`Color:`, `Select Background Color`).
- **Dependencies/integration:** `contents/ui/config.qml`; part of wallpaper configuration stack.
- **Risks/study notes:** Very old translation (2014) but tiny stable surface; low functional risk.

## `sources/desktop/plasma-workspace/po/pt_BR/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large pt_BR catalog for image/slideshow wallpaper plugin, CLI tool, backend actions, and file-item plugin.
- **Important symbols/config:** Fill/position modes, dynamic wallpaper switching modes, slideshow order/timing/plurals, add/remove/select actions, CLI diagnostics (`Invalid fill mode`, missing file), context menu (`Set as Wallpaper` for Desktop/Lockscreen/Both).
- **Dependencies/integration:** Crosses QML (`imagepackage`, `slideshowpackage`), C++ (`plasma-apply-wallpaperimage.cpp`, `plugin/imagebackend.cpp`), and file action plugin (`wallpaperfileitemactionplugin`).
- **Risks/study notes:** Broad integration makes placeholder/plural correctness critical. One translation line around single-quote filename warning appears awkward (“unidade de aspas simples”); review for clarity.

## `sources/desktop/plasma-workspace/po/pt_BR/plasmashell.po`
- **Purpose:** Core pt_BR localization for `plasmashell` runtime UI, OSD notifications, startup errors, panel/desktop actions, and CLI options.
- **Important symbols/config:** Version/banner labels, bug-report/preview-banner actions, startup failure OpenGL message, OSD state strings (audio/network/power/input), panel warnings (NVIDIA/X11), desktop/panel management actions.
- **Dependencies/integration:** Spans many components (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, etc.); central to shell UX.
- **Risks/study notes:** High-impact file; any mistranslation propagates widely. Contains hardcoded historic version strings (6.0 Dev/Alpha/Beta/RC) and generic `%1` version paths; verify fallback logic and consistency.

## `sources/desktop/plasma-workspace/po/pt_BR/plasmashellprivateplugin.po`
- **Purpose:** pt_BR for private shell plugin internals: battery/calendar/session/widget explorer/timezone selector UI.
- **Important symbols/config:** Widget compatibility warnings across Plasma versions, widget categories/filters, install/download flows, calendar navigation labels, timezone selector labels, kcfg strings for lock timeout.
- **Dependencies/integration:** Mixed C++, QML, and KConfig (`kscreenlockersettings.kcfg`) across shell-private modules.
- **Risks/study notes:** Large functional spread; terminology consistency (widget/plasmoid/session/timezone) is important. Includes user-facing compatibility errors where precision matters.

## `sources/desktop/plasma-workspace/po/pt_BR/plasmawindowed.po`
- **Purpose:** Localization for `plasmawindowed` executable (running plasmoids in standalone windows).
- **Important symbols/config:** App name, debugger option, tray-survival behavior when window closes, shell plugin forcing, applet argument descriptions, close action.
- **Dependencies/integration:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Risks/study notes:** PO revision is from 2023 while POT is 2026; likely outdated coverage for newer options/messages.

## `sources/desktop/plasma-workspace/po/pt_BR/session-shortcuts-kded.po`
- **Purpose:** pt_BR strings for session shortcut daemon actions.
- **Important symbols/config:** Global actions for showing logout screen, logout/shutdown/reboot with and without confirmation.
- **Dependencies/integration:** `main.cpp` in session-shortcuts KDED module; likely mapped to global shortcuts/actions framework.
- **Risks/study notes:** Behavior-critical wording (“without confirmation”) should remain unambiguous to prevent accidental destructive actions.

## `sources/desktop/plasma-workspace/po/pt_BR/soliduiserver.po`
- **Purpose:** Localization for Solid UI server password prompt when accessing protected device/resource.
- **Important symbols/config:** Prompt template with `%1` target name requiring password.
- **Dependencies/integration:** `soliduiserver.cpp`; integrates with device access/auth flows.
- **Risks/study notes:** Very small surface, but security UX-sensitive; prompt should clearly indicate what credential is requested.

