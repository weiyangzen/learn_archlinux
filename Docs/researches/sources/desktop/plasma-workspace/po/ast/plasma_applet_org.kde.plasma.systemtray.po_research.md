# Research: sources/desktop/plasma-workspace/po/ast/plasma_applet_org.kde.plasma.systemtray.po

Source group: `group-012706-89d84a105b40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/ast/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Asturian localization for System Tray applet UI/configuration strings (QML-driven tray behavior, icon sizing/spacing, visibility policies, warnings).
- **Important symbols/config:** `msgctxt` usage is heavy (`@item:inlistbox`, `@info:usagetip`, `@action:button`), plural metadata `nplurals=2; plural=n != 1;`, several `#, fuzzy` entries, many empty `msgstr`.
- **Dependencies:** Extracted from `qml/*.qml` in system tray applet; rendered via KDE i18n in Plasma shell.
- **Integration role:** Defines how tray configuration and status labels appear for `ast` locale, including safety warnings for disabling tray items.
- **Risks:** Large untranslated surface and fuzzy entries can cause mixed-language UI; tooltip/warning strings are long and context-sensitive (higher mistranslation risk).
- **Study notes:** Prioritize untranslated config-critical strings (`Direction`, `Entries`, icon-size labels, disable-risk confirmations).

## `sources/desktop/plasma-workspace/po/ast/plasma_containmentactions_applauncher.po`
- **Purpose:** Asturian strings for containment action plugin that launches applications.
- **Important symbols/config:** `config.ui` option “Show applications by name”; plugin title context `plasma_containmentactions_applauncher`.
- **Dependencies:** `config.ui`, `launch.cpp`.
- **Integration role:** Localizes desktop/panel mouse-action plugin configuration UI.
- **Risks:** Only two strings but both currently untranslated, impacting discoverability.
- **Study notes:** Low volume, quick win file.

## `sources/desktop/plasma-workspace/po/ast/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for contextual menu containment actions (KRunner, terminal, lock/logout, display config).
- **Important symbols/config:** Plugin-scoped `msgctxt`; special pseudo-items `[Other Actions]`, `[Separator]`.
- **Dependencies:** `menu.cpp`.
- **Integration role:** Controls right-click action labels in containment context menus.
- **Risks:** Untranslated operational actions reduce UX clarity for core desktop controls.
- **Study notes:** Verify bracketed pseudo-items are intentionally literal in Asturian.

## `sources/desktop/plasma-workspace/po/ast/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for “switch window” containment plugin and its display-mode configuration.
- **Important symbols/config:** Radio options in `config.ui` for desktop grouping modes; command labels like “All Desktops”.
- **Dependencies:** `config.ui`, `switch.cpp`.
- **Integration role:** Labels window-list behavior in desktop action menus.
- **Risks:** Partial translation (some translated, many empty) can make mode semantics inconsistent.
- **Study notes:** Validate translated “Ventanes”/“Tolos escritorios” against current Plasma terminology.

## `sources/desktop/plasma-workspace/po/ast/plasma_interactiveconsole.po`
- **Purpose:** Asturian strings for Plasma desktop scripting console (editor/load/save/execute/output).
- **Important symbols/config:** Mode toggles “Plasma”/“KWin”, runtime reporting (`Runtime: %1ms`), file dialogs.
- **Dependencies:** `interactiveconsole.cpp`.
- **Integration role:** Localizes developer tooling embedded in Plasma workspace.
- **Risks:** Almost fully untranslated; high impact for script debugging workflows.
- **Study notes:** Keep technical verbs (“Execute”, “Load”, “Use”) consistent with KDE dev tool lexicon.

## `sources/desktop/plasma-workspace/po/ast/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for look-and-feel package UI, especially logout/restart/shutdown screens and splash text.
- **Important symbols/config:** Many pluralized countdown strings; accelerator markers (`&Restart`); several fuzzy replacements (`Sleep/Hibernate` with mnemonic variants).
- **Dependencies:** `contents/logout/Logout.qml`, `contents/splash/Splash.qml`.
- **Integration role:** User-facing power/session confirmation language for major system transitions.
- **Risks:** Missing translations for critical shutdown/update paths; mnemonic (`&`) placement errors can break keyboard shortcuts.
- **Study notes:** Review all power-action pairs (“Now” vs delayed) together for consistency.

## `sources/desktop/plasma-workspace/po/ast/plasma_runner_appstream.po`
- **Purpose:** Localization for KRunner AppStream runner (discover not-installed software).
- **Important symbols/config:** Runner description with query placeholder `:q:`; action text `Get %1…`.
- **Dependencies:** `appstreamrunner.cpp`.
- **Integration role:** Affects software-discovery result descriptions in KRunner.
- **Risks:** Untranslated runner description degrades feature discoverability.
- **Study notes:** Preserve `:q:` token verbatim in translation.

