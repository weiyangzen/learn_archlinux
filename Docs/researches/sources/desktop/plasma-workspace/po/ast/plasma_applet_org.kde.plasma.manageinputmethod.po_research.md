# Research: sources/desktop/plasma-workspace/po/ast/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012705-e3f3a10088d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/ast/freespacenotifier.po`
- **Purpose:** Asturian localization for low-disk-space notifier UI, warnings, and settings.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` from `freespacenotifier.kcfg`; actions like “Open in Filelight/File Manager”.
- **Dependencies:** `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, and Qt UI form strings.
- **Integration role:** User-facing text for disk-threshold monitoring and configuration KCM.
- **Risks:** Many empty `msgstr` entries indicate untranslated/new strings; warning text quality directly affects urgency comprehension.
- **Study notes:** Validate dual-threshold logic phrasing (“MiB and percentage”) in locale for clarity.

## `sources/desktop/plasma-workspace/po/ast/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd unit status and controls).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; runtime states in `unit.cpp`; add-menu actions in QML.
- **Dependencies:** QML pages (`ui/main.qml`, `ui/entry.qml`), C++ backend for file checks and systemd/journal access.
- **Integration role:** Bridges desktop autostart configuration with systemd state/log visibility.
- **Risks:** Several empty/fuzzy translations around new “Add New” menu/accessibility labels; status terms (“Starting/Stopping”) missing.
- **Study notes:** Check consistency between visible labels and accessibility `msgctxt` strings.

