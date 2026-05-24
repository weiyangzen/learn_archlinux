# Research: sources/desktop/plasma-workspace/po/be/plasma_lookandfeel_org.kde.lookandfeel.po

Source group: `group-012712-25a4b34c44f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/be/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Belarusian localization for Plasma look-and-feel UI, mainly logout/restart/shutdown dialogs and splash text.
- **Important symbols/config:** Heavy use of pluralized countdown strings (`msgid_plural`, `%1`), action labels with accelerators (`&Restart`, `&Log Out`), and contextual comments for short button text.
- **Dependencies:** Strings come from `contents/logout/Logout.qml` and `contents/splash/Splash.qml`; depends on KDE i18n plural rules for `be`.
- **Integration role:** Drives end-user wording in session-exit flows and startup branding.
- **Risks:** Multiple `#, fuzzy` entries and some reused old translations for new semantics (UEFI/boot-loader strings), which can cause inaccurate UX text; accelerator collisions are possible.
- **Study notes:** Prioritize fuzzy cleanup around firmware/boot options and sleep/hibernate labels; verify plural forms in 1/2-4/other countdown cases.

## FILE: `sources/desktop/plasma-workspace/po/be/plasma_runner_appstream.po`
- **Purpose:** Localization for KRunner AppStream runner that suggests non-installed software/components.
- **Important symbols/config:** Runner description with query placeholder `:q:`; action text `Get %1…`.
- **Dependencies:** `appstreamrunner.cpp`; AppStream metadata + KRunner plugin framework.
- **Integration role:** Controls discover/install phrasing in launcher search results.
- **Risks:** Small catalog, but wording quality directly affects discoverability of install actions.
- **Study notes:** Check whether “Get %1…” should align with distro/software-center vocabulary in other `be` KDE modules.

## FILE: `sources/desktop/plasma-workspace/po/be/plasma_runner_baloosearch.po`
- **Purpose:** Belarusian strings for Baloo-backed file search runner.
- **Important symbols/config:** Content-type categories (`Audio`, `Images`, `Documents`, etc.), secondary action `Open Containing Folder`.
- **Dependencies:** `baloosearchrunner.cpp`, Baloo indexer, KRunner.
- **Integration role:** Labels and actions for indexed local search results.
- **Risks:** `File Search` currently untranslated (`msgstr ""`); inconsistent noun forms (e.g., “Texts” -> singular-like translation).
- **Study notes:** Audit category terminology consistency with Dolphin/Baloo UIs and fill remaining untranslated entries.

## FILE: `sources/desktop/plasma-workspace/po/be/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for bookmark search/list runner.
- **Important symbols/config:** Trigger keyword `bookmarks`, listing action text, query-match description.
- **Dependencies:** `bookmarksrunner.cpp`; browser/Konqueror bookmark sources.
- **Integration role:** Makes bookmark discovery commands understandable in KRunner.
- **Risks:** Same keyword used for multiple contexts; translation must remain stable for command discoverability.
- **Study notes:** Validate that translated “bookmarks” keyword is intended as user-typed trigger in Belarusian setups.

## FILE: `sources/desktop/plasma-workspace/po/be/plasma_runner_calculatorrunner.po`
- **Purpose:** Strings for calculator runner (inline math evaluation).
- **Important symbols/config:** Query placeholder `:q:`, operator examples (`+, -, /, *, !, ^`), action `Copy to Clipboard`, result qualifier `Approximation`.
- **Dependencies:** `calculatorrunner.cpp`; KRunner; clipboard integration.
- **Integration role:** User guidance for math input syntax and action labels on computed results.
- **Risks:** Description grammar quality can affect understanding of accepted expressions.
- **Study notes:** Confirm terminology for “common math function” and “approximation” matches KDE’s scientific/education apps.

