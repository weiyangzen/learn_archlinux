# Research: sources/desktop/plasma-workspace/po/mai/plasma_containmentactions_switchwindow.po

Source group: `group-012897-8f7d270e779f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/mai/plasma_containmentactions_switchwindow.po`
- **Purpose:** Maithili localization for the Plasma “switch window” containment action UI and labels.
- **Important symbols/configuration:** `msgctxt "plasma_containmentactions_switchwindow"`, options from `config.ui` (`Display all windows...`, per-desktop submenu, current desktop only), labels like `Windows`, `All Desktops`.
- **Dependencies/integration role:** Tied to Plasma containment action plugin strings referenced from `switch.cpp` and `config.ui`.
- **Risks:** Several entries are empty or marked `fuzzy`; behavior text in UI may fall back to English; translation quality uncertainty for fuzzy entries.
- **Study notes:** Header shows very old `PO-Revision-Date` (2010) vs recent POT date (2026), indicating likely untranslated drift.

## FILE: `sources/desktop/plasma-workspace/po/mai/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for KRunner bookmarks runner discovery/help text and keyword listing.
- **Important symbols/configuration:** `bookmarksrunner.cpp` strings: query description, keyword `bookmarks`, “List all web browser bookmarks.”
- **Dependencies/integration role:** Integrates with KRunner plugin for browser/Konqueror bookmark enumeration.
- **Risks:** Core keyword/help strings are untranslated, reducing discoverability in Maithili locale.
- **Study notes:** Contains context-specific duplicate keyword (`bookmarks`) entries; both should be reviewed for consistent translation policy.

## FILE: `sources/desktop/plasma-workspace/po/mai/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for KRunner calculator runner actions and help text.
- **Important symbols/configuration:** `Copy to Clipboard`, expression help (`+, -, /, *, !, ^`), prompt `Enter a common math function`, result qualifier `Approximation`.
- **Dependencies/integration role:** Used by calculator runner UI/result actions in KRunner.
- **Risks:** Most strings are untranslated; users may miss action intent (copy behavior, approximation warning).
- **Study notes:** Keep mathematical symbols unchanged; focus on clarity of instructional text.

## FILE: `sources/desktop/plasma-workspace/po/mai/plasma_runner_kill.po`
- **Purpose:** Localization for process-termination runner and its configuration UI.
- **Important symbols/configuration:** Actions `Send SIGTERM`, `Send SIGKILL`; trigger keyword `kill`; config options in `killrunner_config.ui` (`Use trigger word`, `Trigger word`, sorting by CPU usage/inverted/nothing).
- **Dependencies/integration role:** KRunner plugin + config module for process matching/termination flow.
- **Risks:** High-impact domain (killing processes); fuzzy/awkward translations can cause destructive misclicks; tooltip text is unclear.
- **Study notes:** Prioritize precise verb choices for terminate/kill semantics and clear differentiation between SIGTERM vs SIGKILL.

## FILE: `sources/desktop/plasma-workspace/po/mai/plasma_runner_locations.po`
- **Purpose:** Localization for KRunner location/file/path matching runner.
- **Important symbols/configuration:** Actions `Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`; matcher description for local/network/Internet paths.
- **Dependencies/integration role:** Bridges query results to file opener, URL handler, and mail handler actions.
- **Risks:** Main description and email action are untranslated; mixed-language UX likely.
- **Study notes:** `%1` placeholders must remain intact; action verbs should stay distinct (open/launch/go/send).

## FILE: `sources/desktop/plasma-workspace/po/mai/plasma_runner_placesrunner.po`
- **Purpose:** Localization for KRunner “places” runner (file manager locations).
- **Important symbols/configuration:** Keyword `places`; help strings for listing and query matching.
- **Dependencies/integration role:** Connects KRunner to file manager “Places” model.
- **Risks:** All listed strings appear untranslated; weak locale support for runner discoverability.
- **Study notes:** Short keyword translation decision matters: keep English trigger or provide localized alias strategy (if runner supports it).

## FILE: `sources/desktop/plasma-workspace/po/mai/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent-documents runner.
- **Important symbols/configuration:** Action `Open Containing Folder`; matcher description for recently used docs by name.
- **Dependencies/integration role:** KRunner integration with recent-documents index/history.
- **Risks:** Untranslated primary action and description reduce usability.
- **Study notes:** “Containing Folder” should be translated carefully to match file manager terminology already used in locale.

