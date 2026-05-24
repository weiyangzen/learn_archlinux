# Research: sources/desktop/plasma-workspace/po/tok/plasma_runner_calculatorrunner.po

Source group: `group-013056-70c65774062d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/tok/plasma_runner_baloosearch.po`
- **Purpose:** Toki Pona localization for KRunner’s Baloo file-search plugin (`baloosearchrunner.cpp`).
- **Important symbols/config:** Category labels (`Audio`, `Images`, `Videos`, etc.), action text (`Open Containing Folder`), plugin title (`File Search`), translator metadata stubs.
- **Dependencies:** Depends on KRunner + Baloo indexing feature set; strings are consumed by KDE i18n at runtime.
- **Integration role:** User-facing search categories/actions in launcher results; affects discoverability and clarity of file-type filters.
- **Risks:** Mostly untranslated (`msgstr ""`), so users will see English fallback; plural form header exists but not used in shown entries.
- **Study notes:** Compare with source changes around `baloosearchrunner.cpp` line refs for added/removed file categories over time.

## `sources/desktop/plasma-workspace/po/tok/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for bookmark search/listing runner (`bookmarksrunner.cpp`).
- **Important symbols/config:** Descriptive text for query matching, trigger keyword `bookmarks` with context variants.
- **Dependencies:** Browser bookmark backends (including Konqueror path in refs) and KRunner plugin registration.
- **Integration role:** Enables bookmark lookup via command-style query and “list all bookmarks” behavior.
- **Risks:** Entire file appears untranslated and auto-generated metadata is unmaintained; keyword translation decisions may impact trigger behavior.
- **Study notes:** Validate whether keyword tokens should stay English for command compatibility vs localized aliases.

## `sources/desktop/plasma-workspace/po/tok/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner UX (`calculatorrunner.cpp`).
- **Important symbols/config:** Clipboard action, capability description, math function hint, “Approximation” context label.
- **Dependencies:** KRunner calculator parser/evaluator; clipboard integration for result action.
- **Integration role:** Communicates expression grammar and result semantics in launcher.
- **Risks:** Untranslated help text can degrade usability for non-English users; approximation label is semantically important and currently missing.
- **Study notes:** Check if locale-specific decimal/number formatting guidance is required in upstream runner docs.

## `sources/desktop/plasma-workspace/po/tok/plasma_runner_kill.po`
- **Purpose:** Localization for process termination runner and its config UI (`killrunner.cpp`, `killrunner_config.*`, `.ui`).
- **Important symbols/config:** Actions `Send SIGTERM`/`SIGKILL`, trigger word `kill`, sorting options (`CPU usage`, inverted, none), config labels.
- **Dependencies:** KRunner process model + Qt Designer UI translation extraction.
- **Integration role:** Bridges quick command execution and configuration of process matching/sorting.
- **Risks:** Untranslated destructive-action labels can cause user error; tooltip text indicates uncertain config effect (“not sure this will take effect”), suggesting potential UX ambiguity upstream.
- **Study notes:** Audit whether trigger word is configurable and whether localization should preserve canonical command.

## `sources/desktop/plasma-workspace/po/tok/plasma_runner_locations.po`
- **Purpose:** Localization for location/path runner (`locationrunner.cpp`).
- **Important symbols/config:** Actions `Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`; query description for local/network/internet paths.
- **Dependencies:** URL detection, file launcher, app chooser, mailto handling.
- **Integration role:** Multi-protocol entry point from KRunner for files, URLs, and email targets.
- **Risks:** Untranslated verb strings reduce action clarity; `%1` placeholders must be preserved exactly.
- **Study notes:** Confirm plural/grammar impacts for target language when `%1` may be path, app, or address.

## `sources/desktop/plasma-workspace/po/tok/plasma_runner_placesrunner.po`
- **Purpose:** Localization for “places” runner (`placesrunner.cpp`) listing file-manager locations.
- **Important symbols/config:** Trigger keyword `places`, list/find descriptions.
- **Dependencies:** KDE Places model from file manager stack and KRunner plugin.
- **Integration role:** Quick navigation to predefined locations (home, mounts, bookmarks).
- **Risks:** Untranslated trigger and descriptions; if keyword is localized inconsistently, discoverability drops.
- **Study notes:** Check whether runner supports multiple trigger aliases per locale.

## `sources/desktop/plasma-workspace/po/tok/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent-documents runner (`recentdocuments.cpp`).
- **Important symbols/config:** `Open Containing Folder` and query description are translated.
- **Dependencies:** Recent-document tracking subsystem + KRunner.
- **Integration role:** Surfaces recently used files by name matching.
- **Risks:** Low in shown scope; translation quality looks manually curated.
- **Study notes:** Header/team metadata is inconsistent (`Language-Team: C`) but runtime impact is negligible.

## `sources/desktop/plasma-workspace/po/tok/plasma_runner_services.po`
- **Purpose:** Localization for application/service runner (`servicerunner.cpp`).
- **Important symbols/config:** Jump-list format `%1 - %2`, app search description translated.
- **Dependencies:** App metadata index, jump-list/action providers.
- **Integration role:** Core app discovery path in KRunner.
- **Risks:** `%1 - %2` format must remain stable for action/app pairing; partial translation coverage may produce mixed-language UI.
- **Study notes:** Verify punctuation and ordering assumptions for locales with different phrase structure.

