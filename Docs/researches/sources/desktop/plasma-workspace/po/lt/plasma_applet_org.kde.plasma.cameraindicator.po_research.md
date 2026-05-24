# Research: sources/desktop/plasma-workspace/po/lt/plasma_applet_org.kde.plasma.cameraindicator.po

Source group: `group-012891-b0eb05a9bcd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/lt/kfontinst.po`
- **Purpose:** Lithuanian localization for KDE Font Installer stack (`apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/*`, `viewpart/*`), covering install/print/view/manage fonts, groups, duplicates, backend errors, Unicode previews.
- **Important symbols/config:** Strong use of `%1/%2` placeholders, plural blocks (`msgid_plural` with 4 Lithuanian forms), many `kde-format` and `kde-kuit`/HTML fragments (`<p>`, `<i>`, `<b>`, `<qt>`), and lexical constants from `KfiConstants`.
- **Dependencies:** KDE i18n pipeline (Gettext `.po` + KI18n), font backend/daemon messages, FontConfig-related UI, KCM + KIO integration.
- **Integration role:** User-facing text layer for font management workflows in Plasma System Settings and helper apps.
- **Risks:** Very large surface area increases placeholder/tag mismatch risk; mixed old/new wording in obsolete entries; translator metadata includes placeholder email (`<>`), but runtime risk is mainly msgfmt-format validity.
- **Study notes:** Prioritize checks on pluralized confirmations and backend error strings, because those impact destructive actions and failure diagnosis.

## `sources/desktop/plasma-workspace/po/lt/kio_applications.po`
- **Purpose:** Lithuanian strings for KIO `applications:/` protocol.
- **Important symbols/config:** Minimal set (`Applications`, `Programs`, unknown folder error); standard plural rule header.
- **Dependencies:** `kio_applications.cpp` KIO worker text output.
- **Integration role:** Labels/errors shown when browsing app entries via KIO-aware file managers/components.
- **Risks:** Low complexity; main risk is stale terminology due to old PO revision date vs newer POT.
- **Study notes:** Validate whether dual “Applications/Programs” msgids still map to distinct UI contexts.

## `sources/desktop/plasma-workspace/po/lt/kio_desktop.po`
- **Purpose:** Localization for KIO desktop folder provider.
- **Important symbols/config:** Single visible label (`Desktop Folder`).
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Name shown for desktop virtual/location entry.
- **Risks:** Very low; mostly freshness/consistency with other “Desktop” translations.
- **Study notes:** Cross-check consistency with broader Plasma “Desktop” terminology.

## `sources/desktop/plasma-workspace/po/lt/klipper.po`
- **Purpose:** Full Lithuanian UI text for Klipper (clipboard manager): settings, action matching, command execution rules, history UI, QML pages, and `klipper.kcfg` options.
- **Important symbols/config:** Heavy `%1` placeholders, `kde-kuit` rich text (`<interface>`, `<shortcut>`, `<resource>`, `<placeholder>`), pluralization, action labels for menu/shortcuts, and config entry descriptions.
- **Dependencies:** Klipper C++ + QML frontend + KConfig (`.kcfg`) schema.
- **Integration role:** Primary user text for clipboard behavior, automation, and safety prompts in Plasma.
- **Risks:** High for tag/placeholder correctness; security/usability-sensitive wording around command execution and regex matching; many obsolete strings can mask translation drift.
- **Study notes:** Audit command-template explanations (`%s`, `%0..%9`) and destructive prompts (`clear history`, delete action/command) for exact clarity.

## `sources/desktop/plasma-workspace/po/lt/krdb.po`
- **Purpose:** Localization for `krdb` generated header comments in resource/config output.
- **Important symbols/config:** Small active content; unusual header issue where `Plural-Forms` appears duplicated/malformed in metadata.
- **Dependencies:** `krdb.cpp` output generation path.
- **Integration role:** Affects comment text written into generated config snippets.
- **Risks:** Metadata anomaly could trigger tooling warnings; active runtime UI impact is low.
- **Study notes:** Run `msgfmt --check` on this file specifically to confirm header parsing tolerance.

## `sources/desktop/plasma-workspace/po/lt/krunner.po`
- **Purpose:** Lithuanian translation for KRunner CLI flags, plugin listing output, and QML shell UI labels.
- **Important symbols/config:** Command-line option descriptions (`-c` semantics), placeholder `%1` in scoped search text, and plugin list header context.
- **Dependencies:** `main.cpp`, `view.cpp`, and `qml/RunCommand.qml`.
- **Integration role:** Controls both terminal-facing help text and interactive runner UI wording.
- **Risks:** CLI-help mistranslation can mislead automation/scripts; stale translator placeholders (`<>`) are cosmetic.
- **Study notes:** Verify technical wording for `--clipboard query`, background mode, and plugin filtering remains precise.

