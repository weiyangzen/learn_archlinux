# Research: sources/desktop/plasma-workspace/po/km/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012880-bc78b5cb856b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/km/kfontinst.po`
- **Purpose:** Khmer localization for KDE font-management stack (installer, printer, viewer, KCM, KIO font backend, Unicode preview tooling).
- **Important symbols/config:** Personal vs system install paths, enable/disable/move/delete flows, duplicate scan UI, print sizes, Unicode block/script names, error mapping (`backend died`, permission/auth failures), plural form `nplurals=1`.
- **Dependencies/integration role:** Binds UI strings across `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/FcEngine.cpp`, `viewpart/*`; this file is the user-facing layer for many font operations.
- **Risks/study notes:** Very old `PO-Revision-Date` (2012) vs new POT (2026) and many `fuzzy` entries/untranslated strings imply mixed-language UI and potentially outdated wording for newer APIs (`windowHandle`, ellipsis style, newer actions).

## `sources/desktop/plasma-workspace/po/km/kio_applications.po`
- **Purpose:** Khmer strings for KIO “applications:/” virtual location.
- **Important symbols/config:** Labels “Applications/Programs” and unknown folder error.
- **Dependencies/integration role:** Used by `kio_applications.cpp` for folder naming and error handling.
- **Risks/study notes:** Minimal file, old translation timestamp; low coverage but low surface area.

## `sources/desktop/plasma-workspace/po/km/klipper.po`
- **Purpose:** Khmer localization for Klipper clipboard manager (classic UI + QML popup + action engine).
- **Important symbols/config:** Clipboard/selection sync semantics, history retention, action popup behavior, regex-based actions/commands, command output handling, DND-like controls, global actions.
- **Dependencies/integration role:** Spans `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.kcfg`, and `declarative/qml/*`; directly affects settings comprehension and runtime clipboard UX.
- **Risks/study notes:** Many untranslated/fuzzy modern strings (QR, starred items, new tooltips); mismatch between old Khmer wording and newer behavioral granularity may cause user confusion.

## `sources/desktop/plasma-workspace/po/km/krdb.po`
- **Purpose:** Khmer localization for KRDB-generated GTK/appearance export comment header.
- **Important symbols/config:** Template comment about Plasma-created config.
- **Dependencies/integration role:** Used in `krdb.cpp` when writing generated config text.
- **Risks/study notes:** Tiny file; currently mostly untranslated new form, but impact is mostly informational comments.

## `sources/desktop/plasma-workspace/po/km/ksmserver.po`
- **Purpose:** Khmer strings for Plasma session manager startup, logout, restore, and resource-exhaustion warnings.
- **Important symbols/config:** Access checks, startup failure diagnostics, XSMP description, lock mode options, notifications about session resource exhaustion.
- **Dependencies/integration role:** Used by `main.cpp`, `logout.cpp`, `server.cpp` in session lifecycle and error paths.
- **Risks/study notes:** Critical-path UX strings include untranslated entries; user may miss important startup/session failure diagnostics.

## `sources/desktop/plasma-workspace/po/km/libkworkspace.po`
- **Purpose:** Khmer localization for display/session listing labels.
- **Important symbols/config:** Session labeling contexts (`TTY login`, `X login on host`, `Unused`, `%1 (%2)`).
- **Dependencies/integration role:** Tied to `kdisplaymanager.cpp` session/user display formatting.
- **Risks/study notes:** Context-sensitive strings are short but ambiguity-sensitive; partial fuzzy updates could degrade session-switching clarity.

## `sources/desktop/plasma-workspace/po/km/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Khmer strings for Analog Clock applet config and tooltip.
- **Important symbols/config:** “Show seconds hand”, “Show time zone”, appearance/general page labels, current time/date tooltip.
- **Dependencies/integration role:** Used in `qml/config*.qml` and `qml/main.qml`.
- **Risks/study notes:** Some core options remain fuzzy/untranslated, causing mixed-language configuration UI.

