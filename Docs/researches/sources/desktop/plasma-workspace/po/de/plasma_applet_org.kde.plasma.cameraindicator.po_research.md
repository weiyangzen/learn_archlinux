# Research: sources/desktop/plasma-workspace/po/de/plasma_applet_org.kde.plasma.cameraindicator.po

Source group: `group-012752-733adb02da9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/de/kded_geotimezoned.po`
- **Purpose:** German localization for the geolocation time-zone KDED module OSD/error messages.
- **Important symbols/config:** Context-sensitive short OSD strings (`msgctxt "OSD, keep short"`), placeholders `%1/%2`, and runtime error text for refresh/invalid zone handling.
- **Dependencies:** `geotimezonemodule.cpp` message IDs; KDE i18n formatting (`kde-format`).
- **Integration role:** User-visible timezone-change feedback in Plasma background service flows.
- **Risks:** OSD brevity constraints + placeholder order must remain intact; mistranslation can confuse clock/timezone state.
- **Study notes:** Small, high-impact UX surface; verify `%1/%2` semantics against source when changing.

## `sources/desktop/plasma-workspace/po/de/kfontinst.po`
- **Purpose:** German localization for KDE Font Installer stack (apps, KCM, KIO backend, font view part, Unicode metadata).
- **Important symbols/config:** Extensive pluralization, many `%1/%2/%3` placeholders, HTML/KUIT fragments (`<p>`, `<i>`, `<b>`, `<resource>`), action labels and confirmation dialogs, Unicode block/script names.
- **Dependencies:** Broadly tied to `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/FcEngine.cpp`, `viewpart/*`; fontconfig/KIO/session daemon error flows implied by strings.
- **Integration role:** End-user text for install/delete/move/enable/disable/print flows, duplicate scanning, backend failures, and glyph preview tooling.
- **Risks:** Very high regression risk from placeholder/markup breakage; inconsistent terminology across app/KCM/KIO can degrade usability; some historical obsolete strings show long-term churn.
- **Study notes:** Treat as a critical localization hub; prioritize validation of plural forms, command-line option texts, and all error-path messages.

## `sources/desktop/plasma-workspace/po/de/kio_applications.po`
- **Purpose:** German strings for `applications:/` KIO worker.
- **Important symbols/config:** Minimal labels (“Applications/Programs”) and unknown-folder error.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Naming and failure feedback in virtual applications directory browsing.
- **Risks:** Old revision date vs newer POT suggests potential untranslated/new strings elsewhere.
- **Study notes:** Tiny file; fast to audit for freshness and consistency with current KDE terminology.

## `sources/desktop/plasma-workspace/po/de/kio_desktop.po`
- **Purpose:** German localization for `desktop:/` KIO worker.
- **Important symbols/config:** Single primary label (“Desktop Folder”).
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** User-facing name for virtual desktop folder endpoint.
- **Risks:** Very old PO revision relative to POT; low volume but stale-maintenance signal.
- **Study notes:** Low complexity; mainly monitor for new strings not yet localized.

## `sources/desktop/plasma-workspace/po/de/klipper.po`
- **Purpose:** German localization for Klipper clipboard manager (C++ + QML + config).
- **Important symbols/config:** Many config labels (`klipper.kcfg` keys), action/menu strings, regex-action editor help, placeholders `%1`, `%v`, rich KUIT/HTML text, plural handling.
- **Dependencies:** `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.cpp`, QML UI files.
- **Integration role:** Complete UX language layer for clipboard history, action automation, barcode/QR UI, and command invocation behavior.
- **Risks:** High due to regex/help semantics, command-output options, and security-relevant wording around actions; stale/obsolete blocks indicate frequent feature evolution.
- **Study notes:** Validate consistency between classic and QML surfaces; recheck terms around selection vs clipboard to avoid Linux/X11 behavior confusion.

## `sources/desktop/plasma-workspace/po/de/krdb.po`
- **Purpose:** German localization for KRDB-generated config header comments.
- **Important symbols/config:** Template comment block with `%1` (likely version/timestamp metadata).
- **Dependencies:** `krdb.cpp`.
- **Integration role:** Generated file annotations when Plasma writes theme/color integration files.
- **Risks:** Low runtime impact; comment text still affects user guidance in generated configs.
- **Study notes:** Obsolete longer advisory comment suggests past GTK override guidance was reduced.

