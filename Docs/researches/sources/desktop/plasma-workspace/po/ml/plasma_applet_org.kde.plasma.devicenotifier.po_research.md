# Research: sources/desktop/plasma-workspace/po/ml/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012901-9d5b400fcf33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/ml/kfontinst.po`
- **Purpose:** Malayalam localization for KDE Font Installer stack (`kfontinst`): install/print/view fonts, KCM font management, duplicate scan, and Unicode preview UI.
- **Important symbols/config:** PO header shows `Language: ml`, `Plural-Forms: nplurals=2; plural=(n != 1);`, `POT-Creation-Date: 2026-01-08`, older `PO-Revision-Date: 2021-09-26`.
- **Dependencies:** Strings map to many modules: `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/FcEngine.cpp`, `viewpart/*` (Unicode blocks/scripts and character metadata).
- **Integration role:** Central translation surface for Plasma font workflows (system settings module + helper apps + KIO font backend errors).
- **Risks:** Large translation drift (new POT vs old PO), many `fuzzy`/empty translations, and at least one semantic mismatch in duplicate-count strings (translated as “not found” for “found”).
- **Study notes:** Prioritize validation of fuzzy/error strings and plural correctness; then review long HTML/KUIT help text and Unicode category labels for terminology consistency.

## FILE: `sources/desktop/plasma-workspace/po/ml/kio_applications.po`
- **Purpose:** Localization for the `applications:/` KIO virtual folder labels and error text.
- **Important symbols/config:** Very small catalog (Applications/Programs + unknown folder), POT `2025-11-17`, PO revision `2020-11-20`.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Impacts file manager/browsing UX when entering application-menu virtual locations.
- **Risks:** Low technical risk due to size, but terminology split (`ആപ്പുകൾ` vs `പ്രോഗ്രാമുകള്‍`) may be style-inconsistent.
- **Study notes:** Check wording consistency with launcher/search modules (`libkicker`, `krunner`).

## FILE: `sources/desktop/plasma-workspace/po/ml/kio_desktop.po`
- **Purpose:** Localization for `desktop:/` KIO label (“Desktop Folder”).
- **Important symbols/config:** Single active message; POT `2025-11-17`, PO revision `2020-11-21`.
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Appears in file manager virtual location and related UI labels.
- **Risks:** Very low; only terminology quality risk (`ഡെസ്ക്ടോപ്പ് അറ`).
- **Study notes:** Confirm consistency with broader Malayalam translation style for “folder”.

## FILE: `sources/desktop/plasma-workspace/po/ml/klipper.po`
- **Purpose:** Major Malayalam localization for Klipper (clipboard history daemon/applet), including config dialogs, actions system, and QML UI.
- **Important symbols/config:** Extensive KConfig coverage (`klipper.kcfg`) and action system text (regex patterns, command output handling, popup behavior); POT `2026-05-22`, PO revision `2021-08-17`.
- **Dependencies:** `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.cpp`, `declarative/qml/*`.
- **Integration role:** User-facing clipboard interaction across tray menu, history filtering, QR export flow, and command-trigger actions.
- **Risks:** High localization debt: many `fuzzy` entries and many untranslated (`msgstr ""`) new strings; likely mixed Malayalam/English UI and possible unclear behavior descriptions.
- **Study notes:** Triage by impact: settings/tooltips explaining clipboard-selection semantics first, then QML action labels/status messages.

## FILE: `sources/desktop/plasma-workspace/po/ml/krdb.po`
- **Purpose:** Localization for KRDB-generated header comments (Plasma-to-toolkit settings export).
- **Important symbols/config:** One active multiline string in `krdb.cpp`; old fuzzy obsolete block remains as historical context.
- **Dependencies:** `krdb.cpp`.
- **Integration role:** Mostly diagnostic/generated text rather than frequent interactive UI.
- **Risks:** Low functional risk; stale obsolete guidance may confuse maintainers if mistaken as active.
- **Study notes:** Keep active header clean; ensure obsolete entries are not reintroduced unintentionally.

## FILE: `sources/desktop/plasma-workspace/po/ml/krunner.po`
- **Purpose:** Malayalam localization for KRunner binary options and QML search UI.
- **Important symbols/config:** CLI option/help strings (`main.cpp`) plus modern QML labels (“Configure”, “Pin Search”, recent queries); POT `2026-03-31`, PO revision `2021-01-05`.
- **Dependencies:** `main.cpp`, `view.cpp`, `qml/RunCommand.qml`.
- **Integration role:** Affects command palette usability, plugin filtering, and discoverability of settings.
- **Risks:** Multiple untranslated new strings and older PO date can degrade UX in core launcher flow.
- **Study notes:** Validate option help text accuracy and fill empty QML UI labels to avoid mixed-language runner UI.

## FILE: `sources/desktop/plasma-workspace/po/ml/ksmserver.po`
- **Purpose:** Localization for Plasma session manager startup/shutdown/logout paths and runtime failure notifications.
- **Important symbols/config:** Includes access/path errors, startup failure blocks, and newer resource-exhaustion/session-restore warnings.
- **Dependencies:** `logout.cpp`, `main.cpp`, `server.cpp`.
- **Integration role:** High-impact system session UX (login lifecycle, logout cancellation, restore failure notices).
- **Risks:** Several new notifications are untranslated; this can surface English during critical system-state messaging.
- **Study notes:** Prioritize translation of `@info:status` and `@label notification` entries for clear incident reporting.