## `sources/desktop/plasma-workspace/po/ast/plasma_runner_baloosearch.po`
- **Purpose:** Asturian strings for Baloo-based file search runner categories and actions.
- **Important symbols/config:** File type buckets (`Audio`, `Images`, `Documents`, etc.), action `Open Containing Folder`.
- **Dependencies:** `baloosearchrunner.cpp`; translator metadata placeholders still default (`Your names/emails`).
- **Integration role:** Category labels in KRunner file results.
- **Risks:** Entire category taxonomy mostly untranslated; metadata placeholders indicate incomplete localization pass.
- **Study notes:** Standardize file-type nouns across other KDE modules.

## `sources/desktop/plasma-workspace/po/ast/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for browser bookmarks runner.
- **Important symbols/config:** Trigger keyword/context `bookmarks`, list-all command wording.
- **Dependencies:** `bookmarksrunner.cpp`.
- **Integration role:** KRunner command/help text for bookmark discovery.
- **Risks:** Untranslated trigger/help text may reduce command usability.
- **Study notes:** Ensure trigger keyword choice aligns with Asturian user expectations (English vs localized term).

## `sources/desktop/plasma-workspace/po/ast/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner instructions and actions.
- **Important symbols/config:** Clipboard action, math-symbol guidance text, “Approximation” result qualifier.
- **Dependencies:** `calculatorrunner.cpp`.
- **Integration role:** User guidance in KRunner for expression evaluation.
- **Risks:** Long instructional sentence untranslated; token symbols must remain unchanged.
- **Study notes:** Confirm “Approximation” translation is mathematically idiomatic.

## `sources/desktop/plasma-workspace/po/ast/plasma_runner_kill.po`
- **Purpose:** Localization for process-kill runner and its config UI.
- **Important symbols/config:** Signals (`SIGTERM`, `SIGKILL`), trigger word `kill`, sort modes (`CPU usage`, inverted), UI labels in `killrunner_config.ui`.
- **Dependencies:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Integration role:** Supports process termination commands from KRunner.
- **Risks:** Security-sensitive action strings untranslated; tooltip text quality already uncertain in source (“It is not sure...”).
- **Study notes:** Keep technical terms exact; avoid softening destructive semantics.

## `sources/desktop/plasma-workspace/po/ast/plasma_runner_locations.po`
- **Purpose:** Localization for generic location/path/URL/email runner.
- **Important symbols/config:** Action verbs `Open`, `Launch with`, `Go to`, `Send email to`.
- **Dependencies:** `locationrunner.cpp`.
- **Integration role:** KRunner intent resolution across files, URLs, and email addresses.
- **Risks:** All key actions untranslated; ambiguity between file and URL actions.
- **Study notes:** Harmonize verb choices with Dolphin/KIO terminology.

## `sources/desktop/plasma-workspace/po/ast/plasma_runner_placesrunner.po`
- **Purpose:** Localization for “places” runner (file manager locations).
- **Important symbols/config:** Trigger `places` already translated as `llugares`; list/find descriptions.
- **Dependencies:** `placesrunner.cpp`.
- **Integration role:** Lets users query bookmarked places in KRunner.
- **Risks:** Trigger is translated but help text not; mixed language in command docs.
- **Study notes:** Check whether trigger should remain English for compatibility.

## `sources/desktop/plasma-workspace/po/ast/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent documents runner.
- **Important symbols/config:** Description with `:q:` token; action `Open Containing Folder`.
- **Dependencies:** `recentdocuments.cpp`.
- **Integration role:** KRunner recent-file retrieval UX.
- **Risks:** Untranslated description/action lowers utility for non-English users.
- **Study notes:** Reuse wording from baloo/image modules for “containing folder”.

## `sources/desktop/plasma-workspace/po/ast/plasma_runner_services.po`
- **Purpose:** Localization for service/application runner search output.
- **Important symbols/config:** Jump-list format `%1 - %2`; app search description.
- **Dependencies:** `servicerunner.cpp`.
- **Integration role:** Main app-launch search descriptions in KRunner.
- **Risks:** Search help text untranslated; format string must preserve placeholder order.
- **Study notes:** Verify punctuation style consistency across runners.

## `sources/desktop/plasma-workspace/po/ast/plasma_runner_sessions.po`
- **Purpose:** Localization for session-management runner commands (logout, shutdown, reboot, lock, save session, switch user).
- **Important symbols/config:** Semicolon-separated keyword triggers, command labels, some fuzzy updates (e.g., shutdown keyword variants, switch-user phrasing).
- **Dependencies:** `sessionrunner.cpp`.
- **Integration role:** Voice/typed power-session commands in KRunner.
- **Risks:** Keyword mistranslation directly affects command matching; partial untranslated descriptions.
- **Study notes:** Audit keyword synonyms carefully since they are functional inputs, not just display text.

## `sources/desktop/plasma-workspace/po/ast/plasma_runner_shell.po`
- **Purpose:** Localization for shell command runner.
- **Important symbols/config:** “Run in Terminal Window”, command matching description, `Run %1`.
- **Dependencies:** `shellrunner.cpp`.
- **Integration role:** User-facing labels for executing shell commands from KRunner.
- **Risks:** Untranslated execution actions in a high-frequency tool.
- **Study notes:** Keep imperative form concise to fit result rows.

