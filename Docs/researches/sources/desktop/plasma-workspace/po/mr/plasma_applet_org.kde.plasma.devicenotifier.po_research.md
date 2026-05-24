# Research: sources/desktop/plasma-workspace/po/mr/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012904-cec132323b80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/mr/kfontinst.po`
- **Purpose:** Marathi localization for KDE Font Installer stack (`apps/*`, `kcmfontinst/*`, `kio/*`, `viewpart/*`, `lib/*`).
- **Important symbols/config:** Includes pluralized entries, many UI actions (`Install…`, `Find Duplicates…`, `Enable/Disable`, `Move`, `Delete`), and technical font metadata labels (weight/width/slant, Unicode blocks/scripts).
- **Dependencies:** Tied to string extraction from C++/QML in font management modules; uses gettext PO conventions (`msgid`, `msgstr`, `msgctxt`, plural forms).
- **Integration role:** Supplies end-user text for font install/scan/print/view workflows and error reporting from backend/KIO/daemon layers.
- **Risks:** Very old `PO-Revision-Date` (2013) vs POT 2026; numerous `#, fuzzy` and empty translations suggest drift, inconsistent terminology, and mixed ellipsis/punctuation modernization.
- **Study notes:** Prioritize fuzzy/untranslated operational strings (errors, destructive actions, auth) and consistency for “personal/system” scope labels.

## FILE: `sources/desktop/plasma-workspace/po/mr/kio_applications.po`
- **Purpose:** Marathi strings for `kio_applications` virtual folder provider.
- **Important symbols/config:** Small surface: “Applications”, “Programs”, “Unknown application folder”.
- **Dependencies:** Bound to `kio_applications.cpp` message keys.
- **Integration role:** Labels and fallback error text in applications:// browsing.
- **Risks:** Tiny file but stale (2012 revision vs 2025 POT); one mistranslation risk (“unknown application folder” appears translated as config folder concept).
- **Study notes:** Quick manual review is low-cost/high-confidence.

## FILE: `sources/desktop/plasma-workspace/po/mr/klipper.po`
- **Purpose:** Marathi localization for Klipper clipboard manager UI/config/QML.
- **Important symbols/config:** Covers config pages (`General`, `Action Menu`, `Actions`, `Shortcuts`), history behaviors, regex/action-command editing, QR code features, and kcfg option descriptions.
- **Dependencies:** Strings originate from C++, QML, and `klipper.kcfg`; tied to clipboard, action popup, and history model behavior.
- **Integration role:** User-facing policy text for clipboard/selection semantics and automation actions.
- **Risks:** Many new strings untranslated/fuzzy; tooltip-heavy explanatory text missing can degrade usability and misconfigure privacy/clipboard behavior.
- **Study notes:** Validate advanced option wording (`selection` vs `clipboard`, “always save in history”) and action-command placeholders (`%s`, `%0..%9`).

## FILE: `sources/desktop/plasma-workspace/po/mr/krdb.po`
- **Purpose:** Marathi localization for KRDB-generated config header text.
- **Important symbols/config:** Template comment block beginning `# created by KDE Plasma, %1`.
- **Dependencies:** Generated from `krdb.cpp`.
- **Integration role:** User-visible comments in generated config files (GTK/theme override notes).
- **Risks:** Minimal coverage; outdated prior commented text references older KDE wording.
- **Study notes:** Ensure comments remain policy-accurate (`Plasma`, `non-Qt applications` phrasing).

## FILE: `sources/desktop/plasma-workspace/po/mr/ksmserver.po`
- **Purpose:** Marathi strings for Plasma session manager (startup/shutdown/logout/session restore).
- **Important symbols/config:** Startup diagnostics (“No write/read access”), session exit status, XSMP description, resource exhaustion notifications.
- **Dependencies:** `main.cpp`, `logout.cpp`, `server.cpp`.
- **Integration role:** Critical UX for session lifecycle and failure reporting.
- **Risks:** New operational error strings mostly untranslated; impacts incident triage for startup/session restore failures.
- **Study notes:** Prioritize accurate translation of fatal startup and resource exhaustion notices.

## FILE: `sources/desktop/plasma-workspace/po/mr/libkicker.po`
- **Purpose:** Marathi localization for launcher/menu backend (favorites, recent usage, system actions).
- **Important symbols/config:** Actions like `Pin to Task Manager`, `Forget All`, `Power / Session`, and context operations (`Open Containing Folder`, `Uninstall…`).
- **Dependencies:** Multiple models (`rootmodel`, `recentusagemodel`, `systementry`, etc.).
- **Integration role:** Core text for application launcher and usage surfaces.
- **Risks:** Many modern strings empty/fuzzy; could break clarity in favorites/recent/system command actions.
- **Study notes:** Ensure action verbs are distinct (hide/forget/remove/unpin) and system power labels match current Plasma conventions.

