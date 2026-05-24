# Research: sources/desktop/plasma-workspace/po/ms/plasma_containmentactions_switchwindow.po

Source group: `group-012906-22e58ee34af2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/ms/plasma_containmentactions_switchwindow.po`
- **Purpose:** Malay localization for the Plasma containment action plugin that switches windows.
- **Important symbols/config:** UI modes from `config.ui` (`Display all windows...`, per-desktop submenu, current-desktop-only); action labels in `switch.cpp` like `Configure Switch Window Plugin`, `Windows`, `All Desktops`.
- **Dependencies:** KDE i18n PO pipeline, Qt UI text extraction (`config.ui`), plugin code paths in `switch.cpp`.
- **Integration role:** Supplies runtime labels in plugin config dialog and window-switch menu/grouping behavior text.
- **Risks:** Several entries are marked `fuzzy`; old `PO-Revision-Date` (2010) vs recent POT (2026-04-14) suggests likely drift and untranslated nuance.
- **Study notes:** Check whether context-tagged strings (`msgctxt plasma_containmentactions_switchwindow`) are consistently translated and review fuzzy items first.

## FILE: `sources/desktop/plasma-workspace/po/ms/plasma_runner_bookmarksrunner.po`
- **Purpose:** Malay strings for KRunner bookmarks runner.
- **Important symbols/config:** Descriptive strings (`Finds web browser bookmarks matching :q:`), trigger/list keyword `bookmarks`, list action text.
- **Dependencies:** KRunner plugin text from `bookmarksrunner.cpp`; browser bookmark providers implied by runner.
- **Integration role:** Controls discoverability/help text and keyword-trigger behavior presentation in KRunner UI.
- **Risks:** Very old translation revision (2010) may not reflect current runner behavior; keyword translation (`tandalaman`) may impact user expectations if docs/UI elsewhere keep English.
- **Study notes:** Validate if keyword should remain untranslated for command compatibility in Malay locale.

## FILE: `sources/desktop/plasma-workspace/po/ms/plasma_runner_calculatorrunner.po`
- **Purpose:** Malay localization for calculator runner actions and help text.
- **Important symbols/config:** `Copy to Clipboard`, calculation description including operators `+ - / * ! ^`, `Enter a common math function`, `Approximation`.
- **Dependencies:** Runner logic in `calculatorrunner.cpp`; clipboard action integration.
- **Integration role:** Text for result actions, capability description, and approximation marker in KRunner results.
- **Risks:** Multiple empty `msgstr` and `fuzzy` entries; missing translations for key UX strings reduce localization quality.
- **Study notes:** Prioritize untranslated action labels because they are high-visibility and interaction-critical.

## FILE: `sources/desktop/plasma-workspace/po/ms/plasma_runner_kill.po`
- **Purpose:** Malay translation for process-termination runner and its config UI.
- **Important symbols/config:** Actions `Send SIGTERM`, `Send SIGKILL`; trigger word `kill`; sorting options (`CPU usage`, inverted, none); config labels in `killrunner_config.ui`.
- **Dependencies:** KRunner process listing/termination logic (`killrunner.cpp`), config module (`killrunner_config.cpp/.ui`), Unix signal semantics.
- **Integration role:** Exposes localized operational text for process kill actions and runner configuration.
- **Risks:** `Process ID: %1` untranslated; wording quality issue (`Sort by` translated awkwardly) may confuse config use; tooltip already admits uncertain effect.
- **Study notes:** Security-sensitive runner: translation clarity matters to avoid accidental SIGKILL usage; verify terminology for “terminate/kill”.

## FILE: `sources/desktop/plasma-workspace/po/ms/plasma_runner_locations.po`
- **Purpose:** Malay text for location runner (files, network paths, URLs, email links).
- **Important symbols/config:** Action verbs `Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`; query description for `:q:`.
- **Dependencies:** KRunner matching against local FS, network locations, and URI handling.
- **Integration role:** Provides localized intents for heterogeneous location results and launch paths.
- **Risks:** `Send email to %1` untranslated; broad scope runner means ambiguous verbs can reduce action confidence.
- **Study notes:** Confirm consistent Malay terminology between file actions and URL navigation actions.

## FILE: `sources/desktop/plasma-workspace/po/ms/plasma_runner_placesrunner.po`
- **Purpose:** Malay localization for “places” runner (file manager saved locations).
- **Important symbols/config:** Trigger/keyword `places`; list and search descriptions.
- **Dependencies:** KRunner + file manager places model.
- **Integration role:** Makes “places” discoverable in KRunner and labels matching behavior.
- **Risks:** Minimal string set but old revision date means potential mismatch if semantics evolved.
- **Study notes:** Verify whether translated keyword `tempat` is intended as a visible label only or also a practical trigger alias.

## FILE: `sources/desktop/plasma-workspace/po/ms/plasma_runner_recentdocuments.po`
- **Purpose:** Malay strings for recent documents runner.
- **Important symbols/config:** `Open Containing Folder`, description for matching recent docs by `:q:`.
- **Dependencies:** KRunner recent-documents backend and folder-opening action.
- **Integration role:** Localized action and explanation for recent-file search workflow.
- **Risks:** `Open Containing Folder` untranslated; user-visible primary action may appear mixed-language.
- **Study notes:** Removed obsolete string (`Recent Document`) indicates historical cleanup; check if plural/label conventions changed upstream.

