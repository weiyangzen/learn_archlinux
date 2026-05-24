# Research: sources/desktop/plasma-workspace/po/sk/plasma_applet_org.kde.plasma.cameraindicator.po

Source group: `group-012998-153b64d51646`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/sk/kfontinst.po`
- **Purpose:** Slovak localization for KDE font management stack (installer, viewer, printer, KCM, KIO `fonts:/`, Unicode preview).
- **Important symbols/config:** Extensive `msgctxt`, plural forms (`nplurals=3`), many placeholders (`%1`, `%2`), rich text/HTML tags (`<p>`, `<i>`, `<b>`), and long Unicode block/script label tables.
- **Dependencies:** Tied to `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/FcEngine.cpp`, `viewpart/*`.
- **Integration role:** User-facing strings across font install/move/delete/enable flows, duplicate scan, backend error handling, and preview UI.
- **Risks:** High drift risk (POT 2026 vs PO revision 2023), placeholder/tag integrity risk, terminology consistency risk across many modules.
- **Study notes:** This file is effectively a feature map of KDE font tooling; prioritize QA on destructive actions and backend error strings.

### `sources/desktop/plasma-workspace/po/sk/kio_applications.po`
- **Purpose:** Slovak strings for the `applications:/` KIO slave.
- **Important symbols/config:** Minimal surface (`Applications`, `Programs`, unknown folder error), old PO revision (2009).
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Labels/errors shown when browsing application entries via KIO.
- **Risks:** Very stale translation vintage vs POT 2025; likely unreviewed terminology.
- **Study notes:** Small file, easy to fully audit.

### `sources/desktop/plasma-workspace/po/sk/kio_desktop.po`
- **Purpose:** Localization for `desktop:/` KIO label(s).
- **Important symbols/config:** Single primary string (`Desktop Folder`), PO revision 2017.
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Naming of virtual desktop folder in file navigation.
- **Risks:** Low functional risk, moderate staleness risk.
- **Study notes:** Quick consistency check with other desktop-related Slovak terms.

### `sources/desktop/plasma-workspace/po/sk/klipper.po`
- **Purpose:** Full Slovak localization for Klipper (clipboard manager) and its QML UI.
- **Important symbols/config:** Heavy use of `@info/@action` contexts, regex/action configuration text, placeholders, rich text, and plural forms.
- **Dependencies:** `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.cpp`, `declarative/qml/*`, `klipper.kcfg`.
- **Integration role:** Drives settings UX, action popup behavior, clipboard history operations, and keyboard shortcut descriptions.
- **Risks:** POT 2026 vs PO 2023; likely semantic mismatches. Visible suspicious entry: `ClipboardMenu.qml` “Clear History” translated as “História farieb” (looks incorrect).
- **Study notes:** High-priority linguistic QA file due to safety-relevant clipboard action semantics.

### `sources/desktop/plasma-workspace/po/sk/krdb.po`
- **Purpose:** Localization for generated KDE Plasma resource header text.
- **Important symbols/config:** Very small active set; mostly comment/header output.
- **Dependencies:** `krdb.cpp`.
- **Integration role:** Localized comment lines in generated config/resource files.
- **Risks:** Low runtime risk; obsolete entries indicate historical behavior changes.
- **Study notes:** Treat as maintenance-only unless generator behavior changes.

### `sources/desktop/plasma-workspace/po/sk/krunner.po`
- **Purpose:** Slovak localization for KRunner app and Run Command QML.
- **Important symbols/config:** CLI option strings, plugin listing header, search placeholders, pin/configure actions.
- **Dependencies:** `main.cpp`, `view.cpp`, `qml/RunCommand.qml`.
- **Integration role:** Affects launcher CLI UX and interactive search UI.
- **Risks:** POT 2026 vs PO 2023 may miss nuance in newer plugin/filter flows.
- **Study notes:** Validate argument/help wording and plugin-related terminology.

### `sources/desktop/plasma-workspace/po/sk/ksecretprompter.po`
- **Purpose:** Localization for wallet unlock/create password prompts.
- **Important symbols/config:** Newer file (PO 2026), uses `@title/@label` and `<resource>%1</resource>`.
- **Dependencies:** `src/ksecretprompter.cpp`, `src/main.cpp`.
- **Integration role:** Authentication dialogs for wallet access lifecycle.
- **Risks:** Placeholder/tag accuracy critical for security prompts; otherwise low staleness.
- **Study notes:** Fresh translation; good baseline for newer terminology.

### `sources/desktop/plasma-workspace/po/sk/ksmserver.po`
- **Purpose:** Slovak strings for Plasma session manager (logout/startup/session restore).
- **Important symbols/config:** Startup diagnostics, permission errors, session-exit notices, resource exhaustion notifications.
- **Dependencies:** `logout.cpp`, `main.cpp`, `server.cpp`.
- **Integration role:** Core session lifecycle messaging and failure reporting.
- **Risks:** Wording clarity is critical during session failure; POT 2025 vs PO 2023 drift possible.
- **Study notes:** Prioritize validation of error severity/clarity and recovery guidance strings.

### `sources/desktop/plasma-workspace/po/sk/libkicker.po`
- **Purpose:** Localization for Kicker menu library (launcher menus, recents, system actions).
- **Important symbols/config:** Contextual menu actions, model category labels, frequent “forget/remove/hide” commands.
- **Dependencies:** `actionlist.cpp`, `appentry.cpp`, `appsmodel.cpp`, `computermodel.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `systementry.cpp`.
- **Integration role:** Powers app launcher interaction text across favorites/recents/system.
- **Risks:** POT 2026 vs PO 2023; consistency risk between similar verbs (remove/forget/hide/pin).
- **Study notes:** Check action phrasing consistency and destructive-action clarity.

### `sources/desktop/plasma-workspace/po/sk/libkmpris.po`
- **Purpose:** Slovak localization for global media control shortcut labels.
- **Important symbols/config:** Shortcut titles for play/pause/seek/volume category.
- **Dependencies:** `kded/mprisservice.cpp`.
- **Integration role:** Appears in shortcut settings and media-control UX.
- **Risks:** Low functional risk; seek-step phrasing precision matters.
- **Study notes:** Quick audit for consistent verb forms across actions.

### `sources/desktop/plasma-workspace/po/sk/libkworkspace.po`
- **Purpose:** Localization for display/session listing labels.
- **Important symbols/config:** Session format strings (`%1: %2`, `%1 (%2)`), TTY/X login descriptors.
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** User/session identification text in display manager/session tools.
- **Risks:** Placeholder ordering must stay intact.
- **Study notes:** Verify label clarity for remote vs local sessions.

### `sources/desktop/plasma-workspace/po/sk/libnotificationmanager.po`
- **Purpose:** Slovak strings for notification/job models and unread summary.
- **Important symbols/config:** Complex pluralized progress templates (`n of m`, files/items, destinations), DND unread summary.
- **Dependencies:** `abstractnotificationsmodel.cpp`, `job_p.cpp`, `jobsmodel*.cpp`, `notifications.cpp`.
- **Integration role:** Central wording for transfer progress and notification summaries.
- **Risks:** High plural/grammar complexity; errors here are user-visible and frequent.
- **Study notes:** Prioritize numeric/plural QA and `%1/%2/%3` variable semantics.

### `sources/desktop/plasma-workspace/po/sk/oom_notifier.po`
- **Purpose:** Localization for OOM-killer user notifications.
- **Important symbols/config:** Distinguishes app vs background service termination, restart action.
- **Dependencies:** `module.cpp`.
- **Integration role:** Critical low-memory incident messaging.
- **Risks:** Must remain clear, non-alarming, and actionable; placeholders critical.
- **Study notes:** Good candidate for UX tone review due to incident context.

### `sources/desktop/plasma-workspace/po/sk/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Strings for Activity Bar applet.
- **Important symbols/config:** Activity switch action and context-menu entries.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Activity navigation and configuration entry points.
- **Risks:** Low; mostly command labels.
- **Study notes:** Ensure consistency with global “Activities” terminology.

### `sources/desktop/plasma-workspace/po/sk/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for Analog Clock applet options/tooltip.
- **Important symbols/config:** Appearance/general settings, timezone/seconds visibility, tooltip date-time sentence.
- **Dependencies:** `qml/config*.qml`, `qml/main.qml`.
- **Integration role:** Applet configuration and hover information.
- **Risks:** Low; minor style consistency risk with digital clock wording.
- **Study notes:** Cross-check “time zone” phrasing with digital clock file.

### `sources/desktop/plasma-workspace/po/sk/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Localization for Application Menu applet.
- **Important symbols/config:** Search strings, appearance options, multi-screen behavior.
- **Dependencies:** `appmenumodel.cpp`, `qml/config*.qml`, `qml/MenuDelegate.qml`.
- **Integration role:** Global menu discoverability and behavior settings.
- **Risks:** Moderate staleness (PO 2023 vs POT 2026).
- **Study notes:** Validate option labels for single-button/full-menu semantics.

### `sources/desktop/plasma-workspace/po/sk/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Localization for compact calendar applet settings.
- **Important symbols/config:** Week number and compact icon display options.
- **Dependencies:** `qml/config*.qml`.
- **Integration role:** Calendar icon/popup behavior in panel.
- **Risks:** Older PO revision (2019) suggests potential stale terminology.
- **Study notes:** Small scope; quick modernization pass likely useful.

### `sources/desktop/plasma-workspace/po/sk/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Camera usage indicator strings.
- **Important symbols/config:** Device status states (Active/Idle/Error/etc.), plural tooltip for camera count.
- **Dependencies:** `qml/FullRepresentation.qml`, `qml/main.qml`.
- **Integration role:** Privacy/status signaling for camera usage.
- **Risks:** Status-state precision is important; low volume.
- **Study notes:** Verify consistency with other hardware/privacy indicators.

### `sources/desktop/plasma-workspace/po/sk/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Minimal strings for clipboard applet shell actions.
- **Important symbols/config:** Empty-state text, clear history, open config.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Top-level clipboard applet affordances (distinct from full Klipper file).
- **Risks:** Potential duplication drift with `klipper.po`.
- **Study notes:** Keep terminology synchronized with Klipper translations.

### `sources/desktop/plasma-workspace/po/sk/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for removable-device notifier actions, status, and errors.
- **Important symbols/config:** Authorization errors, busy-device diagnostics, mount/eject/remove/repair states, plural app list blocking unmount.
- **Dependencies:** `actions/*.cpp`, `messageinfo.cpp`, `qml/*.qml`.
- **Integration role:** Core storage-device UX and safe-removal guidance.
- **Risks:** High correctness importance. Notable suspect strings: “Checking…” and “Repairing…” translated as “Odstraňuje sa…” (semantic mismatch).
- **Study notes:** High-priority QA target due to potential user-safety misunderstanding.

### `sources/desktop/plasma-workspace/po/sk/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Full localization for Digital Clock applet (calendar/events/time zones/formatting).
- **Important symbols/config:** Rich configuration matrix (12/24h, date format custom patterns, timezone switching, tooltip offsets), many context labels.
- **Dependencies:** `CalendarView.qml`, `config*.qml`, `Tooltip.qml`, plugin C++ (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- **Integration role:** One of the highest-visibility Plasma applets; drives daily date/time UX.
- **Risks:** Large surface + POT 2026 vs PO 2023 means drift risk; placeholder/time-format help links must remain accurate.
- **Study notes:** Validate time-zone switching terminology and custom date-format guidance first.

### `sources/desktop/plasma-workspace/po/sk/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Localization for icon widget applet/file launcher actions.
- **Important symbols/config:** Error messages for widget folder/file copy failures, properties/open-containing-folder actions.
- **Dependencies:** `iconapplet.cpp`, `qml/main.qml`.
- **Integration role:** User feedback during icon widget creation and file operations.
- **Risks:** Low volume; operation-failure strings should stay precise for troubleshooting.
- **Study notes:** Check consistency with file-manager vocabulary used elsewhere.