## FILE: `sources/desktop/plasma-workspace/po/be/plasma_runner_kill.po`
- **Purpose:** Localization for process-termination runner and its config UI.
- **Important symbols/config:** Signals (`SIGTERM`, `SIGKILL`), trigger word `kill`, sort modes (`CPU usage`, inverted, none), config labels in `.ui`.
- **Dependencies:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`; KRunner + process inspection.
- **Integration role:** Exposes potentially dangerous process-kill commands with localized safeguards/options.
- **Risks:** Ambiguous or weak wording in config tooltip (“not sure this will take effect”) may reduce trust; destructive action semantics must stay precise.
- **Study notes:** Verify translation tone for terminate/kill distinctions and confirm trigger-word behavior with localized command expectations.

## FILE: `sources/desktop/plasma-workspace/po/be/plasma_runner_locations.po`
- **Purpose:** Strings for location/path runner (files, URLs, email targets).
- **Important symbols/config:** Actions `Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`; query placeholder `:q:`.
- **Dependencies:** `locationrunner.cpp`; URI handling and app association logic.
- **Integration role:** Localizes generic open/launch/navigation actions across path-like inputs.
- **Risks:** Mixed scope (local paths, network, internet, mail) increases ambiguity if verbs are not clearly distinct.
- **Study notes:** Check consistency with Dolphin/KIO verb choices for “Open”, “Go to”, and “Launch with”.

## FILE: `sources/desktop/plasma-workspace/po/be/plasma_runner_placesrunner.po`
- **Purpose:** Localization for “places” runner (file-manager locations).
- **Important symbols/config:** Trigger `places`, list-all command text, query-match description.
- **Dependencies:** `placesrunner.cpp`; file-manager places model.
- **Integration role:** Enables quick navigation to saved locations via KRunner.
- **Risks:** Terminology choice for “places/locations” should match Dolphin sidebar language.
- **Study notes:** Confirm trigger and noun form alignment with broader Belarusian KDE translations.

## FILE: `sources/desktop/plasma-workspace/po/be/plasma_runner_recentdocuments.po`
- **Purpose:** Strings for recent documents runner.
- **Important symbols/config:** Query matcher description and `Open Containing Folder` action.
- **Dependencies:** `recentdocuments.cpp`; recent-documents backend + KRunner.
- **Integration role:** Provides localized labels for recent-file search workflow.
- **Risks:** Low coverage file; any mistranslation has high visibility due to small UI surface.
- **Study notes:** Verify “recently used” phrasing consistency with KDE file dialogs.

## FILE: `sources/desktop/plasma-workspace/po/be/plasma_runner_services.po`
- **Purpose:** Localization for application/service runner.
- **Important symbols/config:** Jump-list formatting `%1 - %2`; app search description by name/description.
- **Dependencies:** `servicerunner.cpp`; desktop entry metadata and jump-list actions.
- **Integration role:** Governs labels for app launch/search results in KRunner.
- **Risks:** Dash-joined format may need locale-specific punctuation spacing standards.
- **Study notes:** Confirm action+application ordering remains natural in Belarusian.

## FILE: `sources/desktop/plasma-workspace/po/be/plasma_runner_sessions.po`
- **Purpose:** Session-control runner localization (logout, shutdown, reboot, lock, save session, switch user).
- **Important symbols/config:** Keyword lists separated by semicolons, command labels, descriptions; includes newer `poweroff` keyword.
- **Dependencies:** `sessionrunner.cpp`; session management services.
- **Integration role:** Maps typed commands to privileged session actions.
- **Risks:** Several fuzzy entries; untranslated keyword sets remain English, which may be intentional but can limit local-language discoverability.
- **Study notes:** Decide policy for localized trigger keywords vs canonical English commands; review fuzzy “Switch to a session as a different user”.

## FILE: `sources/desktop/plasma-workspace/po/be/plasma_runner_shell.po`
- **Purpose:** Localization for shell command runner.
- **Important symbols/config:** `Run in Terminal Window`, `Run %1`, query syntax help text.
- **Dependencies:** `shellrunner.cpp`; shell parsing/execution pipeline and terminal launcher.
- **Integration role:** User-facing strings around direct command execution from KRunner.
- **Risks:** Security-sensitive area; phrasing should clearly indicate command execution behavior.
- **Study notes:** Ensure “common shell syntax” translation is understandable for non-expert users.

## FILE: `sources/desktop/plasma-workspace/po/be/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web shortcut/bang-search runner.
- **Important symbols/config:** Template `Search %1 for %2`; DuckDuckGo bang mention; private/incognito variants.
- **Dependencies:** `webshortcutrunner.cpp`; web shortcuts providers and browser launch behavior.
- **Integration role:** Shapes search-action labels for web queries and provider shortcuts.
- **Risks:** Two variants (“private” vs “incognito”) may cause browser-specific inconsistency if both appear similarly.
- **Study notes:** Verify locale preference for web-shortcut term and consistency with browser localization.

## FILE: `sources/desktop/plasma-workspace/po/be/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config.
- **Important symbols/config:** Minimal settings: `Color:` and `Select Background Color`.
- **Dependencies:** `contents/ui/config.qml`; wallpaper plugin config UI.
- **Integration role:** Small but core desktop personalization path.
- **Risks:** Low functional risk; terminology should match color-picker wording elsewhere.
- **Study notes:** Keep consistent with image wallpaper plugin’s background color labels.

