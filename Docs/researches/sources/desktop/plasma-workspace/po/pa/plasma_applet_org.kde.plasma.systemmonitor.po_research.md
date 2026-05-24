# Research: sources/desktop/plasma-workspace/po/pa/plasma_applet_org.kde.plasma.systemmonitor.po

Source group: `group-012936-e88842c50556`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/pa/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Punjabi localization for Plasma Notifications applet/UI, including jobs, reply actions, DND, and history controls.
- **Important symbols/config:** Many `%n` placeholders and plurals; contexts like `@action`, OSD short labels, and QML/C++ source refs (`components/*.qml`, `main.qml`, `filemenu.cpp`, `globalshortcuts.cpp`).
- **Dependencies:** KDE i18n/gettext pipeline, Plasma notifications QML/C++ modules, KLocalizedString plural/context handling.
- **Integration role:** Supplies runtime strings across notification popup, history, job progress, quick actions, and global shortcuts.
- **Risks:** Several `fuzzy` entries and format-changed strings (`%3 of %2 ...`) indicate possible stale translation/placeholder-order mismatch risk.
- **Study notes:** Verify all `%1/%2/%3` argument ordering against current source and clear `fuzzy` flags after review.

### `sources/desktop/plasma-workspace/po/pa/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Punjabi strings for System Monitor applet title, sensor label formatting, config pages, and launcher action.
- **Important symbols/config:** Minimal surface: `Appearance`, `%1 Details`, `Open System Monitor…`, `%1: %2`.
- **Dependencies:** Plasma applet QML (`package/contents/ui/main.qml`, config QML).
- **Integration role:** Localizes panel widget and its config UI.
- **Risks:** PO revision (2023) is older than POT date (2025); likely missing newly added strings in broader module versions.
- **Study notes:** Compare with latest template for untranslated additions since 2023.

### `sources/desktop/plasma-workspace/po/pa/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Punjabi localization for System Tray behavior/configuration and expanded UI.
- **Important symbols/config:** Visibility modes, category labels, icon size/spacing/direction controls, warning tips, accessibility strings.
- **Dependencies:** QML files under `qml/` and KDE KUIT rich-text messages.
- **Integration role:** Controls end-user wording for tray management, hidden-item popup, and safety warnings.
- **Risks:** Multiple empty `msgstr` and `fuzzy` entries; important warning text untranslated; potential UX inconsistency.
- **Study notes:** Prioritize untranslated safety/usability tips and new orientation/spacing labels.

### `sources/desktop/plasma-workspace/po/pa/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for containment action plugin that opens/configures app launcher behavior.
- **Important symbols/config:** `Show applications by name` option and plugin config dialog title.
- **Dependencies:** `config.ui`, `launch.cpp` plugin action registration.
- **Integration role:** Affects desktop/panel right-click action plugin settings.
- **Risks:** Very old PO revision (2021) vs POT (2025), likely incomplete coverage.
- **Study notes:** Sync with current plugin strings and confirm UI option still exists unchanged.

### `sources/desktop/plasma-workspace/po/pa/plasma_containmentactions_contextmenu.po`
- **Purpose:** Punjabi strings for contextual menu containment actions (KRunner, terminal, lock, logout, display config).
- **Important symbols/config:** Action labels plus structural placeholders (`[Other Actions]`, `[Separator]`).
- **Dependencies:** `menu.cpp` action-building logic.
- **Integration role:** Localizes desktop context menu plugin entries.
- **Risks:** Fewer current strings, but old-obsolete entries show feature churn; ensure no removed labels leak.
- **Study notes:** Validate bracketed meta-items are internal markers and user-facing as intended.

### `sources/desktop/plasma-workspace/po/pa/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for window-switch containment action and its display-mode config.
- **Important symbols/config:** Radio options for all windows/submenu-by-desktop/current-desktop and action labels (`Windows`, `All Desktops`).
- **Dependencies:** `config.ui`, `switch.cpp`.
- **Integration role:** Affects alternate window navigation UI from containment actions.
- **Risks:** Extremely stale translation baseline (PO rev 2014; POT 2026); high drift probability.
- **Study notes:** Re-audit terminology for modern Plasma virtual desktop language.

