# Research: sources/desktop/plasma-workspace/po/hsb/plasma_applet_org.kde.plasma.notifications.po

Source group: `group-012828-acdf19c738fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/hsb/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Upper Sorbian (`hsb`) localization catalog for Plasma Notifications applet UI (notification list, job progress, DND mode, actions).
- **Important symbols/config:** `Plural-Forms: nplurals=4...`; many context-tagged entries (`msgctxt`) for short labels/OSD text; references span QML and C++ (`components/*.qml`, `main.qml`, `filemenu.cpp`, `globalshortcuts.cpp`).
- **Dependencies:** KDE Gettext/i18n pipeline, Plasma notification applet components, KIO job/progress UI strings.
- **Integration role:** Provides runtime translated strings for notifications popup, history, action buttons, and progress text formatting.
- **Risks:** Multiple `msgstr ""` untranslated entries; many `#, fuzzy` markers; source format-string evolution (`%2/%3` changes) could cause stale or awkward output if not reviewed.
- **Study notes:** Prioritize fuzzy/untranslated entries tied to core actions (`View`, `Speed`, DND status lines) and validate placeholder ordering/plural forms with `msgfmt --check`.

### `sources/desktop/plasma-workspace/po/hsb/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** `hsb` localization for look-and-feel package strings, mainly logout/restart/shutdown dialog and splash text.
- **Important symbols/config:** Timer/countdown pluralized strings; action button labels with accelerators (`&Restart`, `&Shut Down`); firmware/boot-loader status strings.
- **Dependencies:** QML views under `contents/logout/Logout.qml` and `contents/splash/Splash.qml`; KDE i18n context disambiguation.
- **Integration role:** Localizes critical session-end UX and startup branding text.
- **Risks:** Several new update-related strings are untranslated; fuzzy entries on firmware/boot loader messaging can produce inaccurate semantics in high-impact dialogs.
- **Study notes:** Review accelerator collisions in Sorbian labels and ensure plural countdown strings read naturally for all 4 plural classes.

### `sources/desktop/plasma-workspace/po/hsb/plasma_runner_locations.po`
- **Purpose:** `hsb` strings for KRunner “locations” runner (files, directories, URLs, mailto-like actions).
- **Important symbols/config:** Descriptive runner text and action labels (`Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`).
- **Dependencies:** `locationrunner.cpp`, KRunner match/action rendering.
- **Integration role:** Controls what users see for location query matches and actions in launcher/search UI.
- **Risks:** Entire active set appears untranslated (`msgstr ""`), degrading UX consistency for Sorbian users.
- **Study notes:** Validate `%1` substitution grammar for destination/object forms in Sorbian.

### `sources/desktop/plasma-workspace/po/hsb/plasma_runner_recentdocuments.po`
- **Purpose:** `hsb` localization for KRunner recent-documents runner.
- **Important symbols/config:** Core strings are “Open Containing Folder” and runner description (“Looks for documents recently used…”).
- **Dependencies:** `recentdocuments.cpp`, recent files infrastructure.
- **Integration role:** Provides labels/help text for recent document matches in KRunner.
- **Risks:** Current active strings are untranslated; historical obsolete entry exists but does not help current UI.
- **Study notes:** Confirm terminology consistency with other modules using “Open Containing Folder”.

### `sources/desktop/plasma-workspace/po/hsb/plasma_runner_sessions.po`
- **Purpose:** `hsb` localization for KRunner session-management runner (logout, shutdown, reboot, lock, save session, switch user).
- **Important symbols/config:** Keyword lists in `msgctxt` with semicolon-separated triggers; command labels (`Log Out`, `Shut Down`, etc.) and descriptions.
- **Dependencies:** `sessionrunner.cpp`, KRunner keyword matching behavior, session/power backends.
- **Integration role:** Affects both discoverability (typed keywords) and displayed actions for session commands.
- **Risks:** Fuzzy entries on keywords can break intent matching if not properly localized; untranslated command labels reduce usability.
- **Study notes:** Treat keyword strings as functional config, not only UI text; verify no spaces around semicolons per context instruction.

### `sources/desktop/plasma-workspace/po/hsb/plasma_runner_shell.po`
- **Purpose:** `hsb` localization for shell-command KRunner runner.
- **Important symbols/config:** “Run in Terminal Window”, runner description, and execution action `Run %1`.
- **Dependencies:** `shellrunner.cpp`, shell syntax matching in KRunner.
- **Integration role:** Presents command execution matches and terminal-run option in launcher.
- **Risks:** Fuzzy status on terminal label plus untranslated description can leave mixed-language UX.
- **Study notes:** Ensure translated wording distinguishes “find command” vs “execute command” clearly.

### `sources/desktop/plasma-workspace/po/hsb/plasma_runner_webshortcuts.po`
- **Purpose:** `hsb` localization for web shortcuts runner (including DuckDuckGo bang syntax and private/incognito variants).
- **Important symbols/config:** Template string `Search %1 for %2`; explanatory/help strings for web query handling.
- **Dependencies:** `webshortcutrunner.cpp`, web shortcut providers, browser private/incognito action paths.
- **Integration role:** Localizes search-action labels and runner description for web queries from KRunner.
- **Risks:** Several descriptive strings untranslated; private/incognito wording may diverge if not consistently translated across browser contexts.
- **Study notes:** Keep `%1/%2` semantics stable (engine vs query) and align privacy-window terminology with existing Plasma/browser translations.

### `sources/desktop/plasma-workspace/po/hsb/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large `hsb` catalog for image wallpaper plugin, slideshow UI, CLI tool (`plasma-apply-wallpaperimage`), and file manager wallpaper action plugin.
- **Important symbols/config:** Many UI controls (positioning, dynamic variants, slideshow order/timing, folder management), CLI diagnostics/errors, menu actions (“Set as Wallpaper” Desktop/Lockscreen/Both), `Plural-Forms` with hour/minute/second counts.
- **Dependencies:** QML (`imagepackage/...`, `slideshowpackage/...`), C++ backend (`plugin/imagebackend.cpp`), CLI utility, file item action plugin, DBus/config file access.
- **Integration role:** End-to-end wallpaper UX localization across settings UI, command-line operations, and context-menu integration.
- **Risks:** Very high untranslated volume; translator metadata placeholders (“Your names/emails”) still present; operational error strings untranslated hurt troubleshooting; plural time labels empty.
- **Study notes:** Prioritize actionable/error/CLI strings first, then slideshow/time/plural strings, then secondary UI labels; validate fill-mode and filename-error messages remain precise.

### `sources/desktop/plasma-workspace/po/hsb/soliduiserver.po`
- **Purpose:** `hsb` localization for Solid UI server prompt related to device access authentication.
- **Important symbols/config:** Password prompt string with `%1` device placeholder.
- **Dependencies:** `soliduiserver.cpp`, Solid device handling and auth prompt flow.
- **Integration role:** Localizes security-sensitive prompt shown when accessing protected devices.
- **Risks:** Active string is translated, but catalog appears old; outdated metadata may indicate limited maintenance coverage.
- **Study notes:** Keep this prompt concise and unambiguous; verify `%1` insertion renders safely for arbitrary device names.