## `sources/desktop/plasma-workspace/po/ast/kcm_colors.po`
- **Purpose:** Localization for color scheme KCM, color editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper` in `colorssettings.kcfg`; many editor preview labels.
- **Dependencies:** C++ installer/editor code, multiple `.ui` preview/effects/options dialogs, QML KCM UI, CLI tool strings.
- **Integration role:** Core theming pipeline: install/edit/select schemes + accent color behavior.
- **Risks:** Large untranslated surface (editor + CLI), high chance of partial UX in Asturian.
- **Study notes:** Prioritize translation of error paths and destructive actions (delete/overwrite/read-only warnings).

## `sources/desktop/plasma-workspace/po/ast/kcm_componentchooser.po`
- **Purpose:** Localization for default-application chooser (browser, mail, terminal, media, etc.).
- **Important symbols/config:** Per-category chooser prompts and MIME compatibility warnings.
- **Dependencies:** `componentchooser*` C++ classes and QML overlay/details dialogs.
- **Integration role:** Controls default app routing and MIME association remediation.
- **Risks:** Many empty strings; mismatch warnings are critical for avoiding broken defaults.
- **Study notes:** Verify “Force All to Open in %1” wording to avoid user confusion about aggressive reassignment.

## `sources/desktop/plasma-workspace/po/ast/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM, launch feedback dialog, and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorTheme`, `cursorSize`; launch feedback timeout entries.
- **Dependencies:** KCM backend (`kcmcursortheme.cpp`), CLI apply tool, QML UI, `xcursortheme.cpp`.
- **Integration role:** Installs/applies cursor themes and controls startup pointer/task feedback.
- **Risks:** Untranslated install/error and restart-required strings degrade recoverability.
- **Study notes:** Keep terminology consistent between “pointer theme”, “icon theme archive”, and “launch feedback”.

## `sources/desktop/plasma-workspace/po/ast/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and apply CLI.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`name`), filter labels (all/light/dark/compatible).
- **Dependencies:** `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, QML theme list/actions.
- **Integration role:** Applies/removes Plasma style packages and theme browsing/install flow.
- **Risks:** Deletion/install failure strings partly untranslated; can obscure destructive actions.
- **Study notes:** Confirm distinction between “theme” and “Plasma style” in locale terms.

## `sources/desktop/plasma-workspace/po/ast/kcm_feedback.po`
- **Purpose:** Localization for user telemetry/feedback settings.
- **Important symbols/config:** Central disable notice, privacy explanation, “View sent data”.
- **Dependencies:** Mostly `ui/main.qml`.
- **Integration role:** Consent and transparency surface for Plasma feedback collection.
- **Risks:** Privacy text untranslated; this is high-sensitivity copy.
- **Study notes:** Prioritize legal/clarity accuracy for anonymity and data scope statements.

## `sources/desktop/plasma-workspace/po/ast/kcm_fonts.po`
- **Purpose:** Localization for font KCM (font families, AA, hinting, subpixel, DPI).
- **Important symbols/config:** `fontssettings.kcfg`, `fontsaasettingsbase.kcfg`; enums from `kxftconfig.cpp`.
- **Dependencies:** QML main page + backend config mapping.
- **Integration role:** System-wide typography configuration across Plasma/X11.
- **Risks:** Advanced tooltip text largely untranslated; users may misconfigure DPI/hinting.
- **Study notes:** Preserve technical precision for subpixel orders and DPI caveats.

## `sources/desktop/plasma-workspace/po/ast/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM install/remove UI.
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`), archive validation/install status strings.
- **Dependencies:** `main.cpp` installer logic and QML actions.
- **Integration role:** Manages icon theme package lifecycle.
- **Risks:** Untranslated removal/tooltips for active/system themes.
- **Study notes:** Ensure consistency with other theme KCMs (install/get new/remove constraints).

## `sources/desktop/plasma-workspace/po/ast/kcm_lookandfeel.po`
- **Purpose:** Localization for global theme KCM and `lnftool` CLI (including day/night switching).
- **Important symbols/config:** `lookandfeelsettings.kcfg` automatic/day-night/idle keys; snapshot and deletion dialogs.
- **Dependencies:** CLI `tool/lnftool.cpp`, multiple QML components for apply scope and theme snapshot.
- **Integration role:** Orchestrates multi-domain appearance/layout application from one package.
- **Risks:** Many untranslated strings in complex apply-scope UX; high risk of misapplied destructive layout reset.
- **Study notes:** Focus on “what will be applied” warnings and day/night automation semantics.

## `sources/desktop/plasma-workspace/po/ast/kcm_nightlight.po`
- **Purpose:** Localization for Night Light (blue-light filter) settings.
- **Important symbols/config:** switching modes, day/night temperature sliders (`%1 K`), sunrise/sunset transition text.
- **Dependencies:** `ui/main.qml`, `ui/DayNightView.qml`.
- **Integration role:** User control of circadian display color temperature behavior.
- **Risks:** Core labels mostly untranslated; mode understanding can suffer.
- **Study notes:** Keep “cool/warm” and scheduling phrasing intuitive and non-technical.

## `sources/desktop/plasma-workspace/po/ast/kcm_notifications.po`
- **Purpose:** Localization for notifications KCM (global + per-app behavior and DND policy).
- **Important symbols/config:** DND automation conditions, popup placement/timeout, per-event app config.
- **Dependencies:** `kcm.cpp`, source model, multiple QML pages/dialogs.
- **Integration role:** Central policy layer feeding notification manager behavior.
- **Risks:** Fuzzy/new labels for system/app configuration split; policy ambiguity possible.
- **Study notes:** Validate wording of critical vs low-priority behavior in DND.

## `sources/desktop/plasma-workspace/po/ast/kcm_regionandlang.po`
- **Purpose:** Localization for language/locale/format settings and locale generation workflow.
- **Important symbols/config:** binary dialect models (IEC/JEDEC/SI), locale generation errors, per-category format options.
- **Dependencies:** C++ models/helpers (`localegenhelper`, Ubuntu generator), QML language/region pages.
- **Integration role:** Controls language priority and regional formatting across Plasma.
- **Risks:** Large untranslated/error-heavy area; failed locale generation messaging is operationally important.
- **Study notes:** Pay attention to distro-specific helper errors and reboot/login-required messaging.

## `sources/desktop/plasma-workspace/po/ast/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme selection/installation and preview.
- **Important symbols/config:** fallback “FreeDesktop”, preview controls, archive install status.
- **Dependencies:** `kcm_soundtheme.cpp`, QML main page.
- **Integration role:** Notification/system sound theming.
- **Risks:** Plural/theme inheritance strings untranslated; preview failures may be opaque.
- **Study notes:** Ensure “notification sounds enable” text remains explicit.

## `sources/desktop/plasma-workspace/po/ast/kcm_style.po`
- **Purpose:** Localization for Qt widget style KCM and GTK style bridge UI.
- **Important symbols/config:** `stylesettings.kcfg` (icons on buttons/menus, toolbar label styles), GTK archive validation.
- **Dependencies:** `kcmstyle.cpp`, `gtkpage.cpp`, QML pages/popups, preview UI.
- **Integration role:** App style selection plus icon/menu visual behavior controls.
- **Risks:** Some fuzzy strings around “Configure Icons and Toolbars”.
- **Study notes:** Keep style terms distinct: application style vs GTK theme vs toolbar label mode.