## `sources/desktop/plasma-workspace/po/km/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Khmer localization for device notifier applet actions/status/errors.
- **Important symbols/config:** Mount/open/eject/remove/repair actions, filesystem check/repair states, busy-device and authorization messages, removable/non-removable/all device filters.
- **Dependencies/integration role:** Crosses C++ action/message logic and QML device list presentations.
- **Risks/study notes:** Many new safety/error strings untranslated; this is high-impact because incorrect comprehension can risk unsafe device removal behavior.

## `sources/desktop/plasma-workspace/po/km/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Khmer strings for lock/logout applet actions.
- **Important symbols/config:** Lock, switch user, shut down, restart, log out, sleep/hibernate, tooltip for logout screen.
- **Dependencies/integration role:** `data.js`, `ConfigGeneral.qml`, `config.qml`.
- **Risks/study notes:** Core power/session actions partly untranslated; significant usability risk in critical actions menu.

## `sources/desktop/plasma-workspace/po/km/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Khmer localization for notifications/jobs applet (history, controls, DND, job progress UI).
- **Important symbols/config:** Reply field, copy/select actions, timing labels (“Just now”, remaining time), job details/progress units, DND duration presets, clear history, global shortcuts.
- **Dependencies/integration role:** Extensive QML component coverage plus helper C++ (`filemenu.cpp`, `fileinfo.cpp`, `globalshortcuts.cpp`).
- **Risks/study notes:** Large volume of untranslated modern UI; mixed language likely in central system surface.

## `sources/desktop/plasma-workspace/po/km/plasma_containmentactions_contextmenu.po`
- **Purpose:** Khmer strings for desktop context-menu containment action plugin.
- **Important symbols/config:** KRunner, terminal, lock screen, logout screen, display configuration, plugin configurator tokens.
- **Dependencies/integration role:** `menu.cpp` context actions inserted into containment menu.
- **Risks/study notes:** Small but frequently used; partial translation may reduce discoverability of core shell actions.

## `sources/desktop/plasma-workspace/po/km/plasma_containmentactions_switchwindow.po`
- **Purpose:** Khmer localization for “switch window” containment action plugin.
- **Important symbols/config:** Display mode options (all windows, submenu by desktop, current desktop only), “All Desktops”.
- **Dependencies/integration role:** `config.ui` and `switch.cpp`.
- **Risks/study notes:** Mostly stable terminology; fuzzy markers suggest minor staleness only.

## `sources/desktop/plasma-workspace/po/km/plasma_runner_bookmarksrunner.po`
- **Purpose:** Khmer strings for KRunner bookmarks search plugin.
- **Important symbols/config:** Keyword “bookmarks”, list-all behavior, match query `:q:`.
- **Dependencies/integration role:** `bookmarksrunner.cpp`.
- **Risks/study notes:** Very small; likely low maintenance burden.

## `sources/desktop/plasma-workspace/po/km/plasma_runner_calculatorrunner.po`
- **Purpose:** Khmer strings for calculator KRunner plugin.
- **Important symbols/config:** Calculation grammar hints (`+, -, /, *, !, ^`), “Copy to Clipboard”, approximation label.
- **Dependencies/integration role:** `calculatorrunner.cpp`.
- **Risks/study notes:** Newer terms partly untranslated; math feature discoverability may be reduced.

## `sources/desktop/plasma-workspace/po/km/plasma_runner_kill.po`
- **Purpose:** Khmer localization for process-termination KRunner plugin and config UI.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger word (`kill`), sorting options (CPU usage), process label with PID.
- **Dependencies/integration role:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Risks/study notes:** Security/safety-adjacent action; terminology should be precise to avoid unintended process kills.