## FILE: `sources/desktop/plasma-workspace/po/mr/libkworkspace.po`
- **Purpose:** Marathi strings for display manager session listing descriptions.
- **Important symbols/config:** Context-sensitive formats for TTY/X login labels and session location strings.
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** Used where session/user endpoints are listed (switch user/session tools).
- **Risks:** Context markers changed (“…” contexts), potential ambiguity if older translations not aligned.
- **Study notes:** Verify semantic precision for remote host vs local TTY states.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Marathi localization for analog clock applet configuration and tooltip.
- **Important symbols/config:** `Show seconds hand`, `Show time zone`, tooltip with current time/date.
- **Dependencies:** QML config/main files.
- **Integration role:** Clock applet settings and hover information.
- **Risks:** Few new strings untranslated; low scope but visible in panel UX.
- **Study notes:** Keep concise, natural UI wording for toggle labels.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Marathi localization for removable device notifier applet and device actions.
- **Important symbols/config:** Actions (`Mount`, `Eject`, `Safely remove`, `Try to Fix`, error-check/repair states), authorization and busy-device diagnostics.
- **Dependencies:** C++ action/message layers + QML presentation.
- **Integration role:** Frontline storage-device workflow, safety messaging, and remediation.
- **Risks:** Many crucial safety/error strings untranslated/fuzzy; high user-impact for data-loss avoidance.
- **Study notes:** Prioritize busy/unmount warnings, authorization failures, and “do not unplug yet” phrasing.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Marathi localization for digital clock applet, calendar popup, timezone management.
- **Important symbols/config:** Rich config surface: date/time formats, timezone display/switching, DND-like warnings for unset timezone, clipboard time conversions.
- **Dependencies:** QML UI + plugin C++ (`clipboardmenu`, `timezonemodel`).
- **Integration role:** Core panel clock/calendar behavior and multi-time-zone UX.
- **Risks:** Large set of untranslated strings; locale team mismatch metadata (“Language-Team: American English”) indicates maintenance hygiene issues.
- **Study notes:** Validate date/time format terminology, timezone switching hints, and plural hour/minute offset messages.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Marathi strings for lock/logout quick-action applet.
- **Important symbols/config:** Action inventory from `data.js` (`Lock`, `Switch user…`, `Shut down`, `Restart`, `Log out`, `Sleep`, `Hibernate`).
- **Dependencies:** QML config + JS action definitions.
- **Integration role:** Session/power command launcher text.
- **Risks:** Several modern strings missing; action clarity is critical to avoid wrong destructive action.
- **Study notes:** Keep imperative labels and descriptive subtitles semantically aligned.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Marathi localization for notifications/jobs plasmoid.
- **Important symbols/config:** Notification actions (`Reply`, `Configure`, `Close`), job progress metrics, DND schedules, history clearing, global shortcut OSD text.
- **Dependencies:** Extensive QML components + C++ helpers (`filemenu.cpp`, `globalshortcuts.cpp`).
- **Integration role:** Main notification center and transfer/job UI strings.
- **Risks:** Many untranslated runtime strings and plural forms for progress/time; could make status unreadable.
- **Study notes:** Prioritize progress phrasing (`%n remaining`, `% of items`), DND expiry text, and file context menu commands.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_containmentactions_contextmenu.po`
- **Purpose:** Marathi localization for desktop context-menu containment action plugin.
- **Important symbols/config:** Entries like `Show KRunner`, `Open Terminal`, `Lock Screen`, `Show Logout Screen`, `Display Configuration`.
- **Dependencies:** `menu.cpp`.
- **Integration role:** Right-click desktop menu command labeling.
- **Risks:** Some key actions untranslated/fuzzy; inconsistent naming across lock/logout surfaces.
- **Study notes:** Align wording with other power/session modules.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_containmentactions_switchwindow.po`
- **Purpose:** Marathi strings for “switch window” containment action and config UI.
- **Important symbols/config:** Window listing modes: all windows, submenu per desktop, current desktop only.
- **Dependencies:** `config.ui`, `switch.cpp`.
- **Integration role:** Desktop action menu for window switching.
- **Risks:** Low; mostly complete, but context-tagged entries should match plugin naming.
- **Study notes:** Preserve concise desktop/window terminology.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_runner_bookmarksrunner.po`
- **Purpose:** Marathi localization for KRunner bookmarks plugin.
- **Important symbols/config:** Trigger keyword `bookmarks`; description for matching query `:q:`.
- **Dependencies:** `bookmarksrunner.cpp`.
- **Integration role:** Search provider hints and list command labels in KRunner.
- **Risks:** Small scope; mostly stable.
- **Study notes:** Ensure `:q:` placeholder semantics stay clear.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_runner_calculatorrunner.po`
- **Purpose:** Marathi strings for calculator KRunner plugin.
- **Important symbols/config:** `Copy to Clipboard`, math syntax help including `!` and `^`, approximation marker.
- **Dependencies:** `calculatorrunner.cpp`.
- **Integration role:** Query help and result action labeling.
- **Risks:** Help text updated in source; old translation may miss factorial support mention.
- **Study notes:** Verify operator list accuracy and user-facing math terminology.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_runner_kill.po`
- **Purpose:** Marathi localization for process-kill KRunner plugin + config.
- **Important symbols/config:** Actions `Send SIGTERM`, `Send SIGKILL`, trigger word `kill`, sorting options (`CPU usage`, inverted).
- **Dependencies:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Integration role:** Process termination command UX in KRunner.
- **Risks:** High-sensitivity action; translation must clearly distinguish soft vs force kill.
- **Study notes:** Confirm PID text and trigger behavior wording.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_runner_locations.po`
- **Purpose:** Marathi strings for generic location/file/network/site runner.
- **Important symbols/config:** Actions `Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`.
- **Dependencies:** `locationrunner.cpp`.
- **Integration role:** Command/result labels for path and URL matching.
- **Risks:** Moderate ambiguity between launch/open/go actions if translated too similarly.
- **Study notes:** Preserve verb distinctions and `%1` placeholders.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_runner_placesrunner.po`
- **Purpose:** Marathi localization for places runner.
- **Important symbols/config:** Keyword `places`, listing and query-matching descriptions.
- **Dependencies:** `placesrunner.cpp`.
- **Integration role:** KRunner hint text for file-manager locations.
- **Risks:** Very small; low.
- **Study notes:** Keep consistent with Dolphin/Places terminology.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_runner_recentdocuments.po`
- **Purpose:** Marathi strings for recent documents runner.
- **Important symbols/config:** `Open Containing Folder`, query description for recent docs.
- **Dependencies:** `recentdocuments.cpp`.
- **Integration role:** KRunner recent file discovery UX.
- **Risks:** Minor typo risk in existing translation (“बधतो” likely typo for “शोधतो”).
- **Study notes:** Quick proofreading pass recommended.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_runner_services.po`
- **Purpose:** Marathi localization for application/services runner.
- **Important symbols/config:** Jump-list result format `%1 - %2`; query description for app name/description matching.
- **Dependencies:** `servicerunner.cpp`.
- **Integration role:** Main app-launch search provider labels.
- **Risks:** New jump-list format untranslated; may show raw English in key launcher flow.
- **Study notes:** Ensure format string remains order-safe for Marathi grammar.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_runner_sessions.po`
- **Purpose:** Marathi localization for session/power KRunner commands.
- **Important symbols/config:** Semicolon-separated trigger keywords (`logout`, `shutdown`, `restart`, `lock`, `save session`, `switch user`) and command labels.
- **Dependencies:** `sessionrunner.cpp`.
- **Integration role:** Natural-language command routing for session control.
- **Risks:** Keyword translation/context handling is delicate; changing intended English trigger tokens could break discoverability.
- **Study notes:** Preserve command keywords as instructed by source comments; focus translation on descriptions/results.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_runner_shell.po`
- **Purpose:** Marathi strings for shell command runner.
- **Important symbols/config:** `Run in Terminal Window`, query syntax help, result action `Run %1`.
- **Dependencies:** `shellrunner.cpp`.
- **Integration role:** KRunner command execution UX.
- **Risks:** Old translation had accelerator markers; updated wording should stay action-clear.
- **Study notes:** Keep concise imperative phrasing and shell terminology.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_runner_webshortcuts.po`
- **Purpose:** Marathi localization for web shortcuts/bang search runner.
- **Important symbols/config:** `Search %1 for %2`, DuckDuckGo bang syntax support, private/incognito window actions.
- **Dependencies:** `webshortcutrunner.cpp`.
- **Integration role:** Quick web search dispatch from KRunner.
- **Risks:** New privacy-mode strings untranslated; browser-dependent “private/incognito” nuance.
- **Study notes:** Translate in a browser-agnostic but recognizable way.