## `sources/desktop/plasma-workspace/po/ast/kcm_users.po`
- **Purpose:** Localization for users KCM including account management, avatars, passwords, fingerprint enrollment.
- **Important symbols/config:** fingerprint state/error prompts, account type constraints, delete-user safety dialogs.
- **Dependencies:** `fingerprintmodel.cpp`, `user.cpp`, `usermodel.cpp`, extensive QML flows.
- **Integration role:** Frontend for local user administration and biometric setup.
- **Risks:** Many untranslated critical prompts (deletion, password, fingerprint failure); security UX risk.
- **Study notes:** Prioritize irreversible/destructive actions and authentication-related messages.

## `sources/desktop/plasma-workspace/po/ast/kcminit.po`
- **Purpose:** Localization for `KCMInit` startup-initialization CLI/help text.
- **Important symbols/config:** flags for listing startup modules and selecting module to run.
- **Dependencies:** `main.cpp`.
- **Integration role:** Session startup path for control-module initialization.
- **Risks:** Sparse file; missing help translations mostly affects CLI discoverability.
- **Study notes:** Low complexity, high stability.

## `sources/desktop/plasma-workspace/po/ast/kded_devicenotifications.po`
- **Purpose:** Localization for KDED device plug/unplug/display connect notifications.
- **Important symbols/config:** titles for USB/display detected/removed; generic vs named device variants.
- **Dependencies:** `devicenotifications.cpp`.
- **Integration role:** Low-level hardware event notification text provider.
- **Risks:** Mostly untranslated; frequent user-visible events may appear mixed-language.
- **Study notes:** Keep concise notification style consistent with Plasma notification norms.

## `sources/desktop/plasma-workspace/po/ast/kfontinst.po`
- **Purpose:** Localization for full font management stack (installer, viewer, printer, KCM, backend errors).
- **Important symbols/config:** group operations, enable/disable/move/delete flows, backend daemon and KIO font protocol errors.
- **Dependencies:** many C++ modules (`apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/*`, `viewpart/*`).
- **Integration role:** End-to-end font lifecycle and preview tooling in Plasma.
- **Risks:** Very large untranslated surface with many destructive/admin operations and backend failure modes.
- **Study notes:** Prioritize error/action confirmations, then taxonomy labels (weights/scripts/Unicode blocks).

## `sources/desktop/plasma-workspace/po/ast/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO virtual folder labels/errors.
- **Important symbols/config:** “Applications/Programs”, unknown application folder message.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Filesystem-style navigation of app entries.
- **Risks:** Minimal; untranslated error still affects troubleshooting.
- **Study notes:** Small, straightforward.

## `sources/desktop/plasma-workspace/po/ast/kio_desktop.po`
- **Purpose:** Localization for `desktop:/` KIO virtual folder name.
- **Important symbols/config:** “Desktop Folder”.
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Virtual desktop-folder exposure in file dialogs/navigation.
- **Risks:** Very low.
- **Study notes:** Single-label file.

## `sources/desktop/plasma-workspace/po/ast/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager (history, actions, regex commands, QR view, shortcuts).
- **Important symbols/config:** `klipper.kcfg` keys for history size/sync/action popup/image handling; action/command edit dialogs.
- **Dependencies:** C++ config dialogs/models + QML applet pages.
- **Integration role:** Clipboard persistence/automation layer and applet UI.
- **Risks:** Many advanced help/tooltips untranslated; regex/command behavior may be misunderstood.
- **Study notes:** Review safety wording around command execution and history deletion prompts.

## `sources/desktop/plasma-workspace/po/ast/krdb.po`
- **Purpose:** Localization fragment for generated resource header comment.
- **Important symbols/config:** template text in `krdb.cpp` for created file banner.
- **Dependencies:** `krdb.cpp`.
- **Integration role:** Cosmetic/generated file metadata.
- **Risks:** Negligible.
- **Study notes:** Very small scope.

## `sources/desktop/plasma-workspace/po/ast/krunner.po`
- **Purpose:** Localization for KRunner CLI/runtime UI.
- **Important symbols/config:** CLI flags (`-c`, plugin listing/filtering, background/replace), QML search placeholder and actions.
- **Dependencies:** `main.cpp`, `qml/RunCommand.qml`.
- **Integration role:** Global search/command launcher UX and command-line invocation.
- **Risks:** Many untranslated options reduce CLI usability.
- **Study notes:** Ensure plugin-list output headers and query semantics are clear.

