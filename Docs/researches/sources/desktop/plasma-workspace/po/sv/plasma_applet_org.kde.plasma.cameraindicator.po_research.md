# Research: sources/desktop/plasma-workspace/po/sv/plasma_applet_org.kde.plasma.cameraindicator.po

Source group: `group-013031-78af67401953`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/sv/kfontinst.po`
- **Purpose:** Swedish localization for KDE font management stack (`kfontinst`): installer, printer, viewer, KCM, KIO backend, font engine/viewpart.
- **Important symbols/config:** High coverage of operations (`Install`, `Move`, `Enable/Disable`, `Delete`, duplicate scan), rich error mapping from `JobRunner`/`KioFonts`, Unicode block/script labels, and plural handling (`nplurals=2`).
- **Dependencies:** Strings reference C++/QML units across `apps/*`, `kcmfontinst/*`, `kio/*`, `lib/*`, `viewpart/*`; uses KDE i18n contexts (`kde-format`, `msgctxt`).
- **Integration role:** User-facing text for almost every font workflow in Plasma, including privileged/system scope actions and preview tooling.
- **Risks:** Very large catalog increases drift risk; HTML-rich strings and placeholders (`%1`, `%2`, tags) are easy to break; old obsolete entries indicate long evolution.
- **Study notes:** Validate placeholder/tag parity and plural branches first; prioritize critical error/confirmation strings and Unicode taxonomy labels.

## `sources/desktop/plasma-workspace/po/sv/kio_applications.po`
- **Purpose:** Swedish strings for KIO `applications:/` worker.
- **Important symbols/config:** Minimal surface: “Applications/Programs” and “Unknown application folder”.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Labels/errors shown when browsing application virtual folder.
- **Risks:** Very old PO revision vs recent POT suggests potential staleness.
- **Study notes:** Quick file to audit for missing/fuzzy entries after template updates.

## `sources/desktop/plasma-workspace/po/sv/kio_desktop.po`
- **Purpose:** Swedish localization for KIO desktop folder worker.
- **Important symbols/config:** Single core label “Desktop Folder”.
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Naming of desktop virtual location in file UIs.
- **Risks:** Sparse file can hide unnoticed template changes.
- **Study notes:** Treat as low-effort consistency check with other folder naming conventions.

## `sources/desktop/plasma-workspace/po/sv/klipper.po`
- **Purpose:** Major Swedish localization for Klipper (clipboard manager), including config dialogs, actions/commands, and applet QML.
- **Important symbols/config:** Strong use of contexts (`@info`, `@action`, tooltips), regex/action-command UX, clipboard-vs-selection behavior, KConfig keys from `klipper.kcfg`, QR-code flow text.
- **Dependencies:** `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.cpp`, QML under `declarative/qml`, `klipper.kcfg`.
- **Integration role:** Defines full user mental model for clipboard history, automatic action popup, command execution, and editing.
- **Risks:** Many long explanatory strings with XML-like markup; translation precision impacts safety-sensitive options (history clearing, command output handling).
- **Study notes:** Cross-check consistency between KCM/app UI wording and `kcfg` option semantics; verify shortcut/placeholders rendering.

## `sources/desktop/plasma-workspace/po/sv/krdb.po`
- **Purpose:** Swedish localization for KRDB-generated header text.
- **Important symbols/config:** Template comment text with `%1` version/date substitution.
- **Dependencies:** `krdb.cpp`.
- **Integration role:** Metadata comments in generated resource/config outputs.
- **Risks:** Low functional risk, but placeholder corruption would break generated header readability.
- **Study notes:** Simple placeholder integrity check.

## `sources/desktop/plasma-workspace/po/sv/krunner.po`
- **Purpose:** Swedish localization for KRunner executable and `RunCommand` QML.
- **Important symbols/config:** CLI option/help strings (`-c`, plugin filtering/listing), search placeholders, pin/keep-open/configure actions, recent query management.
- **Dependencies:** `main.cpp`, `view.cpp`, `qml/RunCommand.qml`.
- **Integration role:** Covers both command-line and launcher UI workflows.
- **Risks:** Misleading CLI phrasing can affect scripting/automation usage; ellipsis/style consistency matters in launcher UX.
- **Study notes:** Validate plugin-related terms (`pluginId`) and clipboard-query behavior wording.

## `sources/desktop/plasma-workspace/po/sv/ksmserver.po`
- **Purpose:** Swedish localization for Plasma session manager (`ksmserver`) startup/logout/session-resource handling.
- **Important symbols/config:** Access checks (`read/write`), startup failure messaging, session options, notifications about exhausted session resources and problematic apps.
- **Dependencies:** `main.cpp`, `logout.cpp`, `server.cpp`.
- **Integration role:** Critical messaging during login/logout/session restoration and failure scenarios.
- **Risks:** High impact if wording is unclear during boot/session failure; diagnostics must remain precise.
- **Study notes:** Compare current active strings vs many obsolete legacy strings to understand behavior changes over releases.

## `sources/desktop/plasma-workspace/po/sv/libkicker.po`
- **Purpose:** Swedish localization for launcher/menu backend library (`libkicker`) used by application menu/start menu components.
- **Important symbols/config:** Action list verbs (pin, add to panel/desktop, edit app, uninstall/manage add-ons), model section names (Favorites, Recent, System actions), power/session actions.
- **Dependencies:** `actionlist.cpp`, `appentry.cpp`, `appsmodel.cpp`, `computermodel.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `runnermodel.cpp`, `systementry.cpp`, `systemmodel.cpp`.
- **Integration role:** Core taxonomy and context-menu language for app discovery and system action entry points.
- **Risks:** Presence of `fuzzy` markers on some “places/folders” strings signals possible untranslated or low-confidence text.
- **Study notes:** Audit fuzzy entries first; verify consistency between “Recent/Often Used” naming across categories.

## `sources/desktop/plasma-workspace/po/sv/libkmpris.po`
- **Purpose:** Swedish localization for MPRIS media controller KDED service and global shortcut labels.
- **Important symbols/config:** Shortcut titles for play/pause/next/previous/seek/volume.
- **Dependencies:** `kded/mprisservice.cpp`.
- **Integration role:** User-visible naming of media key actions in shortcut settings and related UIs.
- **Risks:** Duplicate/near-duplicate labels can confuse shortcut assignment.
- **Study notes:** Check terminological consistency for seek directions and time units.

## `sources/desktop/plasma-workspace/po/sv/libkworkspace.po`
- **Purpose:** Swedish localization for display/session location descriptions in workspace library.
- **Important symbols/config:** Session labeling patterns (`%1: %2`, `TTY login`, remote X login, `Unused`).
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** Presents session/user location descriptors in user-switch/session tools.
- **Risks:** Ambiguity in compact format strings if punctuation/order differs by locale.
- **Study notes:** Validate formatting for nested `%1/%2` composition.

## `sources/desktop/plasma-workspace/po/sv/libnotificationmanager.po`
- **Purpose:** Swedish localization for notification/job progress framework.
- **Important symbols/config:** Pluralized transfer progress strings, unread notification summaries during Do Not Disturb, app crash text.
- **Dependencies:** `abstractnotificationsmodel.cpp`, `job_p.cpp`, `jobsmodel*.cpp`, `notifications.cpp`.
- **Integration role:** Shared wording for file operation notifications and notification-center summaries.
- **Risks:** Plural/placeholder accuracy is critical for progress readability; mixed file/item branches must stay semantically aligned.
- **Study notes:** Test `%1/%2/%3` interpolation paths and singular/plural edge cases.

## `sources/desktop/plasma-workspace/po/sv/oom_notifier.po`
- **Purpose:** Swedish localization for out-of-memory notifier module.
- **Important symbols/config:** Distinguishes app vs background service termination; restart action label.
- **Dependencies:** `module.cpp`.
- **Integration role:** Explains kernel OOM kills to end users and offers recovery action.
- **Risks:** Message clarity is important to avoid user misattribution (“app crash” vs “kernel kill”).
- **Study notes:** Ensure command/app placeholders display safely in markup context.

## `sources/desktop/plasma-workspace/po/sv/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Swedish localization for Activity Bar applet.
- **Important symbols/config:** Activity switching tooltip/action and configuration menu entries.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Minimal UI strings for activity switching and activity manager access.
- **Risks:** Low; mostly action labels.
- **Study notes:** Keep wording aligned with global “Activities” terminology elsewhere in Plasma.

## `sources/desktop/plasma-workspace/po/sv/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Swedish localization for analog clock applet.
- **Important symbols/config:** Appearance/general config options and tooltip time/date sentence.
- **Dependencies:** `qml/config.qml`, `qml/configGeneral.qml`, `qml/main.qml`.
- **Integration role:** Controls labels for seconds hand/time zone display settings.
- **Risks:** Old PO revision may miss newer option phrasing.
- **Study notes:** Check consistency with digital clock terminology for shared concepts.

## `sources/desktop/plasma-workspace/po/sv/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Swedish localization for global application menu applet.
- **Important symbols/config:** Search labels, single-button/full-menu toggles, multi-screen menu visibility option.
- **Dependencies:** `appmenumodel.cpp`, `qml/config*.qml`, `qml/MenuDelegate.qml`.
- **Integration role:** Provides discoverability and configuration wording for appmenu behavior.
- **Risks:** One untranslated/empty Swedish string appears (`Show menus for apps on different screens`).
- **Study notes:** Fill missing translation; verify search label punctuation consistency.

## `sources/desktop/plasma-workspace/po/sv/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Swedish localization for standalone calendar applet.
- **Important symbols/config:** Week number toggles and compact icon display mode.
- **Dependencies:** `qml/config.qml`, `qml/configGeneral.qml`.
- **Integration role:** Basic calendar display configuration labels.
- **Risks:** Older translation snapshot may lag feature evolution.
- **Study notes:** Compare against digital clock calendar strings to avoid divergent wording.

## `sources/desktop/plasma-workspace/po/sv/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Swedish localization for camera usage indicator applet.
- **Important symbols/config:** Per-camera state labels (`Active/Idle/Error/...`) and tooltip pluralization for number of cameras in use.
- **Dependencies:** `qml/FullRepresentation.qml`, `qml/main.qml`.
- **Integration role:** Privacy/status surfacing for camera access.
- **Risks:** State vocabulary must stay short/clear in constrained panel UI.
- **Study notes:** Validate plural forms and neutral wording for unavailable state.

## `sources/desktop/plasma-workspace/po/sv/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Swedish localization for clipboard applet shell UI.
- **Important symbols/config:** Main empty-state, clear history, open clipboard settings.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Thin wrapper over Klipper functionality in applet form.
- **Risks:** Many legacy/obsolete entries indicate moved functionality; active set is small.
- **Study notes:** Confirm active strings remain synchronized with Klipper core terminology.

## `sources/desktop/plasma-workspace/po/sv/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Swedish localization for removable device notifier/plasmoid.
- **Important symbols/config:** Mount/eject/safe-remove/check/repair actions; detailed authorization and busy-error messages; device status/state strings; category filters (removable/non-removable/all).
- **Dependencies:** Action C++ classes (`actions/*`), `messageinfo.cpp`, and multiple QML views.
- **Integration role:** Primary UX text for storage device lifecycle and recovery hints.
- **Risks:** Several `fuzzy` markers on status strings; high ambiguity risk in mount/unmount wording and error causality.
- **Study notes:** Review fuzzy entries and ensure “remove” vs “unmount/eject” distinctions are consistent.

## `sources/desktop/plasma-workspace/po/sv/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Extensive Swedish localization for digital clock/calendar/time-zone applet.
- **Important symbols/config:** Appearance/calendar/time-zone configuration, date/time formats (12/24/locale/custom), timezone switching, clipboard export formats, missing-timezone warnings, event panel strings.
- **Dependencies:** Many QML config/view files plus plugin C++ (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- **Integration role:** Central clock/calendar UX text across panel, popup, tooltip, and settings.
- **Risks:** Very large surface with some apparently untranslated new offset strings (`hour later/earlier` entries); high placeholder/markup complexity.
- **Study notes:** Prioritize untranslated/fuzzy/new additions; test timezone offset phrasing and tooltip behavior in both singular/plural cases.

## `sources/desktop/plasma-workspace/po/sv/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Swedish localization for icon widget/applet handling launcher-like icons.
- **Important symbols/config:** File operation errors when creating/copying icon widget desktop files; context actions (`Properties`, `Open Containing Folder`).
- **Dependencies:** `iconapplet.cpp`, `qml/main.qml`.
- **Integration role:** User feedback for icon widget provisioning and file-backed launcher behavior.
- **Risks:** Error strings include file paths/placeholders; incorrect translation can reduce debuggability.
- **Study notes:** Verify `%1/%2` path placeholders and one sentence that appears grammatically malformed in Swedish output.

