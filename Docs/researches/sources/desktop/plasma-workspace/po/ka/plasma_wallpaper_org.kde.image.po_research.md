# Research: sources/desktop/plasma-workspace/po/ka/plasma_wallpaper_org.kde.image.po

Source group: `group-012876-70b91c46d461`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/ka/plasma_runner_kill.po`
- **Purpose:** Georgian localization for KRunner “kill” runner (terminate processes/apps).
- **Important symbols/config:** Trigger keyword `kill`; actions `Send SIGTERM` / `Send SIGKILL`; config UI strings (`&Use trigger word`, trigger word label, sorting options like `CPU usage`, `inverted CPU usage`).
- **Dependencies/integration role:** Binds UI and action text for `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`; used by KRunner plugin and its settings panel.
- **Risks:** Translation quality issues visible (`inverted CPU usage` has odd casing, tooltip wording suggests uncertainty); could reduce clarity for destructive actions.
- **Study notes:** Check whether trigger-word behavior and sorting tooltip semantics still match current runner implementation.

### `sources/desktop/plasma-workspace/po/ka/plasma_runner_locations.po`
- **Purpose:** Georgian strings for KRunner location/file/URL matcher.
- **Important symbols/config:** Query placeholder `:q:`; result actions `Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`.
- **Dependencies/integration role:** Connected to `locationrunner.cpp`; covers local files, network locations, and internet-site handling.
- **Risks:** Ambiguous action wording may blur distinction between opening path vs launching app vs mailto.
- **Study notes:** Verify action mapping for URI schemes (`file`, `http`, `mailto`) against runner behavior.

### `sources/desktop/plasma-workspace/po/ka/plasma_runner_placesrunner.po`
- **Purpose:** Localization for Places runner (file manager places/bookmarks).
- **Important symbols/config:** Trigger `places`; descriptions for listing all locations and matching by `:q:`.
- **Dependencies/integration role:** Used by `placesrunner.cpp` for KRunner discovery and hint text.
- **Risks:** Very small catalog; if runner gains new actions, missing strings could appear untranslated.
- **Study notes:** Compare with Dolphin/KIO “Places” terminology consistency in Georgian.

### `sources/desktop/plasma-workspace/po/ka/plasma_runner_recentdocuments.po`
- **Purpose:** Georgian localization for recent-documents runner.
- **Important symbols/config:** Action `Open Containing Folder`; search description for recent documents matching `:q:`.
- **Dependencies/integration role:** Tied to `recentdocuments.cpp`; likely backed by recent-files history service.
- **Risks:** Privacy-sensitive feature; wording should clearly convey this is “recently used” data.
- **Study notes:** Confirm “Open Containing Folder” text matches same label used elsewhere for consistency.

### `sources/desktop/plasma-workspace/po/ka/plasma_runner_services.po`
- **Purpose:** Strings for application/service runner and jump-list formatting.
- **Important symbols/config:** Contextual format `%1 - %2` for “action - application”; app search description by name/description.
- **Dependencies/integration role:** Used in `servicerunner.cpp` for KRunner app results and action entries.
- **Risks:** Context-sensitive format string must preserve argument order; mistranslation can break readability of action/application pair.
- **Study notes:** Recheck against current jump-list UX to ensure separator and grammar remain natural.

### `sources/desktop/plasma-workspace/po/ka/plasma_runner_sessions.po`
- **Purpose:** Localization for session control runner (logout, shutdown, restart, lock, save session, switch user).
- **Important symbols/config:** Keyword lists in `msgctxt` (semicolon-separated tokens); command labels (`Log Out`, `Shut Down`, etc.); includes many obsolete (`#~`) historical entries.
- **Dependencies/integration role:** Bound to `sessionrunner.cpp` actions surfaced in KRunner.
- **Risks:** Keywords are functional inputs, not just labels; translating/removing aliases can reduce command discoverability.
- **Study notes:** Audit translated keyword lists to ensure English aliases and local-language aliases both behave as intended.

### `sources/desktop/plasma-workspace/po/ka/plasma_runner_shell.po`
- **Purpose:** Georgian strings for shell-command runner.
- **Important symbols/config:** `Run in Terminal Window`, `Run %1`, and description referencing common shell syntax with `:q:`.
- **Dependencies/integration role:** Used by `shellrunner.cpp` in KRunner command execution flow.
- **Risks:** Security-sensitive context; wording should make clear commands execute, not merely search.
- **Study notes:** Check whether terminal/non-terminal execution options are clearly distinguished in UI.

### `sources/desktop/plasma-workspace/po/ka/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web shortcuts runner (search engines, bang syntax, private/incognito modes).
- **Important symbols/config:** `Search %1 for %2`; DuckDuckGo bang syntax description; dual labels `private window` / `incognito window`.
- **Dependencies/integration role:** Linked to `webshortcutrunner.cpp`; integrates with browser invocation and search providers.
- **Risks:** Privacy wording differences (`private` vs `incognito`) can confuse behavior expectations.
- **Study notes:** Confirm both privacy-mode strings are mapped intentionally (likely browser-dependent variant text).

