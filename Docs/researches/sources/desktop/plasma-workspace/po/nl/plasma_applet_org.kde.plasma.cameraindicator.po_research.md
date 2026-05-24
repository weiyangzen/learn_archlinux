# Research: sources/desktop/plasma-workspace/po/nl/plasma_applet_org.kde.plasma.cameraindicator.po

Source group: `group-012914-b516f424f910`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/nl/kfontinst.po`
- **Purpose:** Dutch localization for KDE font management stack (`kfontinst`): installer, printer, viewer, KCM, KIO fonts, and font viewpart.
- **Important symbols/config:** Covers operation flows (`Install`, `Move`, `Enable/Disable`, `Delete`, duplicate scan), backend/system-daemon errors, and rich domain vocab (font family/style/weight/slant, Unicode blocks/scripts, preview presets).
- **Dependencies & integration:** Mirrors strings from `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/Fc*`, `viewpart/*`; tightly coupled to FontConfig/font daemon and KIO protocol behavior.
- **Risks:** Very large catalog increases drift risk; plural and placeholder fidelity (`%1`, `%2`, HTML tags) are critical; mixed legacy/obsolete entries can hide stale terminology.
- **Study notes:** Treat as a canonical map of the full font-management UX and error model in Plasma.

### `sources/desktop/plasma-workspace/po/nl/kio_applications.po`
- **Purpose:** Dutch strings for `applications:/` KIO slave.
- **Important symbols/config:** Core labels (`Applications`, `Programs`) and invalid-folder error.
- **Dependencies & integration:** Bound to `kio_applications.cpp`; appears in file dialogs/launchers that browse app menus.
- **Risks:** Old PO revision date vs newer POT suggests possible untranslated/new strings in upstream.
- **Study notes:** Minimal file; useful for protocol naming consistency checks.

### `sources/desktop/plasma-workspace/po/nl/kio_desktop.po`
- **Purpose:** Dutch localization for `desktop:/` KIO endpoint.
- **Important symbols/config:** Single visible label `Desktop Folder`.
- **Dependencies & integration:** Used by `kio_desktop.cpp`; affects file manager/system places labeling.
- **Risks:** Very small surface, but stale revision can still mismatch updated source wording.
- **Study notes:** Acts as a naming anchor rather than behavior-defining text.

### `sources/desktop/plasma-workspace/po/nl/klipper.po`
- **Purpose:** Dutch localization for Klipper clipboard manager (C++ core + QML UI + config KCM).
- **Important symbols/config:** Clipboard history size, selection/clipboard sync semantics, action-popup behavior, regex-based actions/commands, barcode/QR UX, history filtering/starred items.
- **Dependencies & integration:** Strings span `configdialog`, action editors, history model, applet QML, and `klipper.kcfg`; tied to KDE config framework and clipboard APIs.
- **Risks:** High correctness sensitivity for advanced user guidance text and placeholders (`%s`, `%0-%9`, `%1`); stale obsolete entries indicate long evolution and possible terminology carryover.
- **Study notes:** Good source for understanding KDE’s nuanced X11/Wayland clipboard-selection model and user-facing automation controls.

### `sources/desktop/plasma-workspace/po/nl/krdb.po`
- **Purpose:** Dutch text for `krdb` output header comment generation.
- **Important symbols/config:** Template comment indicating generated resources by Plasma with timestamp/version `%1`.
- **Dependencies & integration:** Connected to `krdb.cpp` resource/database writing path.
- **Risks:** Low functional risk; mostly cosmetic metadata text.
- **Study notes:** Useful marker when tracing generated X resource files.

### `sources/desktop/plasma-workspace/po/nl/krunner.po`
- **Purpose:** Dutch localization for KRunner executable and QML shell.
- **Important symbols/config:** CLI options (`-c` clipboard query, replace instance, list plugins, restrict plugin), query placeholder strings, recent queries, pin/keep-open UX.
- **Dependencies & integration:** Bridges `main.cpp`, `view.cpp`, and `qml/RunCommand.qml`; depends on plugin discovery/execution pipeline.
- **Risks:** Placeholder/plugin-name interpolation must remain exact; older PO revision may miss newer UI strings.
- **Study notes:** Captures both headless CLI and interactive runner behavior in one localization unit.

### `sources/desktop/plasma-workspace/po/nl/ksecretprompter.po`
- **Purpose:** Dutch localization for wallet secret prompt service.
- **Important symbols/config:** Two primary flows: unlock existing wallet and create wallet; includes service metadata and replace-instance option.
- **Dependencies & integration:** `ksecretprompter.cpp` + `main.cpp`; integrates with wallet/authentication stack.
- **Risks:** Security UX wording must be precise to avoid user confusion in credential prompts.
- **Study notes:** Newer file with fresh revision; likely closer to upstream completeness.

### `sources/desktop/plasma-workspace/po/nl/ksmserver.po`
- **Purpose:** Dutch strings for Plasma session manager (`ksmserver`): startup checks, logout/session restore, resource exhaustion notifications.
- **Important symbols/config:** Access checks (`read/write`), session-exit state, restore flags, lock-screen support modes, XSMP/session-resource exhaustion warnings.
- **Dependencies & integration:** Mapped to `main.cpp`, `logout.cpp`, `server.cpp`; central to session lifecycle and app restoration.
- **Risks:** Critical operational messages; translation clarity affects troubleshooting during failed startup/restore scenarios.
- **Study notes:** Obsolete block documents historical power/logout UX evolution.

### `sources/desktop/plasma-workspace/po/nl/libkicker.po`
- **Purpose:** Dutch localization for launcher/menu models used by Plasma menus (Kickoff/Kicker family).
- **Important symbols/config:** Context actions (`Add to Desktop`, `Pin to Task Manager`, `Edit Application`, uninstall/manage add-ons), model categories (Favorites, Recent Files/Places/Apps, System actions).
- **Dependencies & integration:** Strings across `actionlist`, `appentry`, `appsmodel`, `rootmodel`, `systementry`; tied to app launcher UI and recent-usage providers.
- **Risks:** High UX consistency risk due to cross-model reuse; category naming must stay coherent with menu behavior.
- **Study notes:** Strong reference for launcher information architecture and action taxonomy.

### `sources/desktop/plasma-workspace/po/nl/libkmpris.po`
- **Purpose:** Dutch strings for MPRIS media control service/global shortcuts.
- **Important symbols/config:** Shortcut titles for play/pause, next/previous, seek ±5s/±30s, stop, volume up/down.
- **Dependencies & integration:** `kded/mprisservice.cpp`; integrates with global accelerator system and media player MPRIS endpoints.
- **Risks:** Low; mostly shortcut naming, but ambiguity in transport-action wording can impact usability.
- **Study notes:** Compact map of supported global media control verbs.

### `sources/desktop/plasma-workspace/po/nl/libkworkspace.po`
- **Purpose:** Dutch localization for display-manager/session labeling utilities.
- **Important symbols/config:** Session labels like `TTY login`, remote `X login`, `Unused`, combined `user: session`.
- **Dependencies & integration:** `kdisplaymanager.cpp`; used in user/session switching views and system tooling.
- **Risks:** Old revision age may lag current display/session terminology.
- **Study notes:** Small but important for login/session identity readability.

### `sources/desktop/plasma-workspace/po/nl/libnotificationmanager.po`
- **Purpose:** Dutch localization for notification manager and job-progress summaries.
- **Important symbols/config:** Plural-heavy copy-progress templates, unread notification aggregation under Do Not Disturb, fallback app-closed message.
- **Dependencies & integration:** `abstractnotificationsmodel`, `job_p`, `jobsmodel`, `notifications.cpp`; connected to file operations and system notification center.
- **Risks:** Plural/placeholders are correctness-critical; progress strings must remain natural under many count/path combinations.
- **Study notes:** Good source to validate i18n behavior for dynamic job notifications.

### `sources/desktop/plasma-workspace/po/nl/oom_notifier.po`
- **Purpose:** Dutch text for out-of-memory notifier module.
- **Important symbols/config:** Distinguishes terminated app vs background service; suggests mitigation; provides restart action.
- **Dependencies & integration:** `module.cpp`; tied to kernel OOM event reporting and notification actions.
- **Risks:** High user impact context; wording should avoid panic while staying actionable.
- **Study notes:** Security/reliability adjacent UX for low-memory incidents.

### `sources/desktop/plasma-workspace/po/nl/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Dutch localization for Activity Bar applet.
- **Important symbols/config:** Activity switching command, context menu entries for activity manager and configuration.
- **Dependencies & integration:** `qml/main.qml`; integrates with Plasma Activities subsystem.
- **Risks:** Low; primarily navigational text.
- **Study notes:** Small control-surface applet; good for activity-related terminology consistency.

### `sources/desktop/plasma-workspace/po/nl/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Dutch localization for Analog Clock applet.
- **Important symbols/config:** Appearance/general settings, seconds hand toggle, timezone display, tooltip with current time/date.
- **Dependencies & integration:** `qml/config*.qml`, `qml/main.qml`; depends on Plasma clock/calendar data providers.
- **Risks:** Old revision date may lag newer option set.
- **Study notes:** Minimal but representative of applet config localization patterns.

### `sources/desktop/plasma-workspace/po/nl/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Dutch localization for global application menu widget.
- **Important symbols/config:** Search field labels, single-button mode, full menu mode, cross-screen menu display toggle, usage-tip.
- **Dependencies & integration:** `appmenumodel.cpp` + QML config/delegate; tied to application menu export infrastructure.
- **Risks:** UI-state labels must align with nuanced behavior across multi-screen setups.
- **Study notes:** Good entry point for global-menu UX options in Plasma panels.

### `sources/desktop/plasma-workspace/po/nl/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Dutch localization for Calendar applet configuration.
- **Important symbols/config:** Calendar version selection, week-number toggles, compact icon mode (day-of-month vs week number).
- **Dependencies & integration:** `qml/configGeneral.qml`; complements digital clock/calendar stack.
- **Risks:** Very old revision (2019) vs newer POT suggests probable translation lag.
- **Study notes:** Focused on compact-display semantics rather than full event/calendar backend.

### `sources/desktop/plasma-workspace/po/nl/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Dutch localization for camera usage indicator applet.
- **Important symbols/config:** Device-in-use tooltip/plurals, camera state labels (`Active`, `Idle`, `Error`, etc.), unavailable indicator message.
- **Dependencies & integration:** `qml/main.qml` + `FullRepresentation.qml`; integrates with camera/session privacy status providers.
- **Risks:** Privacy-sensitive messaging; state labels must be unambiguous.
- **Study notes:** Useful for understanding user-visible camera activity signals in Plasma.

### `sources/desktop/plasma-workspace/po/nl/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Dutch localization for Clipboard applet shell (distinct from full Klipper file).
- **Important symbols/config:** Core labels (`Clipboard Contents`, empty state), `Clear History`, and config entrypoint.
- **Dependencies & integration:** QML front-end (`qml/main.qml`) over Klipper backend/history model.
- **Risks:** Older revision may omit newer feature strings.
- **Study notes:** Keep aligned with `klipper.po` to avoid inconsistent clipboard terminology.

### `sources/desktop/plasma-workspace/po/nl/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Dutch localization for removable-device notifier/plasmoid.
- **Important symbols/config:** Device actions (mount/open/eject/safely remove/check/repair), rich error/authorization/status messaging, filtering views (removable/non-removable/all), popup behavior toggle.
- **Dependencies & integration:** C++ actions/message layers plus QML device views; tied to Solid/UDisks-like storage stack and policy authorization.
- **Risks:** High operational clarity requirement; mount/unmount terminology and busy-device diagnostics must be precise to prevent data loss.
- **Study notes:** Strong reference for storage lifecycle UX and recovery/error handling language in Plasma.

