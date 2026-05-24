# Research: sources/desktop/plasma-workspace/po/ia/plasma_lookandfeel_org.kde.lookandfeel.po

Source group: `group-012835-ed6ad1cde224`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/ia/plasma_interactiveconsole.po`
- **Purpose:** Interlingua localization for Plasma Interactive Console UI (script editor/executor for Plasma/KWin scripting modes).
- **Important symbols/config:** `&Execute`, mode buttons (`Plasma`, `KWin`), `Templates`, file actions (`Load`, `Open Script File`, `Save Script File`), output/runtime strings (`Executing script at %1`, `Runtime: %1ms`), and HTML placeholder string `<b>%1</b>`.
- **Dependencies/integration:** Bound to `interactiveconsole.cpp` message IDs; consumed via KDE `ki18n` in the scripting console UI.
- **Risks/study notes:** Placeholder/markup integrity is critical (`%1`, `<b>…</b>`). Accelerator markers (`&`) must remain unique/valid. `PO-Revision-Date` (2024) predates POT (2025), so drift risk exists.

### `sources/desktop/plasma-workspace/po/ia/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for look-and-feel package strings, mainly logout/restart/shutdown/splash screens.
- **Important symbols/config:** Extensive pluralized countdown strings, firmware/bootloader notices, action buttons (`Install Updates and Restart/Shut Down`, `Log Out`, `Cancel`), and splash branding text.
- **Dependencies/integration:** Tied to `contents/logout/Logout.qml` and `contents/splash/Splash.qml`; used in system session-exit UX.
- **Risks/study notes:** High sensitivity to plural forms and `%1` placeholders. Contains many obsolete/fuzzy historical entries; only active (non-`#~`) strings affect runtime.

### `sources/desktop/plasma-workspace/po/ia/plasma_runner_appstream.po`
- **Purpose:** Localization for KRunner AppStream runner (discover non-installed software).
- **Important symbols/config:** Query-help description (`:q:`) and action text `Get %1…`.
- **Dependencies/integration:** From `appstreamrunner.cpp`; integrated into KRunner search results.
- **Risks/study notes:** Short catalog but placeholder fidelity (`%1`) is essential. Last translation edit is older than current POT.

### `sources/desktop/plasma-workspace/po/ia/plasma_runner_baloosearch.po`
- **Purpose:** Localization for Baloo-backed file search runner.
- **Important symbols/config:** Runner name `File Search`, action `Open Containing Folder`, and category labels (Audio, Images, Videos, Documents, etc.).
- **Dependencies/integration:** `baloosearchrunner.cpp`; depends functionally on Baloo indexing/search.
- **Risks/study notes:** Category terminology consistency matters for filter UX; translator metadata placeholders are properly filled.

### `sources/desktop/plasma-workspace/po/ia/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for browser bookmarks search/list runner.
- **Important symbols/config:** Query description, trigger word/context `bookmarks`, and list-all action text.
- **Dependencies/integration:** `bookmarksrunner.cpp`; integrated in KRunner bookmark lookup.
- **Risks/study notes:** Duplicate trigger term appears in multiple contexts; consistency is important for discoverability.

### `sources/desktop/plasma-workspace/po/ia/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner.
- **Important symbols/config:** `Copy to Clipboard`, expression help text (operators `+ - / * ! ^`), prompt for math function, and `Approximation` result qualifier.
- **Dependencies/integration:** `calculatorrunner.cpp`; KRunner math evaluation/copy workflow.
- **Risks/study notes:** Operator help text should remain technically accurate; approximation label affects result trust cues.

### `sources/desktop/plasma-workspace/po/ia/plasma_runner_kill.po`
- **Purpose:** Localization for process-termination runner and its config UI.
- **Important symbols/config:** Actions `Send SIGTERM`/`Send SIGKILL`, trigger word `kill`, result lines (`Terminate %1`, `Process ID: %1`), and config labels (trigger word, sort mode, CPU usage options).
- **Dependencies/integration:** `killrunner.cpp`, `killrunner_config.cpp`, and `killrunner_config.ui`; integrates with KRunner + config module.
- **Risks/study notes:** High-impact semantics (kill behavior) require precise wording. Tooltip text appears awkward in source translation; potential QA target.

### `sources/desktop/plasma-workspace/po/ia/plasma_runner_locations.po`
- **Purpose:** Localization for location/path/network/URL runner.
- **Important symbols/config:** Query description and actions `Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`.
- **Dependencies/integration:** `locationrunner.cpp`; used for path/URI handling in KRunner.
- **Risks/study notes:** Placeholder `%1` can represent varied targets (path/app/address), so translation neutrality is important.

### `sources/desktop/plasma-workspace/po/ia/plasma_runner_placesrunner.po`
- **Purpose:** Localization for “Places” runner (file manager locations).
- **Important symbols/config:** Trigger `places`, list-all description, and query-match description.
- **Dependencies/integration:** `placesrunner.cpp`; bridges KRunner with file-manager places model.
- **Risks/study notes:** Very small catalog; trigger translation quality directly affects command discoverability.

### `sources/desktop/plasma-workspace/po/ia/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent documents runner.
- **Important symbols/config:** `Open Containing Folder` and query description for recently used documents.
- **Dependencies/integration:** `recentdocuments.cpp`; consumed by KRunner recent-doc search.
- **Risks/study notes:** Old revision date vs newer POT indicates possible untranslated additions in upstream.

### `sources/desktop/plasma-workspace/po/ia/plasma_runner_services.po`
- **Purpose:** Localization for application/service runner.
- **Important symbols/config:** Jump-list format string `%1 - %2` and app search description.
- **Dependencies/integration:** `servicerunner.cpp`; integrates app metadata and action results in KRunner.
- **Risks/study notes:** Two-place placeholder order must remain correct; typo in historical translator metadata email suggests maintenance age.

