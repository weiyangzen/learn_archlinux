# Research: sources/desktop/plasma-workspace/po/it/plasma_applet_org.kde.plasma.cameraindicator.po

Source group: `group-012856-cf797eabee3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/it/kfontinst.po`
- **Purpose:** Italian localization for KDE Font Installer stack (`apps/*`, `kcmfontinst/*`, `kio/KioFonts`, `viewpart/*`, `lib/*`), covering install/view/print/manage/group/filter flows.
- **Important symbols/configuration:** Rich use of `msgctxt`, plural forms, HTML/KUIT fragments, and large Unicode block/script label tables; contains legacy `#~` obsolete strings.
- **Dependencies:** Bound to many source modules (`Installer`, `Printer`, `KCmFontInst`, `JobRunner`, `FcEngine`, etc.); relies on KDE i18n formatting (`kde-format`) and FontConfig/domain terminology consistency.
- **Integration role:** User-visible text layer for font management UI and error handling in Plasma workspace.
- **Risks:** Very large catalog increases drift risk; technical typography terms and Unicode names are easy to mistranslate; old obsolete entries can confuse maintenance.
- **Study notes:** Prioritize reviewing error-path strings, pluralized confirmations, and terminology consistency across `kcmfontinst` + `kio` paths.

### FILE: `sources/desktop/plasma-workspace/po/it/kio_applications.po`
- **Purpose:** Italian strings for `kio_applications` KIO worker (“Applications/Programs”, unknown folder error).
- **Important symbols/configuration:** Minimal catalog; outdated revision metadata (`PO-Revision-Date` 2009) vs recent POT date.
- **Dependencies:** `kio_applications.cpp`; KDE KIO virtual folder UX.
- **Integration role:** Labels/errors for the applications virtual location.
- **Risks:** Stale translation metadata suggests potential lag for future string additions.
- **Study notes:** Low complexity; check consistency with other app-launcher naming (“Applicazioni”, “Programmi”).

### FILE: `sources/desktop/plasma-workspace/po/it/kio_desktop.po`
- **Purpose:** Localization for desktop KIO component label (“Desktop Folder”).
- **Important symbols/configuration:** Single active message; simple PO header.
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Names desktop virtual folder in file-management contexts.
- **Risks:** Very small file but old revision date may hide untranslated future updates.
- **Study notes:** Quick-maintenance file; easy to keep complete.

### FILE: `sources/desktop/plasma-workspace/po/it/klipper.po`
- **Purpose:** Italian localization for Klipper (clipboard manager), including config dialogs, QML UI, actions/regex command system, and history handling.
- **Important symbols/configuration:** Extensive KUIT tooltips, `%1/%v` placeholders, plural logic, and `klipper.kcfg` option labels/tooltips.
- **Dependencies:** C++ (`configdialog`, `editactiondialog`, `historymodel`, `klipper`) + QML pages; tied to clipboard behavior semantics (selection vs clipboard).
- **Integration role:** Defines all user-facing clipboard UX in Plasma applet + service.
- **Risks:** High semantic risk in technical guidance text (regex placeholders `%s`, `%0..%9`, clipboard policy options); stale obsolete block is large.
- **Study notes:** Validate consistency between `.kcfg` descriptions and QML labels; test placeholder safety in translated rich text.

### FILE: `sources/desktop/plasma-workspace/po/it/krdb.po`
- **Purpose:** Localization for KRDB-generated config header comments.
- **Important symbols/configuration:** Mainly template comment output string, with obsolete longer GTK warning block.
- **Dependencies:** `krdb.cpp`.
- **Integration role:** User-readable comments in generated config files.
- **Risks:** Minor; formatting/newline preservation is key.
- **Study notes:** Ensure translated comments remain accurate if generation logic changes.

### FILE: `sources/desktop/plasma-workspace/po/it/krunner.po`
- **Purpose:** Italian strings for KRunner app, CLI flags, and main QML shell.
- **Important symbols/configuration:** Command-line option descriptions (`-c`, plugin filters), placeholders for plugin-scoped search, recent query actions.
- **Dependencies:** `main.cpp`, `view.cpp`, `qml/RunCommand.qml`.
- **Integration role:** Localization for launcher/search entry point and command-line behavior docs.
- **Risks:** Old PO revision (2023) against newer POT may indicate missing updates; wording precision matters for CLI help.
- **Study notes:** Cross-check plugin/listing terms with `libkicker` and app-launcher UX for consistent vocabulary.