## `sources/desktop/plasma-workspace/po/km/plasma_runner_locations.po`
- **Purpose:** Khmer strings for KRunner path/URL/location matching.
- **Important symbols/config:** Open/launch/go-to/send-email actions for matched locations.
- **Dependencies/integration role:** `locationrunner.cpp`.
- **Risks/study notes:** Compact and mostly straightforward; action wording consistency with file manager/browser matters.

## `sources/desktop/plasma-workspace/po/km/plasma_runner_placesrunner.po`
- **Purpose:** Khmer localization for KRunner “places” integration.
- **Important symbols/config:** Keyword `places`, list and match behavior.
- **Dependencies/integration role:** `placesrunner.cpp`.
- **Risks/study notes:** Low complexity, but translation of keyword impacts discoverability.

## `sources/desktop/plasma-workspace/po/km/plasma_runner_recentdocuments.po`
- **Purpose:** Khmer strings for recent-documents runner.
- **Important symbols/config:** Match behavior for recently used documents, “Open Containing Folder”.
- **Dependencies/integration role:** `recentdocuments.cpp`.
- **Risks/study notes:** Minimal file; mostly search-action clarity concern.

## `sources/desktop/plasma-workspace/po/km/plasma_runner_services.po`
- **Purpose:** Khmer localization for app/service runner matches.
- **Important symbols/config:** Result format `%1 - %2` for jump-list/action context, app name/description matching.
- **Dependencies/integration role:** `servicerunner.cpp`.
- **Risks/study notes:** String composition context-sensitive; incorrect punctuation/order can hurt readability.

## `sources/desktop/plasma-workspace/po/km/plasma_runner_sessions.po`
- **Purpose:** Khmer strings for KRunner session/power commands.
- **Important symbols/config:** Semicolon-separated keyword triggers (`logout`, `shutdown`, `restart`, `lock`, `save session`, `switch user`), command labels.
- **Dependencies/integration role:** `sessionrunner.cpp`.
- **Risks/study notes:** Command-trigger translation is high-impact; fuzzy/older terms could break user expectation for typed commands.

## `sources/desktop/plasma-workspace/po/km/plasma_runner_shell.po`
- **Purpose:** Khmer localization for shell-command runner.
- **Important symbols/config:** “Run in Terminal Window”, command-match behavior, “Run %1”.
- **Dependencies/integration role:** `shellrunner.cpp`.
- **Risks/study notes:** Small surface; mostly action-label consistency.

## `sources/desktop/plasma-workspace/po/km/plasma_runner_webshortcuts.po`
- **Purpose:** Khmer strings for web shortcuts/bang search runner.
- **Important symbols/config:** “Search %1 for %2”, DuckDuckGo bang syntax, private/incognito search actions.
- **Dependencies/integration role:** `webshortcutrunner.cpp`.
- **Risks/study notes:** New privacy-mode strings untranslated; user may miss important variant actions.

## `sources/desktop/plasma-workspace/po/km/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Khmer localization for image wallpaper plugin, slideshow config, and CLI wallpaper apply tool.
- **Important symbols/config:** Fill/position modes, dynamic wallpaper switching policy (light/dark vs day-night), slideshow order/interval/grouping, folder/image management actions, error/success paths in `plasma-apply-wallpaperimage`.
- **Dependencies/integration role:** QML config/UI + C++ backend/tooling (`imagebackend.cpp`, `plasma-apply-wallpaperimage.cpp`, file item action plugin).
- **Risks/study notes:** Large mixed old/new vocabulary; untranslated operational errors and CLI feedback reduce diagnosability and admin scripting usability.

## `sources/desktop/plasma-workspace/po/km/soliduiserver.po`
- **Purpose:** Khmer localization for Solid UI server device-access password prompt.
- **Important symbols/config:** Password-required message template for `%1`.
- **Dependencies/integration role:** `soliduiserver.cpp` auth/access prompt path.
- **Risks/study notes:** Small but security-critical prompt; accuracy and trust wording matter.