### `sources/desktop/plasma-workspace/po/pa/plasma_interactiveconsole.po`
- **Purpose:** Punjabi localization for Plasma interactive scripting console UI.
- **Important symbols/config:** Toolbar mode switches (`Plasma`, `KWin`), script load/save, execute, output, runtime.
- **Dependencies:** `interactiveconsole.cpp` UI/actions.
- **Integration role:** Supports developer/admin scripting workflows in Plasma shell tooling.
- **Risks:** `Unable to load script file <b>%1</b>` untranslated; mixed translation completeness.
- **Study notes:** Check HTML-markup-bearing strings for safe translation and correct `%1` insertion.

### `sources/desktop/plasma-workspace/po/pa/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for logout/shutdown/restart screen and splash branding text.
- **Important symbols/config:** Countdown plurals, firmware/bootloader messages, action button variants (`Now`, update+restart/shutdown), splash tagline.
- **Dependencies:** QML in `contents/logout/Logout.qml` and `contents/splash/Splash.qml`.
- **Integration role:** User-visible session termination UX and startup branding.
- **Risks:** Some `fuzzy` entries around firmware/boot-entry wording; critical confirmation text must be precise.
- **Study notes:** Re-verify reboot target strings (`UEFI`, `%1` boot entry) and destructive-action labels.

### `sources/desktop/plasma-workspace/po/pa/plasma_runner_appstream.po`
- **Purpose:** Localization for KRunner AppStream runner (discover non-installed software).
- **Important symbols/config:** Query help string with `:q:` token, action label `Get %1…`.
- **Dependencies:** `appstreamrunner.cpp`, KRunner plugin API.
- **Integration role:** Enables localized software discovery prompts in launcher/search.
- **Risks:** Small file but core discovery phrasing; ambiguity in “components” translation can reduce clarity.
- **Study notes:** Ensure `:q:` token meaning is preserved in Punjabi grammar.

### `sources/desktop/plasma-workspace/po/pa/plasma_runner_baloosearch.po`
- **Purpose:** Localization for Baloo-backed file search runner categories/actions.
- **Important symbols/config:** Runner name (`File Search`), content-type buckets (Audio, Images, Documents, etc.), `Open Containing Folder`.
- **Dependencies:** `baloosearchrunner.cpp`, Baloo index/search services.
- **Integration role:** Labels search results and filters in KRunner.
- **Risks:** `File Search` untranslated; category nouns must align with expected plural semantics.
- **Study notes:** Confirm content-type taxonomy matches current Baloo MIME grouping.

### `sources/desktop/plasma-workspace/po/pa/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for bookmarks search runner.
- **Important symbols/config:** Query help, keyword trigger `bookmarks`, list-all action text.
- **Dependencies:** `bookmarksrunner.cpp` and browser bookmark providers.
- **Integration role:** KRunner query domain for web bookmarks.
- **Risks:** Very old PO revision (2009) suggests outdated wording style and missing modern strings.
- **Study notes:** Recheck trigger keywords for Punjabi users and consistency with other runner docs.

### `sources/desktop/plasma-workspace/po/pa/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner actions/help and approximation marker.
- **Important symbols/config:** `Copy to Clipboard`, math syntax help text, `Approximation`.
- **Dependencies:** `calculatorrunner.cpp`, math evaluation backend.
- **Integration role:** Localized in-line calculation UX in KRunner.
- **Risks:** Main explanatory help string untranslated; reduces discoverability.
- **Study notes:** Validate terminology for functions/operators and ensure no ambiguity between “common” and “command”.