## FILE: `sources/desktop/plasma-workspace/po/be/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization catalog for image/slideshow/dynamic wallpaper UI, CLI helper, and file-item actions.
- **Important symbols/config:** Fill/positioning modes, dynamic wallpaper switching modes, slideshow ordering/timing pluralization, file actions (`Set as Wallpaper` Desktop/Lockscreen/Both), CLI error/success messages.
- **Dependencies:** QML (`imagepackage`, `slideshowpackage`), `plasma-apply-wallpaperimage.cpp`, `plugin/imagebackend.cpp`, file-item action plugin.
- **Integration role:** End-to-end wallpaper management UX across settings, command-line, and file manager context menus.
- **Risks:** Multiple untranslated/fuzzy entries (dynamic wallpaper options, select-all controls, timezone-like configure text) reduce completeness; quoted filename error string is delicate and must preserve punctuation.
- **Study notes:** Prioritize new dynamic-wallpaper strings and selection actions; verify plural timing forms and terminology parity with KDE settings modules.

## FILE: `sources/desktop/plasma-workspace/po/be/plasmashell.po`
- **Purpose:** Core Plasma Shell localization for desktop/panel UI, startup failures, OSD notifications, preview banner, actions, and CLI options.
- **Important symbols/config:** Version-label templates (`KDE Plasma %1` variants), OSD short strings (audio/wifi/bluetooth/touchpad/power profile), panel warnings, edit mode toggles, crash/OpenGL fallback messages.
- **Dependencies:** Many C++/QML units (`desktopview.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, `main.cpp`, etc.).
- **Integration role:** High-impact translation layer for primary desktop interactions.
- **Risks:** Contains fuzzy entries (e.g., Exit Edit Mode, Manage Desktops and Panels, `%1%` in OSD untranslated) and potentially stale hardcoded historic version strings; short OSD text must remain concise and unambiguous.
- **Study notes:** Audit fuzzy/high-visibility UI first; validate technical terms (software renderer, power modes) against KDE glossary.

## FILE: `sources/desktop/plasma-workspace/po/be/plasmashellprivateplugin.po`
- **Purpose:** Localization for internal shell plugin components (calendar, widget explorer, session settings, timezone selector, compatibility warnings).
- **Important symbols/config:** Applet categories, widget-filter labels, compatibility error templates with `%1/%2`, session lock kcfg labels, timezone selector controls.
- **Dependencies:** Mixed QML/C++ and KConfig (`kscreenlockersettings.kcfg`, calendar QML, widget explorer C++).
- **Integration role:** Supports many secondary but frequent shell flows (calendar popup, widget install/filtering, timezone selection).
- **Risks:** Several untranslated new timezone-selector strings and fuzzy compatibility/filter labels; mis-translation in compatibility warnings can mislead upgrade actions.
- **Study notes:** Focus on empty `msgstr` entries in timezone selector and category naming consistency (“Personal Information” vs existing taxonomy).

## FILE: `sources/desktop/plasma-workspace/po/be/plasmawindowed.po`
- **Purpose:** Localization for `plasmawindowed` utility (running plasmoids as standalone windows/apps).
- **Important symbols/config:** CLI options for debugger, persistent tray behavior, shell plugin, applet argument passing.
- **Dependencies:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Integration role:** Developer/power-user path for widget testing or app-like widget usage.
- **Risks:** Technical CLI phrasing must remain exact; mistranslation can break option comprehension.
- **Study notes:** Keep “Notification Area” terminology aligned with panel/tray translations in core shell catalogs.

## FILE: `sources/desktop/plasma-workspace/po/be/session-shortcuts-kded.po`
- **Purpose:** Localization for session-management global shortcuts service.
- **Important symbols/config:** Actions for logout/shutdown/reboot with and without confirmation.
- **Dependencies:** `main.cpp` in `session-shortcuts-kded`; KDED shortcut/action registration.
- **Integration role:** User-facing names shown in shortcut settings and action menus.
- **Risks:** Distinction between confirmed vs unconfirmed actions is safety-critical.
- **Study notes:** Verify consistent imperative phrasing with `plasma_runner_sessions.po` and logout UI strings.

## FILE: `sources/desktop/plasma-workspace/po/be/soliduiserver.po`
- **Purpose:** Localization for Solid UI server prompts, currently focused on password-required device access.
- **Important symbols/config:** Prompt template `'%1' needs a password...`.
- **Dependencies:** `soliduiserver.cpp`; Solid hardware/device framework.
- **Integration role:** Device-access authentication prompt text in desktop environment.
- **Risks:** Very small active catalog; archived obsolete strings suggest reduced surface but possible legacy drift.
- **Study notes:** Confirm wording clarity for storage/network device contexts and quote handling around `%1`.