## FILE: `sources/desktop/plasma-workspace/po/mai/plasma_runner_services.po`
- **Purpose:** Localization for application/service search runner.
- **Important symbols/configuration:** Jump-list format string `%1 - %2`; description `Finds applications whose name or description match :q:`.
- **Dependencies/integration role:** KRunner app discovery, including action-level results.
- **Risks:** Both visible strings untranslated; app search guidance remains English.
- **Study notes:** Preserve `%1/%2` ordering unless grammar requires reordering supported by format placeholders.

## FILE: `sources/desktop/plasma-workspace/po/mai/plasma_runner_sessions.po`
- **Purpose:** Localization for session/power-management runner commands.
- **Important symbols/configuration:** Semicolon-delimited keyword `msgctxt` entries (e.g., `logout;log out`, `shutdown;...`), command labels (`Log Out`, `Shut Down`, `Restart`, `Lock`, `Save Session`, `Switch User`), and legacy obsolete strings.
- **Dependencies/integration role:** KRunner command execution for session control and power actions.
- **Risks:** Safety-critical commands plus many fuzzy/untranslated entries; incorrect translation could trigger wrong power/session action; obsolete history indicates churn.
- **Study notes:** Keyword format note (“split by semicolons without whitespace”) is important and should be preserved exactly in localized equivalents.

## FILE: `sources/desktop/plasma-workspace/po/mai/plasma_runner_shell.po`
- **Purpose:** Localization for shell-command runner.
- **Important symbols/configuration:** `Run in Terminal Window`, command matcher description using shell syntax, action `Run %1`.
- **Dependencies/integration role:** KRunner integration for command discovery/execution and terminal handoff.
- **Risks:** Untranslated execution-related strings may confuse users before running commands.
- **Study notes:** `%1` action text should remain concise and unambiguous due to execution risk.

## FILE: `sources/desktop/plasma-workspace/po/mai/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web shortcut search runner.
- **Important symbols/configuration:** `Search %1 for %2`, provider query description, DuckDuckGo bang syntax help, private/incognito window options.
- **Dependencies/integration role:** KRunner to browser/search-provider integration via web shortcuts.
- **Risks:** Newer privacy-mode and bang-syntax strings are untranslated; feature discoverability gap.
- **Study notes:** Dual wording (`private` vs `incognito`) should be translated consistently with browser terminology used elsewhere.

## FILE: `sources/desktop/plasma-workspace/po/mai/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization set for Plasma image wallpaper plugin, slideshow UI, wallpaper CLI helper, and file-manager wallpaper actions.
- **Important symbols/configuration:**  
  - QML UI labels in `imagepackage/...` and `slideshowpackage/...` (positioning, dynamic wallpaper switching, slideshow order/interval/folders).  
  - CLI strings from `plasma-apply-wallpaperimage.cpp` (fill mode, validation, success/error messaging).  
  - File action plugin entries (`Set as Wallpaper`, `Desktop`, `Lockscreen`, `Both`) and DBus/config error strings.
- **Dependencies/integration role:** Cross-component integration: Plasma desktop UI, wallpaper backend, command-line tool, and file item action plugin.
- **Risks:** Many untranslated/fuzzy entries in a broad user-facing surface; potential confusion in dynamic wallpaper and error-handling flows; plural forms for time units currently empty.
- **Study notes:** This file is a high-priority localization target due to breadth and user frequency; verify placeholder safety (`%1`) and plural handling (`msgid_plural`) first.

## FILE: `sources/desktop/plasma-workspace/po/mai/soliduiserver.po`
- **Purpose:** Localization for Solid UI server device-access prompt.
- **Important symbols/configuration:** Password-required prompt for device/resource `'%1' needs a password...`.
- **Dependencies/integration role:** Used in hardware/storage access workflows where Solid requests authentication.
- **Risks:** Security-sensitive prompt; translation must stay explicit and trustworthy to prevent phishing-like ambiguity.
- **Study notes:** Main active string is translated; legacy removed strings suggest older device action dialogs no longer in use.