### `sources/desktop/plasma-workspace/po/ka/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Minimal localization for solid-color wallpaper plugin config.
- **Important symbols/config:** `Color:`, `Select Background Color`.
- **Dependencies/integration role:** Used in QML config UI (`contents/ui/config.qml`) for color wallpaper plugin.
- **Risks:** Low; tiny surface area.
- **Study notes:** Keep consistent with identical color-picker labels in image wallpaper module.

### `sources/desktop/plasma-workspace/po/ka/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization catalog for image/slideshow wallpaper plugin and wallpaper-apply tooling.
- **Important symbols/config:** Fill/positioning modes, dynamic wallpaper switching policy, slideshow order/interval/plurals, folder management actions, CLI errors/success messages, file-item “Set as Wallpaper” actions.
- **Dependencies/integration role:** Spans QML UI, backend C++ (`imagebackend.cpp`), CLI utility (`plasma-apply-wallpaperimage.cpp`), and file manager action plugin.
- **Risks:** 
  - Functional strings in CLI/errors must remain precise (e.g., invalid fill mode, file-not-found).
  - Plural forms heavily used; incorrect plural handling harms UX.
  - One message about stray single quote appears escaped/unusual and should be validated carefully.
- **Study notes:** High-value file for regression checks after wallpaper feature changes (dynamic variants, lockscreen/desktop dual targeting, slideshow timing).

### `sources/desktop/plasma-workspace/po/ka/plasmashell.po`
- **Purpose:** Core Georgian localization for Plasma Shell executable/UI, OSD, panel/desktop management, startup errors, and actions.
- **Important symbols/config:** Version banner variants (Dev/Beta/RC/stable), startup flags (`Enable QML Javascript debugger`, crash restart behavior, shell plugin forcing), OSD status texts (audio/network/power/touchpad), preview-banner hide confirmation referencing `kdeglobals` key `ShowDesktopPreviewBanner`.
- **Dependencies/integration role:** Used across many core modules (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, etc.); central to shell runtime UX.
- **Risks:** 
  - Some strings embed technical config keys and files; mistranslation can break recovery instructions.
  - Hardware/performance warning text (NVIDIA/X11) should stay unambiguous.
  - Fast-changing version-label paths may produce stale strings.
- **Study notes:** Prioritize consistency of critical system actions (“Show Desktop”, “Enter Edit Mode”, power/profile OSD) across shell and applets.

### `sources/desktop/plasma-workspace/po/ka/plasmashellprivateplugin.po`
- **Purpose:** Localization for private shell plugin components (calendar, widget explorer, session settings, timezone selector, battery naming, applet compatibility warnings).
- **Important symbols/config:** `kscreenlockersettings.kcfg` labels/whatsthis, widget category taxonomy, filter labels (`User-installed`, `Recently installed`), compatibility error templates with Plasma version placeholders.
- **Dependencies/integration role:** Bridges internal models/QML for widget explorer and calendar/timezone UI; supports settings metadata (`.kcfg`) and runtime warnings.
- **Risks:** 
  - Compatibility warning strings are decision-critical and version-parameterized.
  - Category/filter names affect discoverability in widget browser.
  - Timezone selector accessibility labels must remain clear.
- **Study notes:** Good candidate to map UX flow of “Get New Widgets” and install-failure paths end-to-end.

### `sources/desktop/plasma-workspace/po/ka/plasmawindowed.po`
- **Purpose:** Localization for Plasma Windowed mode (running plasmoids in standalone windows).
- **Important symbols/config:** CLI/help texts for debugger, shell plugin forcing, “stay alive in Notification Area”, applet argument passing.
- **Dependencies/integration role:** Used by `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Risks:** Option descriptions are operational; ambiguous translation could cause wrong launch behavior.
- **Study notes:** Verify wording around “notification area persistence when window closes,” since behavior impacts lifecycle expectations.

### `sources/desktop/plasma-workspace/po/ka/session-shortcuts-kded.po`
- **Purpose:** Strings for KDED session-management shortcut actions.
- **Important symbols/config:** Actions include confirmation and “without confirmation” variants for logout/shutdown/reboot.
- **Dependencies/integration role:** Connected to `main.cpp` in session-shortcuts daemon/module; likely exposed in global shortcut settings.
- **Risks:** Dangerous actions need explicit, unmistakable wording, especially “without confirmation”.
- **Study notes:** Check whether these labels match corresponding actions in runner/session dialogs to avoid contradictory terminology.

### `sources/desktop/plasma-workspace/po/ka/soliduiserver.po`
- **Purpose:** Localization for Solid UI server password prompt when accessing protected device/resource.
- **Important symbols/config:** Template `'%1' needs a password...`.
- **Dependencies/integration role:** Used by `soliduiserver.cpp` during hardware/storage/network auth prompts.
- **Risks:** Security prompt clarity is critical; placeholder `%1` must remain intact.
- **Study notes:** Compare with other authentication prompts in KDE stack for consistent trust cues and phrasing.