### `sources/desktop/plasma-workspace/po/pa/plasma_runner_kill.po`
- **Purpose:** Localization for process termination runner and its config UI.
- **Important symbols/config:** Actions `Send SIGTERM/SIGKILL`, trigger word `kill`, sorting modes (`CPU usage`, inverted, none), config labels.
- **Dependencies:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`, process introspection.
- **Integration role:** Exposes safe/force terminate commands from KRunner.
- **Risks:** Old PO revision (2020); wording around destructive actions should be explicit and modern.
- **Study notes:** Confirm trigger behavior and sorting tooltip accuracy (“not sure this will take effect”).

### `sources/desktop/plasma-workspace/po/pa/plasma_runner_locations.po`
- **Purpose:** Localization for location runner covering paths, URLs, and mail targets.
- **Important symbols/config:** Actions `Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`; help text with `:q:`.
- **Dependencies:** `locationrunner.cpp`, URL/mail handlers.
- **Integration role:** Bridges typed paths/URIs to actionable launches in KRunner.
- **Risks:** Mixed punctuation/token formatting (`:q:`) in translated sentence could affect readability.
- **Study notes:** Validate distinction between open/launch/go actions for desktop file vs URL behavior.

### `sources/desktop/plasma-workspace/po/pa/plasma_runner_placesrunner.po`
- **Purpose:** Localization for “Places” runner (file manager locations).
- **Important symbols/config:** Trigger keyword `places`, list-all and matching description.
- **Dependencies:** `placesrunner.cpp`, KIO places model.
- **Integration role:** Quick access to bookmarked/mounted places via KRunner.
- **Risks:** Minimal surface, but keyword localization strategy can impact discoverability.
- **Study notes:** Confirm whether localized trigger keywords are expected/allowed or kept English-only.

### `sources/desktop/plasma-workspace/po/pa/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent documents runner.
- **Important symbols/config:** `Open Containing Folder`, help text matching `:q:`.
- **Dependencies:** `recentdocuments.cpp`, recent-docs storage.
- **Integration role:** Surfaces recently used files from search runner.
- **Risks:** PO revision from 2020; possible drift in runner capabilities.
- **Study notes:** Check if newer metadata/actions (pin/remove) exist in upstream template.

### `sources/desktop/plasma-workspace/po/pa/plasma_runner_services.po`
- **Purpose:** Localization for app/service runner search and jump-list formatting.
- **Important symbols/config:** Composite label `%1 - %2`, help text for name/description matching.
- **Dependencies:** `servicerunner.cpp`, application metadata/services database.
- **Integration role:** Primary launcher matching installed applications and app actions.
- **Risks:** Old PO revision (2020) vs newer POT; likely misses recent service-runner strings.
- **Study notes:** Verify `%1 - %2` ordering for Punjabi reading flow.

### `sources/desktop/plasma-workspace/po/pa/plasma_runner_sessions.po`
- **Purpose:** Localization for session-control runner commands (logout, shutdown, reboot, lock, save, switch user).
- **Important symbols/config:** Semicolon-separated keyword sets, command labels, descriptions.
- **Dependencies:** `sessionrunner.cpp`, session management APIs.
- **Integration role:** Enables privileged session actions through KRunner command intents.
- **Risks:** At least one `fuzzy` keyword string (`poweroff` addition); keyword quality directly affects command matching.
- **Study notes:** Validate exact synonym list semantics and no accidental whitespace around semicolons.

### `sources/desktop/plasma-workspace/po/pa/plasma_runner_shell.po`
- **Purpose:** Localization for shell command runner.
- **Important symbols/config:** `Run in Terminal Window`, matching help text, action `Run %1`.
- **Dependencies:** `shellrunner.cpp`, shell execution pipeline.
- **Integration role:** Executes shell commands via KRunner UI.
- **Risks:** Old translation baseline (2020); security-sensitive wording should stay unambiguous.
- **Study notes:** Ensure “terminal window” wording maps correctly to actual execution mode toggle.

### `sources/desktop/plasma-workspace/po/pa/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web shortcuts runner, including DuckDuckGo bang and private/incognito actions.
- **Important symbols/config:** `Search %1 for %2`, `:q:` help text, private/incognito variants.
- **Dependencies:** `webshortcutrunner.cpp`, KDE web shortcuts config providers.
- **Integration role:** Converts shortcut-style queries into browser searches.
- **Risks:** `Search using the DuckDuckGo bang syntax` untranslated; discoverability gap for a key feature.
- **Study notes:** Verify consistent treatment of private vs incognito labels across browsers.

### `sources/desktop/plasma-workspace/po/pa/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config.
- **Important symbols/config:** `Color:`, `Select Background Color`.
- **Dependencies:** `contents/ui/config.qml`.
- **Integration role:** Minimal UI text for color wallpaper selection dialog.
- **Risks:** Very old PO revision (2015), though string set is tiny and stable.
- **Study notes:** Low priority unless template gained new options.