## `sources/desktop/plasma-workspace/po/lt/ksmserver.po`
- **Purpose:** Session manager (login/logout/shutdown/session restore) localization.
- **Important symbols/config:** Startup failure diagnostics, session-state notifications, resource-exhaustion warnings with executable lists, and lock-screen mode option texts.
- **Dependencies:** `logout.cpp`, `main.cpp`, `server.cpp`; KDE session management and XSMP concepts.
- **Integration role:** Critical system-session messaging during startup/shutdown and recovery.
- **Risks:** High user-impact if diagnostic phrasing is unclear; `%1`/multiline formatting must remain intact for actionable error output.
- **Study notes:** Review severe-path messages (session restoration exhaustion, install failure) for operator clarity.

## `sources/desktop/plasma-workspace/po/lt/libkicker.po`
- **Purpose:** Localization for launcher/menu models (`libkicker`): app actions, favorites, recent usage, system actions.
- **Important symbols/config:** Action labels (pin/hide/edit/uninstall), category names, “forget” actions, and system power/session verbs.
- **Dependencies:** `actionlist.cpp`, model classes (`appsmodel`, `recentusagemodel`, `rootmodel`, `systementry`).
- **Integration role:** Core text layer for Plasma launchers (Kickoff/Kicker-style menus).
- **Risks:** Terminology consistency across “Recent/Often Used/Favorites” and destructive “Forget All” actions; context-sensitive same-string translations may diverge.
- **Study notes:** Compare with shell/applet strings to keep power/session naming uniform.

## `sources/desktop/plasma-workspace/po/lt/libkmpris.po`
- **Purpose:** Lithuanian strings for global media control shortcuts (MPRIS service).
- **Important symbols/config:** Shortcut titles for play/pause/seek/volume and category name.
- **Dependencies:** `kded/mprisservice.cpp`, global shortcut framework.
- **Integration role:** User-visible names in shortcuts settings and media control notifications/UI.
- **Risks:** Low complexity; slight risk of awkward phrasing for seek directions/durations.
- **Study notes:** Ensure consistency with other media-control modules in Plasma.

## `sources/desktop/plasma-workspace/po/lt/libkworkspace.po`
- **Purpose:** Localization for display/session descriptors (TTY/X login states).
- **Important symbols/config:** Context-sensitive session formatting (`%1: %2`, `%1 (%2)`), remote host labels.
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** Used in user/session selection and display-manager-related status text.
- **Risks:** Placeholder order is essential; incorrect ordering would confuse session attribution.
- **Study notes:** Validate all `%1/%2` compositions under Lithuanian grammar expectations.

## `sources/desktop/plasma-workspace/po/lt/libnotificationmanager.po`
- **Purpose:** Notification manager/job progress localization (copying counts, unread summaries, DND recap, app crash notice).
- **Important symbols/config:** Dense plural patterns with multiple grammatical cases; job progress templates with `%1/%2/%3`; notification action button text.
- **Dependencies:** `abstractnotificationsmodel`, `job_p`, `jobsmodel`, `notifications.cpp`.
- **Integration role:** System-wide notifications and file-job status narration.
- **Risks:** High plural/case complexity; incorrect declension can reduce clarity in progress lines.
- **Study notes:** Test all plural branches for file/item combinations and “of n” constructions.

## `sources/desktop/plasma-workspace/po/lt/oom_notifier.po`
- **Purpose:** Strings for OOM-killer notifier module.
- **Important symbols/config:** Distinguishes app vs background service termination, includes `<command>%1</command>` and restart action.
- **Dependencies:** `module.cpp`, kernel OOM event reporting pipeline.
- **Integration role:** User-facing recovery guidance after memory-pressure kills.
- **Risks:** Message severity/wording accuracy matters for incident response; tag integrity required.
- **Study notes:** Check consistency with broader Plasma memory-pressure UX and action availability.

## `sources/desktop/plasma-workspace/po/lt/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Activity Bar applet localization.
- **Important symbols/config:** Switch activity action (`%1`), activity manager/configure menu entries.
- **Dependencies:** `qml/main.qml` for activity applet.
- **Integration role:** Widget-level actions for Plasma Activities workflow.
- **Risks:** Low; mostly consistency with System Settings “Activities” wording.
- **Study notes:** Confirm accelerator usage (`&`) remains unique in menu context.