## `sources/desktop/plasma-workspace/po/tok/plasma_runner_sessions.po`
- **Purpose:** Localization for session/power command runner (`sessionrunner.cpp`).
- **Important symbols/config:** Trigger keyword lists (`logout;...`, `shutdown;...`, etc.), command labels (`Log Out`, `Shut Down`, `Restart`, etc.).
- **Dependencies:** Session manager and power management actions.
- **Integration role:** Exposes high-impact system commands through KRunner keywords.
- **Risks:** Entirely untranslated; keyword localization is sensitive because semicolon-delimited tokens define command matching behavior.
- **Study notes:** Confirm policy for keeping English triggers plus localized synonyms to avoid breaking known workflows.

## `sources/desktop/plasma-workspace/po/tok/plasma_runner_shell.po`
- **Purpose:** Localization for shell command runner (`shellrunner.cpp`).
- **Important symbols/config:** Terminal execution action, shell-syntax matching description, `Run %1`.
- **Dependencies:** Shell command discovery/execution and terminal integration.
- **Integration role:** Lets KRunner act as command launcher.
- **Risks:** Untranslated execution verbs may increase ambiguity for potentially dangerous operations.
- **Study notes:** `%1` command echo should be reviewed for escaping/display consistency in target locale.

## `sources/desktop/plasma-workspace/po/tok/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web shortcut runner (`webshortcutrunner.cpp`).
- **Important symbols/config:** Dynamic search template `Search %1 for %2`, browser query description, DuckDuckGo bang syntax hint, private/incognito actions.
- **Dependencies:** KDE web shortcuts provider + browser launch context (normal/private modes).
- **Integration role:** Turns typed shortcuts into search URLs with engine-specific routing.
- **Risks:** Untranslated strings reduce accessibility; two similar privacy-mode labels may require browser-specific disambiguation.
- **Study notes:** Validate whether both “private” and “incognito” appear conditionally by browser backend.

## `sources/desktop/plasma-workspace/po/tok/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config QML.
- **Important symbols/config:** `Color:` and `Select Background Color` translated.
- **Dependencies:** Wallpaper configuration UI (`contents/ui/config.qml`) and color picker dialogs.
- **Integration role:** Minimal but user-critical settings labels in wallpaper module.
- **Risks:** Low functional risk; coverage is complete for shown entries.
- **Study notes:** Old revision date suggests file stability rather than neglect.

## `sources/desktop/plasma-workspace/po/tok/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization surface for image/slideshow wallpaper plugin, CLI wallpaper setter, and file item actions.
- **Important symbols/config:** Positioning modes, dynamic wallpaper switching modes, slideshow ordering/timing strings (including plurals), folder management actions, CLI errors/success messages, context-menu actions (Desktop/Lockscreen/Both).
- **Dependencies:** QML UI components, `plasma-apply-wallpaperimage` CLI, D-Bus/config file operations, file manager action plugin.
- **Integration role:** Primary desktop wallpaper UX and automation interface.
- **Risks:** Mixed completeness with many untranslated/fuzzy entries; fuzzy flags indicate potentially stale translations after source text changes; plural forms for time units are empty and high-visibility.
- **Study notes:** Prioritize high-frequency UI strings (Add/Get New/Select All, time interval plurals, error paths). Preserve technical placeholders (`%1`, quotes, newline formatting) exactly.

## `sources/desktop/plasma-workspace/po/tok/plasmashell.po`
- **Purpose:** Main Toki Pona localization for Plasma Shell core UI, banners, OSD, shell actions, startup/errors.
- **Important symbols/config:** Version/preview banner labels, bug-report flows, edit mode toggles, OSD statuses (audio/network/power/touchpad), panel warnings, CLI options in `main.cpp`, and many shell action labels.
- **Dependencies:** Broad shell subsystems (desktop view, panel, OSD, shell corona, render notifier, user feedback).
- **Integration role:** High-centrality localization file affecting daily desktop interactions across multiple components.
- **Risks:** Substantial partial translation; fuzzy/outdated version-specific strings (e.g., hardcoded Plasma 6.0 dev/alpha/beta labels) can become stale as upstream changes; mixed-language OSD is user-visible.
- **Study notes:** Treat this as priority for translation QA because it spans startup failure messages and system-state notifications.

## `sources/desktop/plasma-workspace/po/tok/plasmashellprivateplugin.po`
- **Purpose:** Localization for private shell plugin components: calendar, battery names, widget explorer, session settings, timezone selector.
- **Important symbols/config:** Category labels for widgets, compatibility error texts with `%1/%2`, timezone chooser labels, session lock settings labels, pluralized event counts.
- **Dependencies:** QML views, KConfig (`kscreenlockersettings.kcfg`), widget management/install pipeline.
- **Integration role:** Supports configuration-heavy dialogs and internal shell feature panels.
- **Risks:** Almost entirely untranslated; contains many critical explanatory error strings (widget compatibility/installation failure) where fallback English may hinder troubleshooting.
- **Study notes:** High string volume suggests staged translation strategy: first actionable errors/settings, then taxonomy/category labels.

## `sources/desktop/plasma-workspace/po/tok/soliduiserver.po`
- **Purpose:** Localization for Solid UI server password prompt (`soliduiserver.cpp`).
- **Important symbols/config:** Single parameterized prompt `'%1' needs a password...` translated.
- **Dependencies:** Solid hardware/storage access prompts and authentication flow.
- **Integration role:** Appears during protected device/resource access.
- **Risks:** Low; translation exists and preserves `%1`.
- **Study notes:** Because this is security-adjacent UX, concise and unambiguous wording is especially important; current entry appears direct.