### FILE: `sources/desktop/plasma-workspace/po/it/ksecretprompter.po`
- **Purpose:** Localization for wallet unlock/create password prompt service.
- **Important symbols/configuration:** Security-sensitive prompt labels/titles; includes about-data author/copyright text.
- **Dependencies:** `src/ksecretprompter.cpp`, `src/main.cpp`.
- **Integration role:** Authentication prompt UI in wallet/secret flows.
- **Risks:** Security UX clarity is critical; wording must avoid ambiguity between unlock vs create.
- **Study notes:** Keep terminology for “wallet” consistent with KDE Wallet/KWallet translations.

### FILE: `sources/desktop/plasma-workspace/po/it/ksmserver.po`
- **Purpose:** Italian localization for Plasma session manager startup, logout, and session-resource error notifications.
- **Important symbols/configuration:** CLI options (restore session, remote connections, lock screen behavior), runtime diagnostics, notification labels.
- **Dependencies:** `logout.cpp`, `main.cpp`, `server.cpp`.
- **Integration role:** Core session lifecycle messaging and failure reporting.
- **Risks:** Misleading wording in startup failure diagnostics can block troubleshooting; resource-exhaustion notices must stay precise.
- **Study notes:** Compare with historical obsolete strings to track behavior deprecations (e.g., old shutdown dialogs).

### FILE: `sources/desktop/plasma-workspace/po/it/libkicker.po`
- **Purpose:** Localization for launcher/menu backend (`libkicker`): app actions, favorites, recents, power/session entries, system actions.
- **Important symbols/configuration:** Action labels for pinning/hiding/editing/uninstalling, model section headers (“Recent Files”, “Power / Session”), and system entry descriptions.
- **Dependencies:** Multiple models (`rootmodel`, `appsmodel`, `recentusagemodel`, `systementry`, etc.).
- **Integration role:** Shared text layer for kickoff/application-menu style launchers.
- **Risks:** Large surface + frequent UX evolution; inconsistent “recent/often used” translations can fragment UI.
- **Study notes:** Audit consistency of verbs (“Forget”, “Pin”, “Hide”) and punctuation style (ellipsis variants).

### FILE: `sources/desktop/plasma-workspace/po/it/libkmpris.po`
- **Purpose:** Italian localization for global media-control shortcuts (MPRIS service).
- **Important symbols/configuration:** Shortcut titles for play/pause/seek/volume and global shortcut category name.
- **Dependencies:** `kded/mprisservice.cpp`.
- **Integration role:** User-facing names in shortcut settings and OSD contexts.
- **Risks:** Terminology (“seek”, “media playback”) must stay short and actionable for keybinding UIs.
- **Study notes:** Confirm consistency with multimedia plasmoids/notifications.

### FILE: `sources/desktop/plasma-workspace/po/it/libkworkspace.po`
- **Purpose:** Localization for display/session listing labels in workspace library.
- **Important symbols/configuration:** Session formatting patterns (`%1: %2`, `session (location)`), TTY/X login descriptors.
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** Supports user/session identification in multi-seat/multi-session views.
- **Risks:** Formatting token order is critical; mistranslation can obscure host/session origin.
- **Study notes:** Verify punctuation and placeholders preserve readability in constrained UI widths.

### FILE: `sources/desktop/plasma-workspace/po/it/libnotificationmanager.po`
- **Purpose:** Italian localization for notification manager and job progress text.
- **Important symbols/configuration:** Heavy pluralized progress templates (“%2 of %1 files”), unread notification summaries during DND.
- **Dependencies:** `abstractnotificationsmodel`, `job_p`, `jobsmodel`, `notifications.cpp`.
- **Integration role:** Core wording for transfer jobs and notification-center summaries.
- **Risks:** Plural/context mismatches are high impact in progress UIs; translation currently shows at least one likely singular/plural inconsistency.
- **Study notes:** Re-verify each `msgid_plural` pair for semantic agreement (“item/file” variants).