### `sources/desktop/plasma-workspace/po/ia/plasma_runner_sessions.po`
- **Purpose:** Localization for session/power control runner commands.
- **Important symbols/config:** Keyword lists (`logout`, `shutdown`, `restart`, `lock`, `save`, `switch user`) and command labels (`Log Out`, `Shut Down`, `Restart`, etc.).
- **Dependencies/integration:** `sessionrunner.cpp`; directly mapped to KRunner-triggered session actions.
- **Risks/study notes:** Keyword translations are command-surface; incorrect separators/spacing would break matching behavior.

### `sources/desktop/plasma-workspace/po/ia/plasma_runner_shell.po`
- **Purpose:** Localization for shell command runner.
- **Important symbols/config:** `Run in Terminal Window`, query syntax help, and action `Run %1`.
- **Dependencies/integration:** `shellrunner.cpp`; KRunner command execution path.
- **Risks/study notes:** Security-sensitive UX surface (command execution); wording should make execution intent explicit.

### `sources/desktop/plasma-workspace/po/ia/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web-shortcut/bang search runner.
- **Important symbols/config:** `Search %1 for %2`, provider-query description, DuckDuckGo bang syntax hint, private/incognito search actions.
- **Dependencies/integration:** `webshortcutrunner.cpp`; ties KRunner to configured web search providers.
- **Risks/study notes:** Multiple placeholders and browser-mode distinctions (private vs incognito) must stay unambiguous.

### `sources/desktop/plasma-workspace/po/ia/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper config.
- **Important symbols/config:** `Color:` and `Select Background Color`.
- **Dependencies/integration:** `contents/ui/config.qml`; used in wallpaper plugin configuration UI.
- **Risks/study notes:** Minimal catalog; low risk except consistency with other wallpaper modules.

### `sources/desktop/plasma-workspace/po/ia/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization catalog for image/slideshow wallpaper plugin and wallpaper CLI/actions.
- **Important symbols/config:** Positioning modes, dynamic wallpaper switching policies, slideshow order/interval/folder controls, add/get/select actions, CLI diagnostics in `plasma-apply-wallpaperimage.cpp`, and file-manager action plugin strings (`Set as Wallpaper`, Desktop/Lockscreen/Both).
- **Dependencies/integration:** Spans QML UI (`imagepackage`, `slideshowpackage`), backend/plugin C++, CLI tool, and file item action plugin.
- **Risks/study notes:** High placeholder density (`%1`, pluralized time units) and error text precision requirements. Active and obsolete entries coexist; avoid editing `#~` when targeting runtime changes.

### `sources/desktop/plasma-workspace/po/ia/plasmashell.po`
- **Purpose:** Core Plasma Shell localization (shell startup/options, desktop/panel actions, OSD notifications, preview banner, activity/task shortcuts).
- **Important symbols/config:** Version/banner strings, bug-report prompts, edit mode toggles, OSD state strings (audio/mic/wifi/bluetooth/power profile), panel warnings, CLI options in `main.cpp`.
- **Dependencies/integration:** Broadly tied to `desktopview.cpp`, `shellcorona.cpp`, `osd.cpp`, `panelview.cpp`, `main.cpp`, and related shell components.
- **Risks/study notes:** Very high integration surface; mistranslations can affect critical status messaging. Some strings encode config recovery steps (`ShowDesktopPreviewBanner` in `kdeglobals`) and must remain exact.

### `sources/desktop/plasma-workspace/po/ia/plasmashellprivateplugin.po`
- **Purpose:** Localization for plasmashell private plugin features (battery/calendar/session model/widget explorer/timezone selector).
- **Important symbols/config:** Battery naming, calendar section headers, month navigation, screen-lock settings labels from `.kcfg`, widget compatibility warnings, widget category taxonomy, timezone selector UI.
- **Dependencies/integration:** Mix of C++, QML, and KConfig metadata across plugin submodules.
- **Risks/study notes:** Contains user-facing compatibility diagnostics with `%1/%2` version placeholders; accuracy matters for troubleshooting. Category names should stay stable for filtering UX.

### `sources/desktop/plasma-workspace/po/ia/plasmawindowed.po`
- **Purpose:** Localization for `plasmawindowed` utility (run plasmoids in standalone windows).
- **Important symbols/config:** App name, debugger option, keep-alive-in-notification-area behavior, shell plugin forcing, applet/argument parameters, close action text.
- **Dependencies/integration:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Risks/study notes:** CLI/help strings must be precise; user misunderstanding can affect lifecycle/background behavior.

### `sources/desktop/plasma-workspace/po/ia/session-shortcuts-kded.po`
- **Purpose:** Localization for session shortcut daemon actions.
- **Important symbols/config:** Action names for logout/shutdown/reboot, including “without confirmation” variants and logout screen action.
- **Dependencies/integration:** `main.cpp` for the `session-shortcuts-kded` component; likely exposed in global shortcuts/system actions.
- **Risks/study notes:** Confirmation-bypass actions are safety-critical; wording should clearly indicate irreversible behavior.

### `sources/desktop/plasma-workspace/po/ia/soliduiserver.po`
- **Purpose:** Localization for Solid UI server prompting on protected device access.
- **Important symbols/config:** Password-required prompt with `%1` device placeholder.
- **Dependencies/integration:** `soliduiserver.cpp`; device/mount/auth workflows.
- **Risks/study notes:** Very old translation revision relative to POT; review for modernization/consistency recommended. Placeholder handling remains key.