## `sources/desktop/plasma-workspace/po/lt/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Analog clock applet localization (appearance and tooltip).
- **Important symbols/config:** Config toggles for seconds hand/time zone, tooltip `%1/%2` current time/date.
- **Dependencies:** QML config + main UI.
- **Integration role:** Small widget settings and hover text.
- **Risks:** Low; placeholder order correctness in tooltip is main concern.
- **Study notes:** Keep terminology aligned with digital clock applet where overlapping concepts exist.

## `sources/desktop/plasma-workspace/po/lt/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Global application menu applet localization.
- **Important symbols/config:** Search field labels, appearance options (single button/full menu/multi-screen), usage tip.
- **Dependencies:** `appmenumodel.cpp`, QML config/delegate.
- **Integration role:** Controls panel appmenu text and configuration UI.
- **Risks:** Medium for UI clarity due to behavior toggles; ellipsis and search-label consistency.
- **Study notes:** Compare with launcher/search components to standardize “Search…” language.

## `sources/desktop/plasma-workspace/po/lt/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Calendar applet localization (legacy compact calendar config).
- **Important symbols/config:** Week-number options and compact icon display mode labels.
- **Dependencies:** `qml/config*.qml`.
- **Integration role:** Settings text for calendar widget behavior.
- **Risks:** PO revision is old relative to POT; potential stale/missing terminology.
- **Study notes:** Verify if newer calendar feature strings moved elsewhere (likely digital clock/calendar integration).

## `sources/desktop/plasma-workspace/po/lt/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Camera usage indicator applet localization.
- **Important symbols/config:** Camera state labels (`Active/Idle/Error/...`), plural tooltip for active camera count.
- **Dependencies:** QML (`FullRepresentation.qml`, `main.qml`).
- **Integration role:** Privacy/status indicator for camera activity.
- **Risks:** Status wording must be short/clear; plural camera count correctness is important.
- **Study notes:** Check consistency with microphone/privacy indicator terms if present in adjacent modules.

## `sources/desktop/plasma-workspace/po/lt/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Clipboard applet shell strings (history, empty state, settings entry).
- **Important symbols/config:** Minimal active strings; many older entries obsolete.
- **Dependencies:** QML main applet, integrates with Klipper backend.
- **Integration role:** Lightweight front-end labels for clipboard plasmoid.
- **Risks:** Duplicate concepts across this file and `klipper.po` can drift.
- **Study notes:** Ensure “Clear History” and empty-state wording exactly match Klipper UX expectations.

## `sources/desktop/plasma-workspace/po/lt/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Device notifier applet localization for mount/eject/repair actions and device-state/error messaging.
- **Important symbols/config:** Action verbs, privilege errors, busy-device diagnostics (including app list), short status labels (`Checking…`, `Accessing…`), and section filters.
- **Dependencies:** C++ action/message classes + QML views; udisks/storage backends implied.
- **Integration role:** Primary removable-device UX text in Plasma panel/popup.
- **Risks:** High user-impact around safe removal and authorization errors; pluralized app-list messages and technical-state wording must stay accurate.
- **Study notes:** Validate terminology distinction between mount/unmount vs “access/remove” user-friendly phrasing.

## `sources/desktop/plasma-workspace/po/lt/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Comprehensive digital clock/calendar applet localization: display settings, time zones, calendar/event UI, tooltip, clipboard export formats.
- **Important symbols/config:** Rich option matrix (time/date format, 12/24h, timezone display modes), many `%1/%2` and pluralized offset strings, external doc link, and context-heavy labels.
- **Dependencies:** Multiple QML config views + C++ plugin helpers (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- **Integration role:** Core panel clock UX and calendar popup text.
- **Risks:** Very high complexity; translation drift across many configuration permutations; placeholder math/time-offset correctness is critical.
- **Study notes:** Regression-test timezone switching, offset phrasing, and missing-timezone warning flow.

## `sources/desktop/plasma-workspace/po/lt/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Icon widget/applet localization for file-backed icon widgets and related actions.
- **Important symbols/config:** Error strings for folder/file copy failures, properties/open-containing-folder actions.
- **Dependencies:** `iconapplet.cpp`, QML main.
- **Integration role:** User feedback for icon plasmoid creation and file interactions.
- **Risks:** `%1/%2` path placeholders must remain exact for diagnostics.
- **Study notes:** Verify filesystem error phrasing consistency with other Plasma file-operation messages.