## FILE: `sources/desktop/plasma-workspace/po/mr/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Marathi localization for image wallpaper plugin, slideshow UI, and CLI tool `plasma-apply-wallpaperimage`.
- **Important symbols/config:** Fill/position modes, dynamic wallpaper switching policies, background blur/color, slideshow ordering/timing/folders, “Set as Wallpaper” file action plugin.
- **Dependencies:** QML (`imagepackage`, `slideshowpackage`), C++ backend/tooling (`imagebackend.cpp`, `plasma-apply-wallpaperimage.cpp`, file item action plugin).
- **Integration role:** End-to-end wallpaper selection, automation, and system integration.
- **Risks:** Large set of new untranslated strings; important error messages (invalid fill mode, DBus/config failures) missing localization.
- **Study notes:** Prioritize operational errors and mode labels users frequently touch in settings.

## FILE: `sources/desktop/plasma-workspace/po/mr/soliduiserver.po`
- **Purpose:** Marathi localization for Solid UI server auth prompt.
- **Important symbols/config:** Password-required message for device/resource access (`'%1' needs a password…`).
- **Dependencies:** `soliduiserver.cpp`.
- **Integration role:** Authentication prompt text for hardware/storage access workflows.
- **Risks:** Small but security-critical phrasing; must be unambiguous.
- **Study notes:** Ensure polite but clear password prompt wording and placeholder accuracy.

