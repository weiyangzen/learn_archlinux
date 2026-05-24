# Research: sources/desktop/plasma-workspace/po/ko/plasma_applet_org.kde.plasma.cameraindicator.po

Source group: `group-012884-96a6ae5e676d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/ko/kfontinst.po`
- **Purpose:** Korean localization for the full font-management stack (installer, printer, viewer, KCM, KIO font backend, preview/viewpart).
- **Important symbols/config:** Heavy use of `%1/%2`, HTML/KUIT tags (`<p>`, `<i>`, `<b>`, `<nl/>`), plural entries with Korean `Plural-Forms: nplurals=1; plural=0;`.
- **Dependencies (from references):** `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/FcEngine.cpp`, `viewpart/*`.
- **Integration role:** User-facing text for install/move/delete/enable flows, duplicate detection, backend errors, and Unicode preview labeling.
- **Risks:** Very large catalog increases placeholder/tag mismatch risk; some visible wording quality issues/typos suggest QA need; `PO-Revision-Date` (2024-11) lags `POT-Creation-Date` (2026-01), so untranslated/new strings are likely.
- **Study notes:** Prioritize QA on destructive-action prompts and backend error strings where mistranslation changes meaning.

### `sources/desktop/plasma-workspace/po/ko/kio_applications.po`
- **Purpose:** Korean strings for KIO `applications:/` virtual folder.
- **Important symbols/config:** Minimal catalog (`Applications`, `Programs`, unknown folder error).
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Labels/errors in app-browser KIO namespace.
- **Risks:** Very old translation revision (2008) vs newer POT (2025) suggests drift.
- **Study notes:** Low volume, high confidence to refresh quickly.

### `sources/desktop/plasma-workspace/po/ko/kio_desktop.po`
- **Purpose:** Localization for KIO desktop folder label.
- **Important symbols/config:** Single key string.
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Name shown for desktop virtual path/folder.
- **Risks:** Tiny file but stale revision date (2020 vs 2025 POT).
- **Study notes:** Easy maintenance target.

### `sources/desktop/plasma-workspace/po/ko/klipper.po`
- **Purpose:** Large Korean localization for Klipper (clipboard manager), including config dialogs, action system, and QML UI.
- **Important symbols/config:** `klipper.kcfg` option labels/tooltips, regex/action-command docs, `%1` placeholders, plurals, KUIT markup.
- **Dependencies:** `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.cpp`, QML pages.
- **Integration role:** Governs UX clarity for clipboard history, action popup automation, command execution behavior, and QR-code UI.
- **Risks:** Safety-sensitive wording for delete/clear actions; stale/legacy messages retained in obsolete section may mask functional evolution.
- **Study notes:** Validate placeholder semantics for `%s` / `%0..%9` and action-output behavior text carefully.

### `sources/desktop/plasma-workspace/po/ko/krdb.po`
- **Purpose:** Korean localization for KRDB-generated config header comments.
- **Important symbols/config:** Multiline template comment with `%1`.
- **Dependencies:** `krdb.cpp`.
- **Integration role:** Text inserted into generated resource/config files.
- **Risks:** Small scope; mostly cosmetic, but malformed newlines/comments would degrade generated output readability.
- **Study notes:** Confirm generated header formatting remains intact.

### `sources/desktop/plasma-workspace/po/ko/krunner.po`
- **Purpose:** Localization for KRunner app shell, CLI options, and QML run interface.
- **Important symbols/config:** CLI option help strings (`-c`, plugin filtering/listing), query placeholders, recent query labels.
- **Dependencies:** `main.cpp`, `view.cpp`, `qml/RunCommand.qml`.
- **Integration role:** User guidance for launching/searching and plugin-scoped queries.
- **Risks:** `PO-Revision-Date` (2023) behind `POT` (2026) indicates potential missing newer features.
- **Study notes:** Recheck command-line help consistency with current executable options.