## `sources/desktop/plasma-workspace/po/de/krunner.po`
- **Purpose:** German localization for KRunner core app CLI/QML interface.
- **Important symbols/config:** Command-line option descriptions (`-c`, plugin filtering/listing), “Available plugins” header, QML commands (configure/pin/recent queries), `%1` plugin scope text.
- **Dependencies:** `main.cpp`, `view.cpp`, `qml/RunCommand.qml`.
- **Integration role:** User-facing language for launcher startup modes and search UI behavior.
- **Risks:** CLI help text accuracy matters for scripting; placeholder/ellipsis consistency affects UX polish.
- **Study notes:** Modernized file with recent POT/PO dates; good candidate for checking plugin terminology alignment with libkicker/runner UIs.

## `sources/desktop/plasma-workspace/po/de/ksecretprompter.po`
- **Purpose:** German localization for wallet secret prompt service.
- **Important symbols/config:** Authentication/create-wallet prompts with `<resource>%1</resource>`, app metadata/author strings, replace-instance option.
- **Dependencies:** `src/ksecretprompter.cpp`, `src/main.cpp`.
- **Integration role:** Security-sensitive prompt wording for unlocking/creating wallet credentials.
- **Risks:** Misleading translation could cause trust or consent issues; ensure imperative wording is clear.
- **Study notes:** Newer component (2026 copyright); small but security-critical text surface.

## `sources/desktop/plasma-workspace/po/de/ksmserver.po`
- **Purpose:** German localization for Plasma session manager (startup checks, logout/session resource issues).
- **Important symbols/config:** Startup access errors to `%1`, session management descriptions/options, notifications about resource exhaustion and broken app restore.
- **Dependencies:** `main.cpp`, `logout.cpp`, `server.cpp`.
- **Integration role:** Core session lifecycle messaging (startup failure, logout cancellation, restore problems).
- **Risks:** High user impact during failure modes; translation precision around “session resources exhausted” is important for diagnostics.
- **Study notes:** Contains many obsolete legacy strings; current active set is smaller and more focused on modern failure notifications.

## `sources/desktop/plasma-workspace/po/de/libkicker.po`
- **Purpose:** German localization for Kickoff/Kicker menu models and actions.
- **Important symbols/config:** Context menus (pin, add to panel, hide/unhide), recent/frequent categories, system/session actions, runner/search labels.
- **Dependencies:** `actionlist.cpp`, `appentry.cpp`, `appsmodel.cpp`, `computermodel.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `systementry.cpp`.
- **Integration role:** Primary menu/navigation wording across app launcher, favorites, recents, and power/session entries.
- **Risks:** Terminology consistency is critical across multiple menu paradigms; small mistranslations can break discoverability.
- **Study notes:** Active and broad; review alongside KRunner and systementry strings for coherent launcher semantics.

## `sources/desktop/plasma-workspace/po/de/libkmpris.po`
- **Purpose:** German localization for global media control service shortcuts.
- **Important symbols/config:** Shortcut titles for play/pause/seek/volume/stop and category name.
- **Dependencies:** `kded/mprisservice.cpp`.
- **Integration role:** Names shown in global shortcuts settings and media-control actions.
- **Risks:** Low complexity; action wording must remain unambiguous for keybinding setup.
- **Study notes:** Straightforward, mostly imperative labels.

## `sources/desktop/plasma-workspace/po/de/libkworkspace.po`
- **Purpose:** German localization for display/session listing strings in workspace library.
- **Important symbols/config:** Session descriptors (`TTY login`, `X login on %1`, `%1: %2`, `%1 (%2)`), “Unused”.
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** User/session identity rendering in login/session-management contexts.
- **Risks:** Formatting placeholders and context labels must remain accurate to avoid ambiguity.
- **Study notes:** Small stable set; mostly formatting-driven localization.

## `sources/desktop/plasma-workspace/po/de/libnotificationmanager.po`
- **Purpose:** German localization for notification/job progress models.
- **Important symbols/config:** Complex pluralized transfer strings, `%1/%2/%3` sequencing, unread-notification summary with Do Not Disturb, action button label.
- **Dependencies:** `abstractnotificationsmodel.cpp`, `job_p.cpp`, `jobsmodel*.cpp`, `notifications.cpp`.
- **Integration role:** Unified language for background job progress and notification center summaries.
- **Risks:** High for plural/placeholder correctness in progress text; mistranslation can misreport counts/targets.
- **Study notes:** Verify grammar in transfer templates across singular/plural and item/file distinctions.

## `sources/desktop/plasma-workspace/po/de/oom_notifier.po`
- **Purpose:** German localization for out-of-memory kill notifier module.
- **Important symbols/config:** Title, user-facing kernel-termination explanation, restart action.
- **Dependencies:** `module.cpp`.
- **Integration role:** Communicates OOM events and suggested remediation.
- **Risks:** Incident messaging should stay clear and non-alarming while technically accurate.
- **Study notes:** Small operationally important file; keep `%1` command naming intact.

## `sources/desktop/plasma-workspace/po/de/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** German localization for Activity Bar applet.
- **Important symbols/config:** Switch action (`%1`), context menu for activity manager/configure.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Activity switching and management entry points in panel widget.
- **Risks:** Low; ensure accelerator markers (`&`) and activity naming are preserved.
- **Study notes:** Minimal surface, recent maintenance.