### `sources/desktop/plasma-workspace/po/pa/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization surface for image/slideshow wallpaper plugin and CLI/helper tools.
- **Important symbols/config:** Positioning modes, dynamic wallpaper switching logic, slideshow order/timing, add/remove/select actions, CLI messages from `plasma-apply-wallpaperimage.cpp`, file item actions (desktop/lockscreen/both).
- **Dependencies:** QML UI packages, C++ backend (`plugin/imagebackend.cpp`), CLI utility, KPackage, file manager action plugin, DBus/config access.
- **Integration role:** End-to-end wallpaper management UX (GUI, command-line, file-context action).
- **Risks:** Several untranslated/fuzzy strings in critical CLI errors and selection actions; placeholder-heavy operational messages increase formatting risk.
- **Study notes:** Prioritize untranslated error paths (`invalid fill mode`, stray quote warning, missing file recognition) and verify lockscreen/desktop dual-action wording.

### `sources/desktop/plasma-workspace/po/pa/plasmashell.po`
- **Purpose:** Core Punjabi localization for Plasma Shell runtime, OSD, panel/desktop management, startup errors, preview banners, and global actions.
- **Important symbols/config:** Version banners (`KDE Plasma %1` variants), OSD state labels, crash/OpenGL fallback errors, panel warnings (NVIDIA/X11), action labels for edit mode/activity/task manager.
- **Dependencies:** Core shell C++ (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, etc.) plus QML OSD component.
- **Integration role:** Central user-facing text layer across shell lifecycle and system controls.
- **Risks:** Some empty/fuzzy strings (notably error/help text and `%1%` in QML); high impact due to shell-wide visibility.
- **Study notes:** Re-validate critical failure and performance-warning messages, and ensure terminology consistency with Plasma 6 UI.

### `sources/desktop/plasma-workspace/po/pa/plasmashellprivateplugin.po`
- **Purpose:** Localization for private shell plugin components: battery/calendar UI, widget explorer, compatibility warnings, timezone selector, session settings.
- **Important symbols/config:** Widget categories/filters, compatibility error templates with `%1/%2`, timezone labels/placeholders, screen-lock settings metadata.
- **Dependencies:** Multiple internal modules (`batterycontrol`, `calendar`, `sessionsprivate`, `shellprivate`, `timezoneselector`) and QML/C++ mix.
- **Integration role:** Supports many secondary but important shell dialogs/models.
- **Risks:** Several untranslated/fuzzy entries in compatibility and timezone UX; these are diagnostic/high-value strings.
- **Study notes:** Focus on new timezone selector strings and compatibility warnings for third-party widgets.

### `sources/desktop/plasma-workspace/po/pa/plasmawindowed.po`
- **Purpose:** Localization for `plasmawindowed` executable that runs plasmoids in standalone windows.
- **Important symbols/config:** CLI/help options (debugger, stay-alive in notification area, shell plugin, applet args), window close label.
- **Dependencies:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Integration role:** Developer/power-user tool for hosting widgets outside normal shell containment.
- **Risks:** Untranslated CLI/help text for key options can reduce usability.
- **Study notes:** Verify argument descriptions (`Arguments to pass to the plasmoid`) and tray-persistence explanation.

### `sources/desktop/plasma-workspace/po/pa/session-shortcuts-kded.po`
- **Purpose:** Localization for session management global shortcuts KDED module.
- **Important symbols/config:** Actions for logout/shutdown/reboot with and without confirmation.
- **Dependencies:** `main.cpp` in session-shortcuts daemon module, global shortcut registration.
- **Integration role:** User-visible names in shortcut settings and trigger feedback.
- **Risks:** Small file, low risk; must remain exact because actions are security/session-critical.
- **Study notes:** Confirm action names match current System Settings shortcut categories.

### `sources/desktop/plasma-workspace/po/pa/soliduiserver.po`
- **Purpose:** Localization for Solid UI server prompts, especially password-required device access.
- **Important symbols/config:** Password prompt template with `%1` device name.
- **Dependencies:** `soliduiserver.cpp`, Solid hardware/device framework.
- **Integration role:** Device access authentication UX in Plasma session.
- **Risks:** Minimal active strings; obsolete autorun texts indicate historical security-sensitive flows removed/deprecated.
- **Study notes:** Ensure the active password prompt wording is clear and non-phishable in Punjabi context.