## `sources/desktop/plasma-workspace/po/ast/ksmserver.po`
- **Purpose:** Localization for Plasma session manager startup/logout/error handling.
- **Important symbols/config:** installation/access failure diagnostics, session resource exhaustion notifications.
- **Dependencies:** `main.cpp`, `logout.cpp`, `server.cpp`.
- **Integration role:** Core session lifecycle and restoration reliability messaging.
- **Risks:** Critical system messages untranslated; impacts incident diagnosis.
- **Study notes:** Prioritize startup-failure and resource-exhaustion strings.

## `sources/desktop/plasma-workspace/po/ast/libkicker.po`
- **Purpose:** Localization for launcher/menu models (favorites, recent, system actions, context actions).
- **Important symbols/config:** `rootmodel`, `recentusagemodel`, `systementry`, “Pin to Task Manager”, hide/unhide actions.
- **Dependencies:** multiple model classes in libkicker.
- **Integration role:** Shared data/action layer for Kickoff-like launchers.
- **Risks:** Mixed translation in action labels affects menu consistency.
- **Study notes:** Keep “recent/often used” distinctions and power/session verbs consistent.

## `sources/desktop/plasma-workspace/po/ast/libkmpris.po`
- **Purpose:** Localization for global media-control shortcuts via MPRIS service.
- **Important symbols/config:** shortcut titles for play/pause/seek/volume operations.
- **Dependencies:** `kded/mprisservice.cpp`.
- **Integration role:** System-wide media key registration text.
- **Risks:** Mostly untranslated, but functional impact is low.
- **Study notes:** Preserve concise imperative style for shortcut names.

## `sources/desktop/plasma-workspace/po/ast/libkworkspace.po`
- **Purpose:** Localization for display manager/session listing labels.
- **Important symbols/config:** TTY/X login descriptors, “Unused”, host/session formatting.
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** Session/user presentation in display/session management contexts.
- **Risks:** Low, but labels are diagnostic-facing.
- **Study notes:** Keep placeholders and format order intact (`%1: %2`, `%1 (%2)`).

## `sources/desktop/plasma-workspace/po/ast/libnotificationmanager.po`
- **Purpose:** Localization for backend notification/job progress summaries.
- **Important symbols/config:** pluralized file/item copy progress templates, unread-summary notification.
- **Dependencies:** `abstractnotificationsmodel.cpp`, `job_p.cpp`, `notifications.cpp`.
- **Integration role:** Shared text consumed by notification applet and job popups.
- **Risks:** Some untranslated plurals; progress readability may degrade.
- **Study notes:** Verify plural correctness because these strings are heavily parameterized.

## `sources/desktop/plasma-workspace/po/ast/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Localization for Activity Bar widget actions.
- **Important symbols/config:** “Switch to activity %1”, open manager/configure actions.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Activity switching UI in panel.
- **Risks:** Small file; untranslated switch label impacts core action.
- **Study notes:** Keep activity/action terms aligned with broader Plasma “Activities” vocabulary.

## `sources/desktop/plasma-workspace/po/ast/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for Analog Clock widget config/tooltip.
- **Important symbols/config:** show seconds hand, show timezone, combined time/date tooltip.
- **Dependencies:** `qml/config*.qml`, `qml/main.qml`.
- **Integration role:** Clock applet configuration and accessibility text.
- **Risks:** Minor untranslated strings.
- **Study notes:** Keep concise temporal wording.

## `sources/desktop/plasma-workspace/po/ast/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Localization for global application menu applet search/config behavior.
- **Important symbols/config:** search field labels, single-button/full-menu options, cross-screen menu visibility.
- **Dependencies:** `appmenumodel.cpp`, QML config/delegate.
- **Integration role:** Unified menubar applet behavior controls.
- **Risks:** Key config options untranslated.
- **Study notes:** Verify consistency of “menu” vs “application menu” wording.

## `sources/desktop/plasma-workspace/po/ast/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Localization for compact calendar applet settings.
- **Important symbols/config:** week number toggle, compact icon mode (day/week number).
- **Dependencies:** `qml/configGeneral.qml`.
- **Integration role:** Calendar icon/data presentation preferences.
- **Risks:** Low; mostly translated.
- **Study notes:** Straightforward config labels.

## `sources/desktop/plasma-workspace/po/ast/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Localization for camera-in-use indicator applet.
- **Important symbols/config:** camera states (Active/Idle/Error/etc.), tooltip plural for active cameras.
- **Dependencies:** `qml/main.qml`, `qml/FullRepresentation.qml`.
- **Integration role:** Privacy/status visibility for camera usage.
- **Risks:** Many status strings untranslated in privacy-sensitive widget.
- **Study notes:** Prioritize clarity for “in use” vs “idle/unavailable”.