## FILE: `sources/desktop/plasma-workspace/po/ms/plasma_runner_services.po`
- **Purpose:** Malay localization for application/service runner.
- **Important symbols/config:** Jump-list result formatter `%1 - %2` with explicit context; app search description.
- **Dependencies:** Service discovery/app metadata; jump-list/action extraction from `servicerunner.cpp`.
- **Integration role:** Labels app-search capability and formats action+application composite results.
- **Risks:** Composite format translation missing (`msgstr ""`) can degrade readability of jump-list results.
- **Study notes:** Context string is important; preserve placeholder order and punctuation expectations.

## FILE: `sources/desktop/plasma-workspace/po/ms/plasma_runner_sessions.po`
- **Purpose:** Malay localization for session/power-management runner commands.
- **Important symbols/config:** Keyword lists in `msgctxt` (`logout;log out`, `shutdown;...`, `restart;reboot`, `lock;lock screen`, `save;save session`, `switch user;new session`); command labels (`Log Out`, `Shut Down`, `Restart`, etc.).
- **Dependencies:** KRunner command matching, session manager, power management, lockscreen integration.
- **Integration role:** Critical command-dispatch text for system actions; also presents action names in results.
- **Risks:** Many `fuzzy` and untranslated strings, plus keyword translation tension (English keyword lists may be intentional for command matching); mistakes here can affect command discoverability/safety.
- **Study notes:** Treat keyword entries as functional config-like data, not pure prose; verify whether semicolon-separated tokens must remain exact for parser behavior.

## FILE: `sources/desktop/plasma-workspace/po/ms/plasma_runner_shell.po`
- **Purpose:** Malay localization for shell command runner.
- **Important symbols/config:** `Run in Terminal Window`, command matching description using shell syntax, action `Run %1`.
- **Dependencies:** KRunner shell execution backend and terminal invocation option.
- **Integration role:** Presents execution mode and result action labels for command matches.
- **Risks:** `fuzzy` marker on terminal action suggests possible outdated source phrasing; many obsolete privileged-run UI strings indicate historical feature changes.
- **Study notes:** Ensure current minimal UI vocabulary matches modern runner behavior (without legacy “run as different user” expectations).

## FILE: `sources/desktop/plasma-workspace/po/ms/plasma_runner_webshortcuts.po`
- **Purpose:** Malay strings for web-shortcuts runner, including modern search variants.
- **Important symbols/config:** `Search %1 for %2`, provider-specific description, DuckDuckGo bang syntax support, private/incognito search actions.
- **Dependencies:** KRunner web shortcut engine, browser launch modes (private/incognito).
- **Integration role:** Localizes search-result actions and capability hints for shortcut-driven web queries.
- **Risks:** Newer strings (`DuckDuckGo bang`, private/incognito) are untranslated; may reduce feature discoverability.
- **Study notes:** Distinguish between generic web-search phrasing and browser-mode-specific actions during translation QA.

## FILE: `sources/desktop/plasma-workspace/po/ms/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large Malay localization set for Plasma image wallpaper plugin, slideshow UI, CLI tool, and file manager wallpaper actions.
- **Important symbols/config:** 
  - QML UI labels (`Positioning`, scaling modes, dynamic wallpaper switching modes, blur/solid color background).
  - Slideshow controls (order, interval with plural forms, folder management).
  - CLI messages from `plasma-apply-wallpaperimage.cpp` (arguments, fill mode validation, success/error states, filename quote edge case).
  - File item action plugin labels (`Set as Wallpaper` -> Desktop/Lockscreen/Both).
- **Dependencies:** Plasma wallpaper plugin backend (`imagebackend.cpp`), QML packages, KPackage wallpapers, DBus/config write paths, file manager context menu plugin.
- **Integration role:** Central localization for wallpaper selection, slideshow behavior, automation (`plasma-apply-wallpaperimage`), and shell/file-manager entry points.
- **Risks:** High volume of untranslated/fuzzy strings; plural forms present and currently empty for `%1 hour/minute/second`; error-path strings untranslated can hurt troubleshooting.
- **Study notes:** Prioritize functional/error strings and pluralized interval entries, then high-frequency config labels. Keep placeholder `%1` and context annotations intact.

## FILE: `sources/desktop/plasma-workspace/po/ms/soliduiserver.po`
- **Purpose:** Malay localization for Solid UI server password prompt on protected devices/resources.
- **Important symbols/config:** Prompt: `'%1' needs a password to be accessed...`.
- **Dependencies:** Solid hardware/device layer UI prompts; KDE i18n runtime.
- **Integration role:** User-facing authentication prompt during device access flows.
- **Risks:** Core prompt is translated, but file appears mostly legacy/trimmed with several obsolete entries; may miss newer device-action texts if added elsewhere.
- **Study notes:** Verify tone and credential terminology consistency (`password` vs localized equivalent) with broader Plasma auth prompts.