### `sources/desktop/plasma-workspace/po/ko/ksmserver.po`
- **Purpose:** Korean strings for Plasma session manager lifecycle, startup checks, and resource exhaustion notices.
- **Important symbols/config:** Startup error messaging, session flags, executable/resource notifications.
- **Dependencies:** `logout.cpp`, `main.cpp`, `server.cpp`.
- **Integration role:** Critical system/session diagnostics shown at login/logout and restore phases.
- **Risks:** High impact if mistranslated (can confuse recovery/security actions).
- **Study notes:** Verify severity wording and actionability in low-resource/broken-app restore cases.

### `sources/desktop/plasma-workspace/po/ko/libkicker.po`
- **Purpose:** Localization for application launcher backend models/actions (favorites, recent usage, system actions).
- **Important symbols/config:** Action menu labels (`Pin`, `Hide`, `Forget`, power/session actions), model section titles.
- **Dependencies:** `actionlist.cpp`, `appentry.cpp`, `appsmodel.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `systementry.cpp`.
- **Integration role:** Core text for Kickoff/Application Menu behavior.
- **Risks:** Terminology consistency across launcher variants; stale obsolete entries may hide renamed features.
- **Study notes:** Check “Forget” vs delete semantics for privacy/history UX.

### `sources/desktop/plasma-workspace/po/ko/libkmpris.po`
- **Purpose:** Korean localization for global media-control shortcut names.
- **Important symbols/config:** Shortcut titles for play/pause/seek/volume.
- **Dependencies:** `kded/mprisservice.cpp`.
- **Integration role:** Names shown in shortcuts settings and possibly OSD/help surfaces.
- **Risks:** Minimal; but action direction/time (forward/backward 5s/30s) must stay precise.
- **Study notes:** Keep shortcut naming parallel and compact.

### `sources/desktop/plasma-workspace/po/ko/libkworkspace.po`
- **Purpose:** Localization for display manager/session location descriptors.
- **Important symbols/config:** Session formatting patterns (`%1: %2`, `Unused`, remote X login).
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** User/session lists in display/session management contexts.
- **Risks:** Low volume, but formatting placeholders are structural.
- **Study notes:** Confirm ambiguity-free wording for TTY vs X remote sessions.

### `sources/desktop/plasma-workspace/po/ko/libnotificationmanager.po`
- **Purpose:** Korean strings for notifications model and file-operation progress text.
- **Important symbols/config:** Pluralized transfer/job formats; unread notification summary and DND summary.
- **Dependencies:** `abstractnotificationsmodel.cpp`, `job_p.cpp`, `jobsmodel*`, `notifications.cpp`.
- **Integration role:** Central text for progress and notification center summaries.
- **Risks:** `%1/%2/%3` ordering errors can break progress readability; plural in Korean still single-form but variable order matters.
- **Study notes:** Regression-test copy/move progress sentence naturalness with real data.

### `sources/desktop/plasma-workspace/po/ko/oom_notifier.po`
- **Purpose:** Localization for out-of-memory termination alerts.
- **Important symbols/config:** Distinguishes app vs background service termination; restart action.
- **Dependencies:** `module.cpp`.
- **Integration role:** User-facing incident messaging for kernel OOM kills.
- **Risks:** High-stakes wording; should avoid panic while remaining explicit.
- **Study notes:** Validate `<command>%1</command>` rendering and restart-action label clarity.

### `sources/desktop/plasma-workspace/po/ko/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Strings for Activity Bar applet interactions.
- **Important symbols/config:** Activity switch action and configuration menu entries.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Context menu and activity switching hints.
- **Risks:** Low; mainly command discoverability.
- **Study notes:** Ensure accelerator key consistency in menu entries.

### `sources/desktop/plasma-workspace/po/ko/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Korean localization for analog clock applet config and tooltip.
- **Important symbols/config:** Seconds hand/time zone toggles and combined time/date tooltip string.
- **Dependencies:** `qml/config*.qml`, `qml/main.qml`.
- **Integration role:** Applet settings UX text.
- **Risks:** Old revision (2023) vs newer POT may miss newer options.
- **Study notes:** Check tooltip punctuation and compactness in panel hover.