## FILE: `sources/desktop/plasma-workspace/po/ml/libkicker.po`
- **Purpose:** Malayalam strings for application launcher/menu backend (`libkicker`): app entries, recent usage, favorites, system actions.
- **Important symbols/config:** Covers model families (`appsmodel`, `recentusagemodel`, `rootmodel`, `systementry`) and action list operations.
- **Dependencies:** `actionlist.cpp`, `appentry.cpp`, `appsmodel.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `systementry.cpp`.
- **Integration role:** Core Start-menu-like navigation and “recent/often used” surfaces in Plasma.
- **Risks:** Some fuzzy/empty translations (e.g., Places/Folders) and wording inconsistency in “Forget” actions may hurt clarity.
- **Study notes:** Harmonize vocabulary across recent items, files/folders/places, and destructive actions.

## FILE: `sources/desktop/plasma-workspace/po/ml/libkworkspace.po`
- **Purpose:** Localization for workspace display/session labeling via display manager APIs.
- **Important symbols/config:** Context-sensitive session strings (`TTY login`, `Unused`, `X login on host`) with updated msgctxt punctuation.
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** Used where active sessions/logins are listed or identified.
- **Risks:** Fuzzy flags indicate context changes not fully reviewed; small file but context-sensitive wording matters.
- **Study notes:** Verify translator intent for ellipsis/context updates and keep format placeholders intact.

## FILE: `sources/desktop/plasma-workspace/po/ml/libnotificationmanager.po`
- **Purpose:** Malayalam localization for notification center/job progress aggregation and unread-notification summaries.
- **Important symbols/config:** Rich pluralized progress strings (`job_p.cpp`) and Do-Not-Disturb unread summaries (`notifications.cpp`).
- **Dependencies:** `abstractnotificationsmodel.cpp`, `job_p.cpp`, `jobsmodel*.cpp`, `notifications.cpp`.
- **Integration role:** System-wide notifications and file operation progress feedback.
- **Risks:** Multiple untranslated plural entries (`msgstr ""`) and fuzzy key phrases; this is high-visibility and plural-sensitive.
- **Study notes:** Run strict plural/form checks first, then standardize `%1/%2` phrasing for notification body composition.

## FILE: `sources/desktop/plasma-workspace/po/ml/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for analog clock applet config/options.
- **Important symbols/config:** Appearance/general toggles (“Show seconds hand”, “Show time zone”) and tooltip with time/date placeholders.
- **Dependencies:** `qml/config.qml`, `qml/configGeneral.qml`, `qml/main.qml`.
- **Integration role:** Panel widget settings and hover tooltip text.
- **Risks:** Tooltip string is untranslated; otherwise coverage is mostly complete.
- **Study notes:** Ensure `%1/%2` tooltip placeholders read naturally in Malayalam sentence order.

## FILE: `sources/desktop/plasma-workspace/po/ml/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Localization for global application menu applet search/config UI.
- **Important symbols/config:** Search labels, single-button/full-menu toggles, multi-screen menu option.
- **Dependencies:** `appmenumodel.cpp`, `qml/config*.qml`, `qml/MenuDelegate.qml`.
- **Integration role:** Menubar integration applet behavior and discoverability.
- **Risks:** Some newer UI/help strings remain untranslated (notably usage tip and cross-screen option).
- **Study notes:** Align terminology with other applet config UIs for consistency.

## FILE: `sources/desktop/plasma-workspace/po/ml/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Localization for calendar applet configuration.
- **Important symbols/config:** Calendar version mode, week-number toggles, compact icon content mode.
- **Dependencies:** `qml/config.qml`, `qml/configGeneral.qml`.
- **Integration role:** Controls calendar popup and compact panel representation behavior.
- **Risks:** Low; active strings appear translated and small in scope.
- **Study notes:** Verify “compact” phrasing and week-number terminology consistency with locale expectations.

## FILE: `sources/desktop/plasma-workspace/po/ml/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Localization for clipboard applet wrapper UI (history list shell around Klipper features).
- **Important symbols/config:** Basic labels: contents/empty state/clear history/configure action.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Quick-access clipboard panel entry point in Plasma.
- **Risks:** Low for active strings; obsolete QR-related strings indicate prior feature migration.
- **Study notes:** Keep this file synchronized with `klipper.po` to avoid duplicated or diverging clipboard terminology.

## FILE: `sources/desktop/plasma-workspace/po/ml/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Malayalam localization for removable-device notifier applet, including mount/eject/remove/check/repair flows.
- **Important symbols/config:** New filesystem health actions/status (“Check for Errors”, “Repairing…”, authorization/repair failure messages), plus QML device list/state text.
- **Dependencies:** `actions/*.cpp`, `messageinfo.cpp`, `qml/DeviceItem.qml`, `qml/FullRepresentation.qml`, `qml/main.qml`.
- **Integration role:** Critical user feedback for safe-removal, mounting, and data-integrity operations.
- **Risks:** High: many new safety/error/authorization strings are fuzzy or untranslated, increasing risk of unclear device-operation outcomes.
- **Study notes:** Prioritize all failure/authorization/status strings first; these are operationally sensitive and should be fully localized.