### FILE: `sources/desktop/plasma-workspace/po/it/oom_notifier.po`
- **Purpose:** Localization for out-of-memory kill notifier and restart action.
- **Important symbols/configuration:** Distinguishes app vs background service termination; includes restart CTA.
- **Dependencies:** `module.cpp`.
- **Integration role:** Post-OOM user guidance in Plasma notifications.
- **Risks:** Must clearly communicate kernel-initiated termination and remediation without panic.
- **Study notes:** Keep technical term balance (“kernel Linux”, memory shortage) user-friendly but accurate.

### FILE: `sources/desktop/plasma-workspace/po/it/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Localization for Activity Bar applet actions.
- **Important symbols/configuration:** Activity switch action, context-menu entries to open manager/configure activities.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Minimal but visible labels in panel activity switching.
- **Risks:** Low; shortcut marker (`&`) placement matters.
- **Study notes:** Ensure “attività” terms match broader Plasma Activities UI.

### FILE: `sources/desktop/plasma-workspace/po/it/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for Analog Clock applet config and tooltip.
- **Important symbols/configuration:** Appearance/general options, second hand and timezone toggles, formatted tooltip with current time/date.
- **Dependencies:** `qml/config*.qml`, `qml/main.qml`.
- **Integration role:** Clock applet settings and hover info.
- **Risks:** Old revision date (2022) vs newer POT suggests potential missing strings.
- **Study notes:** Verify terminology alignment with digital clock/calendar applets.

### FILE: `sources/desktop/plasma-workspace/po/it/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Localization for global app menu applet search/config options.
- **Important symbols/configuration:** Search placeholders, appearance toggles, multi-screen menu behavior, usage tip.
- **Dependencies:** `appmenumodel.cpp`, QML config/delegate.
- **Integration role:** Text for top-panel app menu navigation/config.
- **Risks:** UX-critical toggles can be misunderstood if translations of “single button/full menu” are ambiguous.
- **Study notes:** Keep ellipsis/punctuation style consistent with other applets.

### FILE: `sources/desktop/plasma-workspace/po/it/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Localization for Calendar applet config (week numbers, compact icon mode).
- **Important symbols/configuration:** Option labels for compact icon content (day-of-month vs week number).
- **Dependencies:** `qml/configGeneral.qml`.
- **Integration role:** Controls calendar display preferences.
- **Risks:** Old revision (2019) indicates likely drift with modern applet features.
- **Study notes:** Compare with current calendar/plasmoid capabilities for missing/new strings.

### FILE: `sources/desktop/plasma-workspace/po/it/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Localization for camera usage indicator applet.
- **Important symbols/configuration:** Per-camera state labels (Active/Idle/Error/etc.), plural tooltip for cameras in use.
- **Dependencies:** `qml/FullRepresentation.qml`, `qml/main.qml`.
- **Integration role:** Privacy/status signaling for camera activity.
- **Risks:** Status wording should remain concise and unambiguous for privacy-sensitive UI.
- **Study notes:** Ensure singular/plural camera messages stay natural in notifications/tooltips.

### FILE: `sources/desktop/plasma-workspace/po/it/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Localization for clipboard applet shell (title, empty state, clear history, configure).
- **Important symbols/configuration:** Minimal current active strings; many related strings now obsolete (moved to Klipper catalogs).
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Lightweight front-end labels for clipboard plasmoid.
- **Risks:** Potential split-brain with `klipper.po` if string ownership keeps shifting.
- **Study notes:** Track where QR/edit/history strings live to avoid duplicate/inconsistent translations.

### FILE: `sources/desktop/plasma-workspace/po/it/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for removable-device notifier applet and device actions.
- **Important symbols/configuration:** Mount/open/eject/remove/check/repair actions, authorization and busy-device errors, device-state/status messages, filtering sections.
- **Dependencies:** C++ actions/message layer + QML representations (`DeviceItem`, `FullRepresentation`, `main.qml`).
- **Integration role:** Primary USB/disk insertion/removal UX and safety messaging.
- **Risks:** High operational risk if “remove/eject/mount” wording is unclear; pluralized app-blocking messages and safety warnings must be exact.
- **Study notes:** Review consistency of technical vs user-friendly verbs (“remove” vs “unmount”); verify all transient status labels remain short enough for compact list items.

