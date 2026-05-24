# Research: sources/desktop/plasma-workspace/po/he/plasma_wallpaper_org.kde.image.po

Source group: `group-012819-ceccbff67a2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/he/plasma_runner_sessions.po`
- **Purpose:** Hebrew localization for KRunner’s session-management runner (logout, shutdown, reboot, lock, save session, switch user).
- **Important symbols/config:** PO header includes `Plural-Forms` for Hebrew and `msgctxt`-scoped keyword lists (semicolon-delimited) used for command matching hints; source anchors are `sessionrunner.cpp`.
- **Dependencies:** KDE i18n pipeline (`gettext`/PO + `kde-format`), KRunner session runner implementation.
- **Integration role:** Supplies Hebrew UI labels/descriptions and keyword synonyms shown and searched in KRunner session actions.
- **Risks:** Large set of `#~` obsolete entries indicates historical behavior drift; keyword translation quality directly affects discoverability.
- **Study notes:** Verify keyword strings against current runner behavior (especially switch/new session semantics) and review obsolete entries for intentional removals.

## FILE: `sources/desktop/plasma-workspace/po/he/plasma_runner_shell.po`
- **Purpose:** Hebrew strings for KRunner shell-command runner.
- **Important symbols/config:** Core strings are `Run in Terminal Window`, command matching description, and `Run %1`; includes many obsolete legacy auth/UI strings.
- **Dependencies:** `shellrunner.cpp`, KDE runner framework, PO tooling.
- **Integration role:** Localizes how shell command execution actions are presented in launcher search.
- **Risks:** `PO-Revision-Date` (2023) is older than template date, so newer upstream strings may be untranslated elsewhere.
- **Study notes:** Confirm no active code still expects removed “run as different user” UI strings.

## FILE: `sources/desktop/plasma-workspace/po/he/plasma_runner_webshortcuts.po`
- **Purpose:** Hebrew localization for web shortcut runner (search-provider and DuckDuckGo bang flows).
- **Important symbols/config:** Parameterized action text `Search %1 for %2`; dual privacy actions (`private` and `incognito` window) from `webshortcutrunner.cpp`.
- **Dependencies:** Web shortcut runner logic, browser invocation paths, KDE i18n runtime.
- **Integration role:** Provides localized query/action text for provider-backed web searches from KRunner.
- **Risks:** Template date is newer than PO revision date; potential lag for new strings/features.
- **Study notes:** Check if both private/incognito variants are conditionally shown per browser backend and whether wording should stay distinct in Hebrew.

## FILE: `sources/desktop/plasma-workspace/po/he/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Hebrew localization for solid-color wallpaper plugin settings.
- **Important symbols/config:** Minimal UI surface (`Color:`, `Select Background Color`) mapped to `contents/ui/config.qml`.
- **Dependencies:** QML config UI for wallpaper plugin, KDE translation loading.
- **Integration role:** Localizes wallpaper configuration dialog for color mode.
- **Risks:** Very small file, but low review frequency can leave style inconsistent with related wallpaper modules.
- **Study notes:** Keep terminology aligned with image wallpaper module’s background-color wording.

## FILE: `sources/desktop/plasma-workspace/po/he/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Comprehensive Hebrew localization for image/slideshow wallpaper plugin and wallpaper CLI/action helpers.
- **Important symbols/config:** Covers QML config/delegates, slideshow ordering/timers/plurals, dynamic wallpaper switching modes, CLI messages from `plasma-apply-wallpaperimage.cpp`, and file manager action plugin strings.
- **Dependencies:** Multiple components (`imagepackage`, `slideshowpackage`, plugin backend C++, file item action plugin, KPackage wallpaper handling, DBus error paths).
- **Integration role:** User-facing text across wallpaper selection, slideshow behavior, dynamic light/dark/day-night switching, and command-line wallpaper application.
- **Risks:** High surface area; pluralization/time-unit strings and technical error messages are easy regression points. Contains obsolete/fuzzy legacy entries that can confuse maintenance.
- **Study notes:** Prioritize validation of `%1` placeholders, fill-mode error wording, and Hebrew plural forms in hour/minute/second strings.