## `sources/desktop/plasma-workspace/po/ast/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web-shortcut runner (search providers, bang syntax, private/incognito mode).
- **Important symbols/config:** Template `Search %1 for %2`; provider description with `:q:` token.
- **Dependencies:** `webshortcutrunner.cpp`.
- **Integration role:** KRunner web-search action labels.
- **Risks:** Untranslated privacy-mode variants may confuse browser behavior.
- **Study notes:** Distinguish “private” vs “incognito” wording if both are shown depending on browser.

## `sources/desktop/plasma-workspace/po/ast/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config.
- **Important symbols/config:** Minimal UI strings (`Color:`, `Select Background Color`).
- **Dependencies:** `contents/ui/config.qml`.
- **Integration role:** Desktop wallpaper configuration panel.
- **Risks:** Single untranslated chooser string.
- **Study notes:** Low-risk, quick completion candidate.

## `sources/desktop/plasma-workspace/po/ast/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization surface for image/slideshow wallpaper plugin and CLI helper `plasma-apply-wallpaperimage`.
- **Important symbols/config:** Fill/positioning modes, dynamic wallpaper switching options, slideshow ordering/time intervals, file actions, DBus error text, pluralized durations, translator metadata filled.
- **Dependencies:** Multiple QML components, C++ backend/plugin files, file-item action plugin.
- **Integration role:** End-to-end wallpaper UX: settings UI, file-manager integration, command-line wallpaper setting.
- **Risks:** Many untranslated strings across user paths; technical error messages and placeholders (`%1`) must remain exact; one fuzzy “Add Folder…” entry.
- **Study notes:** Prioritize actionable/error strings (`Invalid fill mode`, “file does not exist”, DBus errors) and context-tagged button labels.

## `sources/desktop/plasma-workspace/po/ast/plasmashell.po`
- **Purpose:** Core Plasma shell localization (startup errors, OSD states, panel controls, desktop edit mode, activity switching, widget/panel actions).
- **Important symbols/config:** Extensive `msgctxt` use for OSD and button roles; version-banner strings; command-line flags in `main.cpp`; warning about NVIDIA/X11 panel performance.
- **Dependencies:** Broad C++/QML surface: `desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, etc.
- **Integration role:** Central locale layer for primary desktop shell interactions.
- **Risks:** Large number of untranslated operational strings; one suspicious metadata inconsistency (`Language-Team: Assamese` while `Language: ast`); stale hardcoded translated prerelease version labels.
- **Study notes:** High-priority file for user-visible quality; validate team metadata and ensure accelerator/context correctness.

## `sources/desktop/plasma-workspace/po/ast/plasmashellprivateplugin.po`
- **Purpose:** Localization for plasmashell private plugin internals: battery/calendar widgets, session models, widget explorer categories, timezone selector, compatibility warnings.
- **Important symbols/config:** Category taxonomy, installation/update failure messages, kcfg labels (`kscreenlockersettings.kcfg`), many context-specific tooltips.
- **Dependencies:** Mixed C++, QML, and KConfigXT (`.kcfg`) resources.
- **Integration role:** Supplies text for shell-private UI components surfaced in widgets/settings dialogs.
- **Risks:** Broad untranslated area and a fuzzy category remap (“Personal Information”); compatibility-warning text is nuanced and must not invert meaning.
- **Study notes:** Translate category set consistently with existing KDE applet taxonomy.

## `sources/desktop/plasma-workspace/po/ast/plasmawindowed.po`
- **Purpose:** Localization for `plasmawindowed` executable (run plasmoids in standalone windows).
- **Important symbols/config:** CLI/help options, notification-area persistence behavior, applet argument descriptions.
- **Dependencies:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Integration role:** Developer/power-user tooling for windowed plasmoid execution.
- **Risks:** Untranslated command help weakens usability for localized CLI users.
- **Study notes:** Keep option descriptions concise; preserve technical terms like “plasmoid”.

## `sources/desktop/plasma-workspace/po/ast/session-shortcuts-kded.po`
- **Purpose:** Localization for KDED session-management shortcut actions.
- **Important symbols/config:** Actions for logout/shutdown/reboot with and without confirmation.
- **Dependencies:** `main.cpp` in session-shortcuts module.
- **Integration role:** Labels exposed in global shortcut settings and action registries.
- **Risks:** Entire action set untranslated, including destructive no-confirmation variants.
- **Study notes:** Differentiate clearly between confirmed and immediate actions.

## `sources/desktop/plasma-workspace/po/ast/soliduiserver.po`
- **Purpose:** Localization for Solid UI server password prompt when accessing protected device/resource.
- **Important symbols/config:** Single placeholder-based prompt with resource name `%1`.
- **Dependencies:** `soliduiserver.cpp`.
- **Integration role:** Device access/authentication prompt text in Plasma environment.
- **Risks:** Single untranslated but security-relevant prompt.
- **Study notes:** Ensure wording is explicit that password is required for access.