### `sources/desktop/plasma-workspace/po/ko/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Localization for global app menu applet.
- **Important symbols/config:** Search labels, single-button/full-menu toggles, multi-screen menu behavior.
- **Dependencies:** `appmenumodel.cpp`, QML config and delegate files.
- **Integration role:** Panel appmenu discoverability and behavior settings.
- **Risks:** Option wording must clearly distinguish scope (single button vs full menu).
- **Study notes:** Validate translation consistency with System Settings terminology.

### `sources/desktop/plasma-workspace/po/ko/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Korean strings for standalone calendar applet settings.
- **Important symbols/config:** Week-number display and compact-icon mode options.
- **Dependencies:** `qml/configGeneral.qml`.
- **Integration role:** Calendar widget configuration labels.
- **Risks:** Stale revision (2020) suggests possible missing new config entries.
- **Study notes:** Harmonize terms with digital clock calendar options.

### `sources/desktop/plasma-workspace/po/ko/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Localization for camera privacy/activity indicator applet.
- **Important symbols/config:** Camera status states (`Active`, `Idle`, `Error`, etc.) and plural camera-in-use tooltip.
- **Dependencies:** `qml/FullRepresentation.qml`, `qml/main.qml`.
- **Integration role:** Privacy/status visibility for camera usage.
- **Risks:** Status labels must be brief and unambiguous.
- **Study notes:** Verify plural tooltip and unavailable-state wording for accessibility.

### `sources/desktop/plasma-workspace/po/ko/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Thin wrapper applet strings around clipboard popup/config entry points.
- **Important symbols/config:** Empty-state, clear-history, configure action labels.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Panel applet shell for Klipper access.
- **Risks:** Minimal; mostly consistency with main Klipper catalog.
- **Study notes:** Keep terms aligned with `klipper.po` (“history”, “clear”).

### `sources/desktop/plasma-workspace/po/ko/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Large localization for removable-device notifier, mount/eject/repair flows, and device-status messaging.
- **Important symbols/config:** Action labels (`Mount`, `Eject`, `Safely remove`), blocking-app diagnostics, progress states in QML.
- **Dependencies:** action handlers (`checkaction`, `mountaction`, `mountandopenaction`), `messageinfo.cpp`, multiple QML views.
- **Integration role:** Primary UX for storage hotplug lifecycle and safety prompts.
- **Risks:** Security/permission and data-loss sensitive; subtle wording errors can cause unsafe unplug behavior.
- **Study notes:** Prioritize QA for “remove vs unmount” terminology and busy-device multi-app message formatting.

### `sources/desktop/plasma-workspace/po/ko/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Comprehensive localization for digital clock/calendar popup, timezone management, formatting controls, and clipboard time conversions.
- **Important symbols/config:** Extensive config options, date/time format docs link, timezone switching, event add actions, offset descriptions.
- **Dependencies:** Many QML files (`config*`, `CalendarView`, `Tooltip`, `main`) plus plugin C++ (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- **Integration role:** Core panel clock experience and calendar/timezone interaction.
- **Risks:** Very large/stale mix (`PO-Revision-Date` 2026-04 with many obsolete legacy entries) increases maintenance complexity; placeholder-rich relative-time strings are error-prone.
- **Study notes:** Focus regression testing on timezone offsets (“later/earlier”), custom date format UX text, and missing-timezone warnings.

### `sources/desktop/plasma-workspace/po/ko/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Localization for desktop/panel icon applet file operations and properties.
- **Important symbols/config:** Error strings for widget-folder creation/copy operations; “Open Containing Folder”, “Properties”.
- **Dependencies:** `iconapplet.cpp`, `qml/main.qml`.
- **Integration role:** Feedback for icon applet setup and file-launcher management.
- **Risks:** Old revision (2017) likely behind current behavior.
- **Study notes:** Confirm filesystem error messages still map to current failure paths and placeholders.

