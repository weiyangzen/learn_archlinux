# Research: sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.cameraindicator.po

Source group: `group-013001-44b15e7d8c46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/plasma-workspace/po/sl/kfontinst.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/kfontinst.po)
- **Purpose:** Slovenian localization for the KDE font management stack (installer, printer, viewer, KCM, KIO fonts, font preview/viewpart).
- **Important symbols/config:** `Plural-Forms: nplurals=4`; extensive `%1/%2/%3` placeholders; mixed `kde-format` + HTML/KUIT markup (`<p>`, `<ul>`, `<i>`, `<resource>`); locale-specific alphabet samples and Unicode block/script labels.
- **Dependencies:** Strings are sourced from `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/FcEngine.cpp`, `viewpart/*`.
- **Integration role:** Provides most end-user text for Plasma’s font install/remove/enable/grouping/preview workflows.
- **Risks:** High regression surface from markup/placeholders; plural complexity; likely translation bug in disable-confirmation block (`KCmFontInst.cpp:1126` translated with “enable” wording in some plural forms).
- **Study notes:** Prioritize QA on destructive actions (delete/move/disable), backend error texts, and all `%n` plural paths.

## [sources/desktop/plasma-workspace/po/sl/kio_applications.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/kio_applications.po)
- **Purpose:** Slovenian labels/errors for the `applications:/` KIO worker.
- **Important symbols/config:** Small catalog (`Applications`, `Programs`, unknown folder error); old metadata (`PO-Revision-Date: 2008`) vs newer POT.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Names and error text shown when browsing application entries as virtual filesystem content.
- **Risks:** Metadata suggests staleness; `Project-Id-Version` still references `kio_settings` (legacy naming drift).
- **Study notes:** Check whether upstream added strings not yet translated; verify consistency of “Programi” terminology across launchers/KRunner.

## [sources/desktop/plasma-workspace/po/sl/kio_desktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/kio_desktop.po)
- **Purpose:** Slovenian text for desktop KIO worker.
- **Important symbols/config:** Single active string (`Desktop Folder`).
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Names the desktop virtual folder in UI contexts.
- **Risks:** Very small file but revision is older than POT; easy to miss new messages if added.
- **Study notes:** Quick completeness check against current POT is sufficient.

## [sources/desktop/plasma-workspace/po/sl/klipper.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/klipper.po)
- **Purpose:** Full Slovenian localization for Klipper (clipboard manager), including config UI, action engine, history model, and QML popup.
- **Important symbols/config:** Heavy use of KUIT (`<interface>`, `<shortcut>`, `<nl/>`), regex/action terminology, command substitution placeholders (`%s`, `%0..%9`), many pluralized counters/timeouts.
- **Dependencies:** `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.cpp`, `klipper.kcfg`, `declarative/qml/*`.
- **Integration role:** Drives text for clipboard history behavior, auto-actions, barcode/QR features, and shortcut/configuration UX.
- **Risks:** Markup breakage risk, command-placeholder mistranslation risk, long explanatory strings prone to semantic drift.
- **Study notes:** Validate security/command semantics text and “selection vs clipboard” explanations with functional tests.

## [sources/desktop/plasma-workspace/po/sl/krdb.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/krdb.po)
- **Purpose:** Localization of generated comment header written by `krdb` when exporting settings.
- **Important symbols/config:** One active multi-line template containing `%1` timestamp/version.
- **Dependencies:** `krdb.cpp`.
- **Integration role:** User-visible comments in generated config files (mainly GTK color-sync related output).
- **Risks:** Low runtime risk; stale obsolete block may confuse future translators about current behavior.
- **Study notes:** Confirm only active header is still intended in current code path.

## [sources/desktop/plasma-workspace/po/sl/krunner.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/krunner.po)
- **Purpose:** Slovenian localization for standalone KRunner app/CLI and its QML shell.
- **Important symbols/config:** CLI flags (`-c`, replace instance, plugin filters), plugin-list header context, search placeholders, recent query actions.
- **Dependencies:** `main.cpp`, `view.cpp`, `qml/RunCommand.qml`.
- **Integration role:** Covers command-line help and runtime launcher UI text for query/search flow.
- **Risks:** `PO-Revision-Date` significantly older than POT; old fuzzy/obsolete strings indicate ongoing API/UI churn.
- **Study notes:** Verify plugin-filter wording and shortcut/help actions against actual CLI behavior.

## [sources/desktop/plasma-workspace/po/sl/ksecretprompter.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/ksecretprompter.po)
- **Purpose:** Slovenian strings for wallet unlock/create password prompt service.
- **Important symbols/config:** Security-sensitive window titles and KUIT resource placeholders (`<resource>%1</resource>`).
- **Dependencies:** `src/ksecretprompter.cpp`, `src/main.cpp`.
- **Integration role:** Prompts users during wallet authentication/creation flows.
- **Risks:** Sensitive UX: ambiguous wording can cause wrong user decisions; terminology consistency for “wallet” should be checked.
- **Study notes:** Validate prompt clarity and action intent in real auth flows (unlock vs create).

## [sources/desktop/plasma-workspace/po/sl/ksmserver.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/ksmserver.po)
- **Purpose:** Slovenian localization for Plasma session manager startup, logout, and session-resource diagnostics.
- **Important symbols/config:** Access error messages (`read/write`), XSMP description, notifications about resource exhaustion and broken apps.
- **Dependencies:** `logout.cpp`, `main.cpp`, `server.cpp`.
- **Integration role:** User-facing text during session initialization/termination and failure handling.
- **Risks:** Error-path strings are critical for support/debugging; minor textual issues (e.g., spacing/typos) reduce clarity.
- **Study notes:** Re-check all startup failure messages and resource-exhaustion notices for precision and readability.

## [sources/desktop/plasma-workspace/po/sl/libkicker.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/libkicker.po)
- **Purpose:** Localization for launcher/menu models used by Kickoff/Kicker-style app menus.
- **Important symbols/config:** App actions (pin, properties, edit, uninstall/manage add-ons), favorites/recent/often-used categories, system session/power actions.
- **Dependencies:** `actionlist.cpp`, `appentry.cpp`, `appsmodel.cpp`, `computermodel.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `systementry.cpp`, `systemmodel.cpp`.
- **Integration role:** Core text for app-menu navigation, context menus, recents/favorites, and power/session entries.
- **Risks:** Terminology consistency (“application/program”), concise action labels needed for tight menu layouts.
- **Study notes:** Focus review on context-menu verbs and category naming consistency with other Plasma surfaces.

## [sources/desktop/plasma-workspace/po/sl/libkmpris.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/libkmpris.po)
- **Purpose:** Slovenian names for global media control shortcuts.
- **Important symbols/config:** Shortcut titles for play/pause/stop/next/previous/seek/volume and category label.
- **Dependencies:** `kded/mprisservice.cpp`.
- **Integration role:** Visible in shortcut settings and user notifications for media controls.
- **Risks:** Labels must stay short and action-specific to avoid shortcut confusion.
- **Study notes:** Confirm seek labels (`5s`, `30s`) remain understandable and consistent with media OSD wording.

## [sources/desktop/plasma-workspace/po/sl/libkworkspace.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/libkworkspace.po)
- **Purpose:** Localization for display/session descriptors (TTY, X login, location/session formatting).
- **Important symbols/config:** Context-sensitive `%1/%2` formatting for user/session/location composites.
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** Supports session/user-switching and display-manager-related status text.
- **Risks:** Context misuse can invert meaning (user vs host vs location).
- **Study notes:** Validate formatted outputs with sample data: TTY, remote X login, unused seats.

## [sources/desktop/plasma-workspace/po/sl/libnotificationmanager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/libnotificationmanager.po)
- **Purpose:** Slovenian text for notification aggregation and job progress notifications.
- **Important symbols/config:** Complex pluralized job-progress templates (`%1/%2/%3`), unread-notification summaries, DND recap text.
- **Dependencies:** `abstractnotificationsmodel.cpp`, `job_p.cpp`, `jobsmodel.cpp`, `jobsmodel_p.cpp`, `notifications.cpp`.
- **Integration role:** Central wording for file-operation notifications and notification-center summaries.
- **Risks:** High plural/case complexity; incorrect grammatical forms can make progress state ambiguous.
- **Study notes:** Test with 1/2/3/5 counts across file/item/job states and DND summaries.

## [sources/desktop/plasma-workspace/po/sl/oom_notifier.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/oom_notifier.po)
- **Purpose:** Localization for out-of-memory kill notifications and restart action.
- **Important symbols/config:** KUIT `<command>%1</command>` insertion; distinct app vs background-service messages.
- **Dependencies:** `module.cpp`.
- **Integration role:** Communicates kernel OOM decisions and suggested user remediation.
- **Risks:** Message clarity is critical to avoid panic/misinterpretation after app termination.
- **Study notes:** Verify wording around causality (“killed by kernel due to low memory”) and restart button intent.

## [sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.activitybar.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.activitybar.po)
- **Purpose:** Slovenian UI strings for Activity Bar applet.
- **Important symbols/config:** Activity switching label, context-menu entries for manager/config.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Text for quick activity switching and configuration access.
- **Risks:** Low; mostly command labels.
- **Study notes:** Ensure consistency with broader “Activities” terminology in Plasma settings.

## [sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.analogclock.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.analogclock.po)
- **Purpose:** Localization for analog clock applet settings and tooltip.
- **Important symbols/config:** Appearance/general toggles (`Show seconds hand`, `Show time zone`) and current time/date tooltip.
- **Dependencies:** `qml/config.qml`, `qml/configGeneral.qml`, `qml/main.qml`.
- **Integration role:** Controls configuration UX for analog clock presentation.
- **Risks:** Older revision vs newer POT suggests potential untranslated additions.
- **Study notes:** Check whether recent analog-clock options exist upstream but are absent here.

## [sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.appmenu.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.appmenu.po)
- **Purpose:** Slovenian text for global application menu applet.
- **Important symbols/config:** Search labels, appearance toggles (single button/full menu/multi-screen menus), menu delegate usage tip.
- **Dependencies:** `appmenumodel.cpp`, `qml/config*.qml`, `qml/MenuDelegate.qml`.
- **Integration role:** Drives appmenu search and configuration interface wording.
- **Risks:** Small but behavior-dependent labels can be misleading if not aligned to actual feature semantics.
- **Study notes:** Verify toggles against real behavior on single vs multi-screen setups.

## [sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.calendar.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.calendar.po)
- **Purpose:** Localization for compact calendar applet configuration.
- **Important symbols/config:** Week-number toggle, calendar version choice, compact icon display mode.
- **Dependencies:** `qml/config.qml`, `qml/configGeneral.qml`.
- **Integration role:** Settings labels for calendar widget behavior.
- **Risks:** Older revision date relative to POT may miss newer options.
- **Study notes:** Compare with current calendar applet options exposed in settings UI.

## [sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.cameraindicator.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.cameraindicator.po)
- **Purpose:** Slovenian strings for camera usage/privacy indicator applet.
- **Important symbols/config:** Per-device status labels (`Active`, `Idle`, `Error`, etc.) and tooltip pluralization for number of cameras in use.
- **Dependencies:** `qml/FullRepresentation.qml`, `qml/main.qml`.
- **Integration role:** Communicates camera activity state in system tray/popup.
- **Risks:** Plural forms appear mismapped for Slovenian indices; also a likely typo in “No camera is in use” translation (“kamene”).
- **Study notes:** Re-test plural outputs for counts 1/2/3+/many and correct grammatical mapping.

## [sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.clipboard.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.clipboard.po)
- **Purpose:** Minimal localization for clipboard applet shell actions.
- **Important symbols/config:** Core labels (`Clipboard Contents`, empty-state, clear history, configure).
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Front-layer applet text that complements deeper Klipper translations.
- **Risks:** Terminology divergence risk with `klipper.po` for similar concepts.
- **Study notes:** Cross-check wording consistency with Klipper popup/config strings.

## [sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.devicenotifier.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.devicenotifier.po)
- **Purpose:** Slovenian localization for removable-device notifier actions, statuses, and errors.
- **Important symbols/config:** Action set (`Mount`, `Open`, `Eject`, `Safely remove`, `Check for Errors`), operational statuses (`Checking…`, `Repairing…`, transfer warning), extensive authorization/error messages.
- **Dependencies:** `actions/*.cpp`, `messageinfo.cpp`, `qml/DeviceItem.qml`, `qml/FullRepresentation.qml`, `qml/main.qml`.
- **Integration role:** User guidance for mounting/unmounting, repair, safe removal, and automounter behavior.
- **Risks:** High UX impact if mount/remove wording is ambiguous; multi-app blocking message pluralization must stay correct.
- **Study notes:** Validate all critical failure paths (busy, unauthorized, repair failure) with real device scenarios.

## [sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.digitalclock.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.digitalclock.po)
- **Purpose:** Large Slovenian catalog for Digital Clock applet, calendar popup, timezone management, and related plugin menus.
- **Important symbols/config:** Rich settings surface (date/time formats, 12/24h, custom format docs link, timezone display modes, add/remove/switch zones), offset plural strings (earlier/later), tooltip warnings when timezone is unset.
- **Dependencies:** `CalendarView.qml`, `config*.qml`, `main.qml`, `Tooltip.qml`, `NoTimezoneWarning.qml`, `plugin/*.cpp`.
- **Integration role:** Primary panel clock UX and time/calendar interaction layer in Plasma.
- **Risks:** Complex conditional phrasing + plural logic + external link text increase regression risk; timezone wording must stay precise.
- **Study notes:** Execute scenario-based QA: local-only timezone, multiple timezones, missing timezone, custom date format, clipboard export options.

## [sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.icon.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.icon.po)
- **Purpose:** Localization for icon widget/applet file operations and properties.
- **Important symbols/config:** Error messages for folder creation/copy failures, open containing folder, properties action/title.
- **Dependencies:** `iconapplet.cpp`, `qml/main.qml`.
- **Integration role:** Supports desktop icon-widget management and contextual actions.
- **Risks:** Very old PO revision (2017) relative to POT; likely stale if feature set changed.
- **Study notes:** Check for missing modern strings and verify filesystem error wording remains accurate.