## FILE: `sources/desktop/plasma-workspace/po/he/plasmashell.po`
- **Purpose:** Hebrew localization for core Plasma Shell UI, CLI options, OSD notifications, panel/desktop actions, and compatibility warnings.
- **Important symbols/config:** Extensive `msgctxt` usage for OSD brevity and action context; includes version-banner strings, edit-mode toggles, power profile OSD, and startup failure diagnostics.
- **Dependencies:** Broad shell codepaths (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, etc.), KI18n/KUIT formatting.
- **Integration role:** Primary localization layer for core shell interactions and diagnostics.
- **Risks:** Very broad scope increases inconsistency risk; some embedded fixed-version strings (e.g., explicit 6.0 variants) can become stale if not matched by runtime logic.
- **Study notes:** Audit short OSD labels for consistency, check KUIT markup safety (`<nl/>`, `<icode>`, `<filename>`), and verify version-banner coverage against current release channels.

## FILE: `sources/desktop/plasma-workspace/po/he/plasmashellprivateplugin.po`
- **Purpose:** Hebrew localization for internal Plasma shell private plugin surfaces (calendar, batteries, widget explorer, timezone selector, session/private settings labels).
- **Important symbols/config:** Includes `kscreenlockersettings.kcfg` labels/whatsthis text, widget compatibility warnings, applet category taxonomy, and timezone selector UI.
- **Dependencies:** Private shell plugin modules (QML + C++), KConfigXT (`.kcfg`), widget explorer/install paths.
- **Integration role:** Localizes internal but user-visible tooling around widgets, calendar agenda sections, and timezone selection.
- **Risks:** Category and compatibility strings are policy-sensitive; mistranslation can mislead during widget install/compatibility checks.
- **Study notes:** Validate compatibility warning variants (`older/newer Plasma`) and ensure category terms align with other KDE catalogs.

## FILE: `sources/desktop/plasma-workspace/po/he/plasmawindowed.po`
- **Purpose:** Hebrew localization for Plasma Windowed mode (running plasmoids in standalone windows).
- **Important symbols/config:** CLI/help strings for debugger flag, forced plugin loading, keep-alive behavior in notification area, applet arguments.
- **Dependencies:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Integration role:** Localizes command-line help and window actions in the standalone plasmoid host.
- **Risks:** Metadata is relatively sparse (`Last-Translator` empty), indicating possible maintenance gaps.
- **Study notes:** Check terminology consistency for `plasmoid`, shell plugin, and “Notification Area” with broader Plasma Hebrew style.

## FILE: `sources/desktop/plasma-workspace/po/he/session-shortcuts-kded.po`
- **Purpose:** Hebrew strings for session-management global shortcut actions exposed by KDED module.
- **Important symbols/config:** Action names for logout/shutdown/reboot with and without confirmation; `@action` context on logout screen entry.
- **Dependencies:** `main.cpp` in session-shortcuts component, KDED shortcut/action system.
- **Integration role:** Presents localized action labels in shortcut settings and action dispatch surfaces.
- **Risks:** Safety-critical wording (“without confirmation”) must stay unambiguous.
- **Study notes:** Verify labels remain distinct in shortcut UIs where space is constrained.

## FILE: `sources/desktop/plasma-workspace/po/he/soliduiserver.po`
- **Purpose:** Hebrew localization for Solid UI server prompts related to device access/authentication.
- **Important symbols/config:** Active catalog currently has one password-required prompt with `%1` device placeholder.
- **Dependencies:** `soliduiserver.cpp`, device notification/auth flow.
- **Integration role:** Localizes runtime prompt when secure or protected devices require credentials.
- **Risks:** Very small active set plus many obsolete entries suggests reduced feature surface; remaining prompt must be precise to avoid user confusion.
- **Study notes:** Confirm quote punctuation and placeholder rendering directionality in RTL context.