## `sources/desktop/plasma-workspace/po/ast/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Localization for clipboard applet wrapper around Klipper features.
- **Important symbols/config:** empty-state, clear history, open settings actions.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Panel entry point for clipboard history.
- **Risks:** Low, mostly translated.
- **Study notes:** Keep in sync with Klipper terminology.

## `sources/desktop/plasma-workspace/po/ast/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for removable-device applet actions/status and repair flow.
- **Important symbols/config:** mount/open/eject/safe remove/check/repair strings; authorization and busy-device errors.
- **Dependencies:** action classes, `messageinfo.cpp`, and QML device list/full view.
- **Integration role:** User-facing storage device lifecycle controls.
- **Risks:** Some fuzzy/new repair strings; error diagnosis text is operationally important.
- **Study notes:** Ensure non-technical wording (“remove” vs “unmount”) remains consistent.

## `sources/desktop/plasma-workspace/po/ast/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Localization for Digital Clock applet, calendar popup, timezone management.
- **Important symbols/config:** appearance/date/time format options, multi-timezone switching, missing-timezone warnings.
- **Dependencies:** many QML config and runtime components + plugin helpers.
- **Integration role:** Primary clock/calendar UI and regional formatting touchpoint.
- **Risks:** Large file with mixed translated/untranslated advanced settings.
- **Study notes:** Validate offset phrases (“later/earlier”) and settings labels for clarity.

## `sources/desktop/plasma-workspace/po/ast/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Localization for desktop icon widget messages and context actions.
- **Important symbols/config:** icon widget folder/file copy failures, properties/open containing folder.
- **Dependencies:** `iconapplet.cpp`, `qml/main.qml`.
- **Integration role:** Supports drag/drop “icon widget” behavior and file launch affordances.
- **Risks:** Failure messages untranslated can hinder support.
- **Study notes:** Keep path-placeholder formatting intact.

## `sources/desktop/plasma-workspace/po/ast/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout plasmoid actions and capability states.
- **Important symbols/config:** action catalog in `data.js` (lock, switch user, sleep, hibernate, restart, logout screen).
- **Dependencies:** QML config + JS action metadata.
- **Integration role:** Quick-access power/session controls widget.
- **Risks:** Many untranslated high-frequency actions.
- **Study notes:** Consistency with `libkicker`/system menu verbs is important.

## `sources/desktop/plasma-workspace/po/ast/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Localization for virtual keyboard/input method indicator.
- **Important symbols/config:** states (unavailable/disabled/visible), “show on non-mouse input”, “show with all devices”.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Runtime control surface for on-screen keyboard behavior.
- **Risks:** Mostly untranslated state labels.
- **Study notes:** Distinguish “disabled” vs “unavailable” clearly.

## `sources/desktop/plasma-workspace/po/ast/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Localization for media controller plasmoid (track info, playback controls, speed, repeat/shuffle).
- **Important symbols/config:** transport actions, playback-rate menu, automatic player selection.
- **Dependencies:** `main.qml`, `ExpandedRepresentation.qml`, `AlbumArtStackView.qml`.
- **Integration role:** Frontend atop MPRIS players in panel/desktop.
- **Risks:** Many untranslated action/tooltips reduce usability.
- **Study notes:** Keep transport verbs aligned with media-key naming in `libkmpris`.

## `sources/desktop/plasma-workspace/po/ast/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Localization for notifications plasmoid UI (history, DND, job controls, reply/action UI).
- **Important symbols/config:** DND durations, job detail/progress labels, “Clear All Notifications”, global shortcut OSD text.
- **Dependencies:** numerous QML components + `filemenu.cpp`, `globalshortcuts.cpp`.
- **Integration role:** Primary notification center UX on top of notification manager backend.
- **Risks:** Mixed translation in active paths; DND semantics and action buttons must be unambiguous.
- **Study notes:** Verify short-form time labels and plural behavior in high-frequency UI.

## `sources/desktop/plasma-workspace/po/ast/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Localization for System Monitor widget labels/config tabs.
- **Important symbols/config:** appearance/details/sensors labels, “Open System Monitor…”.
- **Dependencies:** applet package QML files.
- **Integration role:** Lightweight system metric summary and deep-link to monitor app.
- **Risks:** Low complexity; a few untranslated labels remain.
- **Study notes:** Keep `%1: %2` sensor formatting intact for readability.