## `sources/desktop/plasma-workspace/po/de/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** German localization for Analog Clock applet config and tooltip.
- **Important symbols/config:** Appearance/general options (seconds hand, timezone), tooltip with `%1/%2`.
- **Dependencies:** `qml/config*.qml`, `qml/main.qml`.
- **Integration role:** Clock display preferences and hover information.
- **Risks:** Old PO revision suggests possible drift; tooltip phrasing should remain natural with locale date/time formatting.
- **Study notes:** Lightweight file; check alignment with digital clock/calendar terminology.

## `sources/desktop/plasma-workspace/po/de/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** German localization for global application menu applet.
- **Important symbols/config:** Search field labels, appearance toggles (single button/full menu/cross-screen behavior), usage tip.
- **Dependencies:** `appmenumodel.cpp`, `qml/configGeneral.qml`, `qml/MenuDelegate.qml`.
- **Integration role:** Controls how app menus are exposed in panel/top bar workflows.
- **Risks:** Behavioral option text must be precise to avoid misconfiguration.
- **Study notes:** Recently updated; small but configuration-critical strings.

## `sources/desktop/plasma-workspace/po/de/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** German localization for Calendar applet settings.
- **Important symbols/config:** Week-number and compact-icon mode options.
- **Dependencies:** `qml/configGeneral.qml`.
- **Integration role:** User preferences for calendar icon and calendar grid details.
- **Risks:** Very old PO revision; likely stale compared to newer POT timeline.
- **Study notes:** Audit for missing newer strings likely introduced after 2019.

## `sources/desktop/plasma-workspace/po/de/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** German localization for camera-usage indicator applet.
- **Important symbols/config:** Device status labels (Active/Idle/Error/etc.), plural tooltip for active cameras.
- **Dependencies:** `qml/FullRepresentation.qml`, `qml/main.qml`.
- **Integration role:** Privacy/status visibility for camera access in system tray.
- **Risks:** Status wording must be concise and trust-preserving; plural handling important for multiple devices.
- **Study notes:** Clear state machine vocabulary makes it good for QA state-coverage checks.

## `sources/desktop/plasma-workspace/po/de/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** German localization for clipboard tray applet shell.
- **Important symbols/config:** Main labels (“Clipboard Contents”, empty state, clear history, configure).
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Lightweight entry point to Klipper/clipboard features from panel.
- **Risks:** Conceptual overlap with `klipper.po`; inconsistency can confuse users.
- **Study notes:** Keep terms synchronized with Klipper core strings.

## `sources/desktop/plasma-workspace/po/de/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** German localization for removable-device notifier applet and actions.
- **Important symbols/config:** Mount/eject/remove/repair actions, authorization and busy-device errors, app-blocking list with plural forms, status progress labels (“Checking…”, “Repairing…”, “Accessing…”).
- **Dependencies:** `actions/*`, `messageinfo.cpp`, multiple QML views (`DeviceItem`, `FullRepresentation`, `main`).
- **Integration role:** End-to-end UX for device lifecycle: detect, mount, open, verify, repair, safely remove.
- **Risks:** High operational impact; incorrect wording can lead to unsafe unplug behavior or misunderstanding of permission/errors.
- **Study notes:** Ensure consistency between “remove” (user-friendly) and technical unmount semantics; verify pluralized blocker-app messages carefully.

